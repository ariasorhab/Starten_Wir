#!/usr/bin/env python3
"""Validate a Wortschatz words.json file.
Usage: python3 -I validate_words.py WORDS_JSON LESSON_NUMBER SOURCE_TXT
Prints OK line and exits 0, or prints each problem and exits 1."""
import json, re, sys

POS = {"noun", "verb", "adj", "adv", "prep", "phrase", "other"}
FA = re.compile(r"[؀-ۿ]")
WORD_KEYS = ["de", "pos", "plural", "forms", "en", "fa", "example_de", "example_fa",
             "level", "source", "evidence"]


def main():
    path, lesson, src_path = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    src = open(src_path, encoding="utf-8").read()
    src_n = re.sub(r"\s+", " ", src)
    d = json.load(open(path, encoding="utf-8"))
    err = []
    for k in ("lesson", "title_de", "title_fa", "groups", "visuals"):
        if k not in d:
            err.append(f"top-level key missing: {k}")
    if err:
        print("\n".join(err)); sys.exit(1)
    if d["lesson"] != lesson:
        err.append(f"lesson is {d['lesson']}, expected {lesson}")
    if not FA.search(d["title_fa"]):
        err.append("title_fa has no Persian text")
    groups = d["groups"]
    if not isinstance(groups, list) or len(groups) < 3:
        err.append("need at least 3 groups")
        groups = groups if isinstance(groups, list) else []
    seen, n_lesson, n_related = set(), 0, 0
    for gi, g in enumerate(groups):
        for k in ("title_de", "title_en", "title_fa", "emoji", "words"):
            if k not in g:
                err.append(f"group {gi}: key missing: {k}")
        for wi, w in enumerate(g.get("words", [])):
            tag = f"group {gi} word {wi} ({w.get('de', '?')})"
            miss = [k for k in WORD_KEYS if k not in w]
            if miss:
                err.append(f"{tag}: keys missing: {miss}"); continue
            extra = [k for k in w if k not in WORD_KEYS]
            if extra:
                err.append(f"{tag}: unknown keys: {extra}")
            de = w["de"].strip()
            if not de:
                err.append(f"{tag}: empty de")
            if de.lower() in seen:
                err.append(f"{tag}: duplicate de")
            seen.add(de.lower())
            if w["pos"] not in POS:
                err.append(f"{tag}: pos must be one of {sorted(POS)}")
            if w["pos"] == "noun" and not re.match(r"^(der|die|das) \S", de):
                err.append(f"{tag}: noun must start with der/die/das")
            if w["pos"] == "noun" and not w["plural"].strip():
                err.append(f"{tag}: noun needs plural (or '-' if none)")
            if w["pos"] == "verb" and not w["forms"].strip():
                err.append(f"{tag}: verb needs forms")
            for k in ("en", "example_de"):
                if not str(w[k]).strip():
                    err.append(f"{tag}: empty {k}")
            for k in ("fa", "example_fa"):
                if not FA.search(str(w[k])):
                    err.append(f"{tag}: {k} has no Persian text")
            if not (isinstance(w["level"], int) and 1 <= w["level"] <= 5):
                err.append(f"{tag}: level must be an integer 1-5")
            if w["source"] == "lesson":
                n_lesson += 1
                ev = re.sub(r"\s+", " ", str(w["evidence"])).strip()
                if not ev or ev not in src_n:
                    err.append(f"{tag}: evidence is not an exact substring of the source text")
            elif w["source"] == "related":
                n_related += 1
                if str(w["evidence"]).strip():
                    err.append(f"{tag}: related words must have evidence \"\"")
            else:
                err.append(f"{tag}: source must be lesson or related")
    total = n_lesson + n_related
    if n_lesson < 40:
        err.append(f"only {n_lesson} lesson words (need >= 40)")
    if total and n_related / total > 0.35:
        err.append(f"related words are {n_related}/{total} (> 35%)")
    vis = d["visuals"]
    if not isinstance(vis, list) or not 1 <= len(vis) <= 4:
        err.append("visuals must be a list of 1-4 items")
        vis = vis if isinstance(vis, list) else []
    for vi, v in enumerate(vis):
        for k in ("title_de", "title_fa", "svg"):
            if k not in v:
                err.append(f"visual {vi}: key missing: {k}")
        s = v.get("svg", "")
        if not s.lstrip().startswith("<svg") or "viewBox" not in s:
            err.append(f"visual {vi}: svg must start with <svg and have a viewBox")
        if re.search(r"<(image|foreignObject|script)\b|href\s*=\s*[\"']?https?:", s, re.I):
            err.append(f"visual {vi}: forbidden element or external link in svg")
    if err:
        print("\n".join(err)); sys.exit(1)
    print(f"OK lesson={lesson} words={total} lesson_words={n_lesson} related={n_related} "
          f"groups={len(groups)} visuals={len(vis)}")


if __name__ == "__main__":
    main()
