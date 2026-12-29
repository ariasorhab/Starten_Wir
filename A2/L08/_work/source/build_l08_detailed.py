#!/usr/bin/env python3
"""Detailed (dense) edition of A2 Lektion 8. Imports v1 data/CSS base from build_l08.py (own code, outside clone)."""
import os, subprocess
from pathlib import Path
import build_l08 as B

HERE = Path(__file__).resolve().parent
VOCAB, QUESTIONS = B.VOCAB, B.QUESTIONS
esc = B.esc

NEW_BODY = [
 ("der","Finger","Finger","finger","انگشت","Mein Finger tut weh.",1,0),
 ("das","Knie","Knie","knee","زانو","Mein Knie ist verletzt.",2,0),
 ("die","Brust","Brüste","chest","سینه","Ich habe Schmerzen in der Brust.",3,0),
 ("die","Haut","Häute","skin","پوست","Die Haut ist trocken.",3,0),
 ("der","Knochen","Knochen","bone","استخوان","Der Knochen ist gebrochen.",3,1),
 ("das","Gesicht","Gesichter","face","صورت","Ihr Gesicht ist rot.",1,0),
]
NEW_MED = [
 ("der","Hausarzt","Hausärzte","family doctor","پزشک خانواده","Mein Hausarzt kennt mich gut.",3,0),
 ("das","Krankenhaus","Krankenhäuser","hospital","بیمارستان","Er liegt im Krankenhaus.",2,0),
 ("die","Krankenkasse","Krankenkassen","health insurance","بیمه‌ی درمانی","Die Krankenkasse bezahlt das.",4,1),
 ("die","Salbe","Salben","ointment","پماد","Die Salbe hilft gegen Schmerzen.",3,0),
 ("das","Pflaster","Pflaster","plaster, band-aid","چسب زخم","Ich brauche ein Pflaster.",2,0),
 ("die","Spritze","Spritzen","injection","آمپول","Die Spritze tut kurz weh.",3,1),
 ("der","Verband","Verbände","bandage","باند، پانسمان","Der Verband ist neu.",4,1),
 ("die","Versicherungskarte","Versicherungskarten","insurance card","کارت بیمه","Haben Sie Ihre Versicherungskarte?",4,1),
 ("der","Krankenpfleger","Krankenpfleger","nurse (m)","پرستار (مرد)","Der Krankenpfleger hilft den Patienten.",3,1),
 ("der","Apotheker","Apotheker","pharmacist (m)","داروساز (مرد)","Der Apotheker erklärt die Dosierung.",3,0),
 ("die","Dosierung","Dosierungen","dosage","دوز دارو","Die Dosierung steht auf der Packung.",4,1),
]
NEW_SYMPT = [
 ("der","Schnupfen","–","cold (runny nose)","آبریزش بینی، سرماخوردگی","Ich habe Schnupfen.",2,0),
 ("die","Erkältung","Erkältungen","cold (illness)","سرماخوردگی","Eine Erkältung dauert eine Woche.",3,0),
 ("die","Übelkeit","–","nausea","حالت تهوع","Mir ist übel.",4,1),
 ("der","Schwindel","–","dizziness","سرگیجه","Ich habe Schwindel.",4,1),
 ("die","Entzündung","Entzündungen","inflammation","التهاب، عفونت","Die Entzündung ist im Hals.",4,1),
 ("die","Allergie","Allergien","allergy","حساسیت","Er hat eine Allergie gegen Pollen.",3,1),
 ("der","Durchfall","Durchfälle","diarrhea","اسهال","Das Kind hat Durchfall.",4,1),
]
NEW_FEEL = [
 ("","stolz","–","proud","مفتخر","Sie ist stolz auf ihre Arbeit.",3,0),
 ("","ängstlich","–","anxious, fearful","ترسو، مضطرب","Er ist vor der Prüfung ängstlich.",4,0),
 ("","einsam","–","lonely","تنها","In der neuen Stadt ist sie einsam.",3,0),
 ("","dankbar","–","grateful","سپاسگزار","Ich bin für die Hilfe dankbar.",3,0),
 ("","selbstbewusst","–","self-confident","بااعتمادبه‌نفس","Sie spricht selbstbewusst Deutsch.",4,1),
]
NEW_LIFE = [
 ("der","Erfolg","Erfolge","success","موفقیت","Viel Erfolg bei der Prüfung!",2,0),
 ("","erfolgreich","–","successful","موفق","Sie ist eine erfolgreiche Ärztin.",3,0),
 ("die","Gewohnheit","Gewohnheiten","habit","عادت","Sport ist eine gute Gewohnheit.",3,0),
 ("die","Bewegung","Bewegungen","exercise, movement","تحرک، ورزش","Bewegung ist gesund.",2,0),
 ("die","Ernährung","–","nutrition, diet","تغذیه","Gesunde Ernährung ist wichtig.",3,0),
 ("der","Schlaf","–","sleep","خواب","Guter Schlaf hilft gegen Stress.",2,0),
 ("die","Entspannung","–","relaxation","آرامش، استراحت","Musik ist Entspannung für mich.",3,0),
]
GROUPS = [
 ("واژگان ۱: بدن","Körper", VOCAB[0:16]+NEW_BODY),
 ("واژگان ۲: پزشک و داروخانه","Arzt & Apotheke", VOCAB[16:23]+[VOCAB[35],VOCAB[71]]+NEW_MED),
 ("واژگان ۳: بیماری و نشانه‌ها","Krankheiten & Symptome", VOCAB[23:35]+VOCAB[68:71]+NEW_SYMPT),
 ("واژگان ۴: احساس و شخصیت","Gefühle & Charakter", VOCAB[36:53]+NEW_FEEL),
 ("واژگان ۵: زندگی، کار و ملیت","Leben & Arbeit", VOCAB[53:68]+NEW_LIFE),
]
ALLVOCAB = [r for _,_,rows in GROUPS for r in rows]
assert len(ALLVOCAB)==108, len(ALLVOCAB)

CSS2 = """
.page{padding:7.5mm 9.5mm 10mm}
h2{font-size:18pt;margin-bottom:1.3mm}h3{font-size:13.5pt;margin-bottom:1mm}
p,li{font-size:11.8pt;line-height:1.32}
.glance{padding:1.8mm 2.8mm;margin:1.6mm 0;font-size:11.8pt}.why{padding:1.6mm 2.8mm;margin:1.5mm 0;font-size:11.8pt}
.card{padding:1.9mm;margin:1.35mm 0}.ex{padding:1.2mm 2.6mm;margin:1mm 0;font-size:12.3pt}
th,td{padding:.68mm 1.6mm;font-size:11.6pt}
.cols{gap:2.6mm}.grid2,.grid3{gap:2.2mm}
.vocab td{font-size:10.3pt;padding:.36mm 1.3mm;line-height:1.15}
.vocab .ex2{font-size:9.8pt}
.q{font-size:12.8pt;margin:1.7mm 0}.ans td{font-size:12pt;padding:1mm 1.8mm}
.small{font-size:11.5pt}.tiny{font-size:11pt}
.dlg p{margin:.8mm 0;font-size:11.8pt}.dlg .fa{color:#5b4a8a;font-size:11.3pt}
.flow{display:flex;align-items:center;gap:1.5mm;direction:rtl;margin:2mm 0}
.flow div{flex:1;text-align:center;border-radius:3mm;padding:1.8mm 1mm;color:#fff;font-weight:700;font-size:11.5pt}
.flow span{color:#6d28d9;font-weight:900}
.grid2{display:grid;grid-template-columns:1fr 1fr}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr}
.scale{margin:1.8mm 0}.bar{padding:1.2mm 1mm;font-size:11.5pt}
.timeline{margin:1.8mm 0}.tl-dot{width:9mm;height:9mm}
.tag{font-size:11.5pt;padding:.7mm 3.5mm}
.map div{padding:3mm}.map{gap:2.8mm}
"""

def page(no, tag, title, body):
    return (f'<section class="page" dir="rtl"><span class="tag">{tag}</span><h2>{title}</h2>{body}'
            f'<div class="pn">{no}</div><div class="foot">Starten wir! A2 · Lektion 8 · Glück und Gesundheit</div></section>')
def glance(t): return f'<div class="glance"><b>در یک نگاه:</b> {t}</div>'
def why(t): return f'<div class="why"><b>چرا؟</b> {t}</div>'
def ex(de, fa=""): return f'<div class="ex"><span class="de">{de}</span>' + (f' — {fa}' if fa else '') + '</div>'
def trap(t): return f'<div class="card c-rose"><h3>⚠️ دام فارسی‌زبان‌ها</h3>{t}</div>'

def vocab_pages(start_no):
    # 3 dense pages, 36 rows each, theme subheads inline as separator rows
    flat = []
    for fa_t, de_t, rows in GROUPS:
        flat.append(("HEAD", fa_t, de_t))
        flat.extend(rows)
    # split into 3 chunks of entries (heads may land anywhere; keep simple: 36 entries/page)
    entries = ALLVOCAB
    # map entry index -> group head to show at page top if group starts mid-page: add head row before first entry of group
    heads_at = {}
    idx = 0
    for fa_t, de_t, rows in GROUPS:
        heads_at[idx] = (fa_t, de_t); idx += len(rows)
    out = []
    for p in range(3):
        chunk = entries[p*36:(p+1)*36]
        trs = ""
        for j, (art,w,pl,en,fa,exx,diff,out_) in enumerate(chunk):
            gi = p*36+j
            if gi in heads_at:
                fa_t, de_t = heads_at[gi]
                trs += f'<tr><td colspan="4" style="background:#ede9fe;color:#4c1d95;font-weight:700">{fa_t} · <span class="de">{de_t}</span></td></tr>'
            cls = art if art in ("der","die","das") else "other"
            word = f"{art} {w}" if art else w
            trs += (f'<tr><td class="w {cls}">{esc(word)} <small style="color:#888;font-weight:400">({esc(pl)})</small></td>'
                    f'<td>{esc(fa)}' + (' <span class="out">خارج از درس</span>' if out_ else '') +
                    f' <small class="de" style="color:#666">{esc(en)}</small></td>'
                    f'<td class="ex2">{esc(exx)}</td><td class="dots">{B.dots(diff)}</td></tr>')
        body = glance('۳۶ واژه در صفحه! رنگ‌ها: <span class="der"><b>der</b></span> آبی، <span class="die"><b>die</b></span> صورتی، <span class="das"><b>das</b></span> سبز؛ نقطه‌ها سختی ۱ تا ۵؛ اضافه‌ها: «خارج از درس».') + \
          f'<table class="vocab"><colgroup><col style="width:29%"><col style="width:28%"><col style="width:33%"><col style="width:10%"></colgroup><tr><th class="de">Wort (Plural)</th><th>فارسی / English</th><th class="de">Beispiel</th><th>سختی</th></tr>{trs}</table>'
        out.append(page(start_no+p, "واژگان · Wortschatz", f'واژگان درس ۸ ({p+1} از ۳) — ۱۰۸ واژه 📚', body))
    return out

def build_html():
    font_css = f"""
@font-face{{font-family:'B Nazanin';src:url({B.data_uri(B.FONT_DIR/'B-Nazanin.ttf')}) format('truetype');font-weight:400}}
@font-face{{font-family:'B Nazanin';src:url({B.data_uri(B.FONT_DIR/'B-Nazanin-Bold.ttf')}) format('truetype');font-weight:700}}
"""
    P = []
    # 1 cover dense
    P.append(f"""<section class="page cover" dir="rtl">
      <span class="tag" style="background:#f59e0b;color:#4c1d95">Starten wir! A2 · Lektion 8 · نسخه‌ی مفصل</span>
      <div class="heart" style="font-size:44pt">💜🩺🌿</div>
      <h1 style="font-size:32pt">Glück und Gesundheit</h1>
      <p style="font-size:18pt">خوشبختی و سلامتی — جزوه‌ی مروری مفصل درس ۸</p>
      <p>هر صفحه پر از داده: جدول، نمودار، مثال، دام‌های رایج و تمرین. {len(ALLVOCAB)} واژه‌ی سه‌زبانه، ۳ گفت‌وگوی کامل، ۲۴ تمرین راهنما و آزمون ۲۰ سؤالی با پاسخ تشریحی.</p>
      <div class="map" style="margin-top:3mm">
        <div><b>الف) نزد پزشک</b><br><span class="de">Fragen Sie Ihren Arzt …</span><br>بدن، درد، داروخانه، نسخه، دوز دارو</div>
        <div><b>ب) خوشحال و راضی</b><br><span class="de">Glücklich und zufrieden</span><br>آرزو با <span class="de">wäre</span>، مقایسه با <span class="de">wie/als</span></div>
        <div><b>ج) آدم خوشبخت</b><br><span class="de">Ein glücklicher Mensch</span><br>شخصیت، استرس، عادت‌های سالم</div>
        <div><b>گرامر درس</b><br><span class="de">wäre · bis · von … bis · seit/ab</span><br><span class="de">Komparativ/Superlativ · ein guter Arzt</span></div>
      </div>
      <div class="glance" style="background:rgba(255,255,255,.15);border-color:#fbbf24;color:#fff"><b style="color:#fde68a">در یک نگاه:</b> پایان درس می‌توانید درد و مدت بیماری را بگویید، برنامه‌ی دارو را بفهمید، مؤدبانه درخواست کنید، آرزو کنید و هر مقایسه‌ای بسازید.</div>
      <div class="grid3">
        <div style="background:rgba(255,255,255,.14);border-radius:3mm;padding:3mm"><b>صفحه‌های ۲–۸</b><br>گرامر کامل با تمرین</div>
        <div style="background:rgba(255,255,255,.14);border-radius:3mm;padding:3mm"><b>صفحه‌های ۹–۱۲</b><br>بدن، گفت‌وگوها، جمله‌های آماده</div>
        <div style="background:rgba(255,255,255,.14);border-radius:3mm;padding:3mm"><b>صفحه‌های ۱۳–۱۹</b><br>واژگان، تمرین، آزمون، برگه‌ی تقلب</div>
      </div>
      <p class="small" style="margin-top:3mm">روش استفاده: هر صفحه را با «در یک نگاه» شروع کنید، مثال‌ها را بلند بخوانید، تمرین سریع را همان‌جا حل کنید و دام‌ها را علامت بزنید.</p>
      <div style="background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.35);border-radius:4mm;padding:3.5mm;margin-top:3mm">
      <b>نقشه‌ی سریع گرامر</b>
      <p class="de" style="color:#fff">wäre = کاش بودم · bis = تا · von … bis = از…تا · seit = از گذشته تا حالا<br>
      genauso … wie = برابر · …er als = نابرابر · ein guter Arzt / eine gute Ärztin / ein gutes Medikament</p>
      <p>واژه‌های کلیدی: <span class="de">der Schmerz · das Fieber · die Apotheke · das Rezept · glücklich · zufrieden · der Stress · der Wunsch</span></p></div>
      <div style="background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.35);border-radius:4mm;padding:3.5mm;margin-top:3mm">
      <b>فهرست دقیق</b>
      <p>۲ آرزو با <span class="de">wäre</span> · ۳ زمان <span class="de">bis/seit/ab</span> · ۴–۵ مقایسه · ۶–۷ پسوند صفت · ۸ بدن و درد · ۹ پزشک · ۱۰ داروخانه · ۱۱ خوشبختی و استرس · ۱۲–۱۴ واژگان (۱۰۸) · ۱۵ تمرین راهنما (۲۴) · ۱۶ آزمون (۲۰) · ۱۷–۱۸ پاسخ‌ها · ۱۹ برگه‌ی تقلب</p>
      <p>هدف‌های امتحانی: صرف <span class="de">wäre</span>، چهار حرف اضافه‌ی زمان، بی‌قاعده‌های مقایسه، پسوند صفت در Nominativ و Akkusativ، گفت‌وگو با پزشک و داروساز.</p></div>
      <div style="background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.35);border-radius:4mm;padding:3.5mm;margin-top:3mm">
      <b>سه جمله‌ی نمونه‌ی درس</b>
      <p class="de" style="color:#fff">Ich habe seit gestern Fieber. · Ich wäre gern gesund. · Gesundheit ist wichtiger als Geld.</p>
      <p>از دیروز تب دارم. · کاش سالم بودم. · سلامتی مهم‌تر از پول است.</p></div>
      <div class="pn" style="color:#ddd6fe">1</div><div class="foot" style="color:#ddd6fe">Deutsch-A2-L08 · نسخه‌ی مفصل</div></section>""")
    # 2 waere full
    P.append(page(2,"گرامر ۱ · Konjunktiv II: sein",'آرزو با <span class="de">wäre</span> — شکل و کاربردها 🌟',
      glance('<span class="de"><b>wäre</b></span> شکل خیالیِ <span class="de">sein</span> است: «کاش بودم». چهار کار دارد: آرزو، خیالِ شرطی، درخواست مؤدبانه و پیشنهاد.')
      + """<div class="cols"><div class="card c-violet"><h3>جدول صرف کامل</h3>
      <table><tr><th class="de">Person</th><th class="de">wäre</th><th>فارسی</th><th class="de">Beispiel</th></tr>
      <tr><td class="de">ich</td><td class="de"><b>wäre</b></td><td>کاش بودم</td><td class="de">Ich wäre gern fit.</td></tr>
      <tr><td class="de">du</td><td class="de"><b>wärst</b></td><td>کاش بودی</td><td class="de">Du wärst ein guter Arzt.</td></tr>
      <tr><td class="de">er/sie/es</td><td class="de"><b>wäre</b></td><td>کاش بود</td><td class="de">Sie wäre gern Ärztin.</td></tr>
      <tr><td class="de">wir</td><td class="de"><b>wären</b></td><td>کاش بودیم</td><td class="de">Wir wären gern in Dänemark.</td></tr>
      <tr><td class="de">ihr</td><td class="de"><b>wärt</b></td><td>کاش بودید</td><td class="de">Ihr wärt glücklich.</td></tr>
      <tr><td class="de">sie/Sie</td><td class="de"><b>wären</b></td><td>کاش بودند/باشید</td><td class="de">Sie wären willkommen.</td></tr></table>
      <p class="small">ریشه از گذشته‌ی <span class="de">war</span> + اوملاوت + پسوند: <span class="de">war → wäre</span>. با <span class="de">gern</span> یعنی «دوست داشتم … باشم».</p></div>
      <div><div class="card c-rose"><h3>🎈 ۱) آرزو</h3>
      """ + ex("Ich wäre gern gesund und stark.","کاش سالم و قوی بودم.") + ex("Mein Bruder wäre gern Fußballspieler.","برادرم دوست داشت فوتبالیست باشد.") + """
      </div><div class="card c-teal"><h3>💭 ۲) خیال شرطی با <span class="de">wenn</span></h3>
      """ + ex("Wenn ich reich wäre, wäre ich glücklich.","اگر ثروتمند بودم، خوشبخت بودم.") + ex("Wenn das Wetter besser wäre, wären wir im Park.","اگر هوا بهتر بود، در پارک بودیم.") + """
      <p class="small">در جمله‌ی <span class="de">wenn</span> فعل به آخر می‌رود؛ در جمله‌ی اصلی فعل دومین جای جمله است.</p></div></div></div>
      <div class="cols"><div class="card c-amber"><h3>🙏 ۳) درخواست مؤدبانه</h3>
      """ + ex("Wäre es möglich, heute einen Termin zu bekommen?","ممکن است امروز نوبت بگیرم؟") + ex("Wäre ein Termin am Freitag möglich?","نوبت جمعه ممکن است؟") + """
      </div><div class="card c-green"><h3>💡 ۴) پیشنهاد و جمله‌های آماده</h3>
      """ + ex("An deiner Stelle wäre ich ruhig.","اگر جای تو بودم آرام می‌ماندم.") + ex("Das wäre schön! / Das wäre toll!","چه خوب می‌شد!") + ex("Es wäre besser, zu Hause zu bleiben.","بهتر بود خانه بمانی.") + """
      </div></div>
      """ + why('واقعیت با <span class="de">bin/ist</span> گفته می‌شود (<span class="de">Ich bin müde</span>)، اما آرزو و خیال با <span class="de">wäre</span>. شغل و ملیت بعد از <span class="de">wäre</span> هم بدون حرف تعریف می‌آیند: <span class="de">Ich wäre gern Arzt / Spanier.</span>')
      + trap('<span class="de">Ich wäre gern <b>ein</b> Arzt</span> ❌ ← <span class="de">Ich wäre gern Arzt</span> ✅ &nbsp;|&nbsp; <span class="de">Wenn ich wäre reich</span> ❌ ← <span class="de">Wenn ich reich wäre</span> ✅')
      + """<div class="card c-blue"><h3>🎯 تمرین سریع (پاسخ پایین صفحه)</h3>
      <p class="de">1) Du ___ ein guter Arzt. &nbsp; 2) Wir ___ gern gesund. &nbsp; 3) ___ es möglich, morgen zu kommen? &nbsp; 4) Wenn sie mehr Zeit ___, ___ sie glücklicher. &nbsp; 5) An deiner Stelle ___ ich beim Arzt.</p>
      <p class="tiny">پاسخ‌ها: <span class="de">1 wärst · 2 wären · 3 Wäre · 4 wäre, wäre · 5 wäre</span></p></div>"""))
    # 3 bis/seit/ab
    P.append(page(3,"گرامر ۲ · Temporale Präpositionen",'زمان: <span class="de">bis · von … bis · seit · ab</span> 🕐',
      glance('<span class="de"><b>bis</b></span> = تا (پایان)، <span class="de"><b>von … bis</b></span> = از … تا (بازه)، <span class="de"><b>seit</b></span> = از (گذشته تا حالا، با Dativ)، <span class="de"><b>ab</b></span> = از (آینده به بعد، با Dativ).')
      + """<div class="timeline"><div class="tl-dot" style="background:#14b8a6">8</div><div class="tl-line"></div><div class="tl-dot" style="background:#6d28d9">12</div><div class="tl-line"></div><div class="tl-dot" style="background:#f43f5e">18</div></div>
      <table><tr><th class="de">Präposition</th><th>معنی و جهت زمان</th><th class="de">Beispiele</th><th>نکته</th></tr>
      <tr><td class="de"><b>bis</b></td><td>تا — نقطه‌ی پایان</td><td class="de">bis morgen / bis Freitag / bis 18 Uhr / bis nächsten Montag</td><td>با اسم: Akkusativ</td></tr>
      <tr><td class="de"><b>von … bis …</b></td><td>از … تا … — بازه</td><td class="de">von Montag bis Freitag / von 9 bis 17 Uhr</td><td>بدون حرف تعریف در ساعت/روز</td></tr>
      <tr><td class="de"><b>seit</b> + Dativ</td><td>از گذشته تا امروز</td><td class="de">seit gestern / seit einer Woche / seit 2024</td><td>فعل معمولاً حال است!</td></tr>
      <tr><td class="de"><b>ab</b> + Dativ</td><td>از آینده به بعد</td><td class="de">ab morgen / ab nächster Woche / ab 8 Uhr</td><td>شروع در آینده</td></tr></table>
      <div class="cols"><div class="card c-teal"><h3>مثال‌های بیشتر</h3>
      """ + ex("Die Apotheke ist bis 20 Uhr offen.","داروخانه تا ۸ شب باز است.") + ex("Ich arbeite von Montag bis Freitag, von 9 bis 17 Uhr.","دوشنبه تا جمعه، ۹ تا ۵ کار می‌کنم.") + """
      </div><div class="card c-violet"><h3><span class="de">seit</span> در مطب — خیلی مهم!</h3>
      """ + ex("— Seit wann haben Sie Fieber? — Seit gestern.","از کی تب دارید؟ از دیروز.") + ex("Ich bin seit drei Tagen krank.","سه روز است بیمارم.") + ex("Sie lernt seit einem Jahr Deutsch.","یک سال است آلمانی یاد می‌گیرد.") + """
      <p class="small">فارسی می‌گوید «سه روز است بیمارم»؛ آلمانی هم فعل حال می‌آورد، نه گذشته.</p></div></div>
      <div class="card c-green"><h3>💊 برنامه‌ی دارو (جدول کامل)</h3>
      <table><tr><th class="de">Wann?</th><th class="de">Was?</th><th class="de">Wie oft?</th><th>توضیح فارسی</th></tr>
      <tr><td class="de">morgens</td><td class="de">1 Tablette</td><td class="de">täglich</td><td>هر صبح یک قرص</td></tr>
      <tr><td class="de">mittags</td><td class="de">1 Tablette</td><td class="de">nach dem Essen</td><td>ظهر، بعد از غذا</td></tr>
      <tr><td class="de">abends</td><td class="de">Salbe</td><td class="de">2-mal täglich</td><td>عصر پماد؛ روزی دو بار</td></tr>
</table></div>
      """ + trap('<span class="de">bis den Freitag</span> ❌ ← <span class="de">bis Freitag</span> ✅ &nbsp;|&nbsp; <span class="de">seit drei Tage</span> ❌ ← <span class="de">seit drei Tagen</span> ✅ (Dativ جمع <span class="de">-n</span> می‌گیرد) &nbsp;|&nbsp; <span class="de">Ich war seit gestern krank</span> برای «از دیروز بیمارم» ❌ ← <span class="de">Ich bin seit gestern krank</span> ✅')
      + """<div class="card c-blue"><h3>🎯 تمرین سریع</h3><p class="de">1) Die Praxis ist ___ 8 ___ 12 Uhr offen. 2) Ich habe ___ Montag Husten. 3) ___ morgen nehme ich keine Tabletten mehr. 4) Bleiben Sie ___ Freitag zu Hause.</p>
      <p class="tiny">پاسخ‌ها: <span class="de">1 von…bis · 2 seit · 3 Ab · 4 bis</span></p></div>"""))
    # 4 comparison formation
    P.append(page(4,"گرامر ۳ · Komparativ & Superlativ",'ساختن مقایسه: سالم، سالم‌تر، سالم‌ترین 📈',
      glance('قاعده: تفضیلی = صفت + <span class="de"><b>-er</b></span>؛ برترین = <span class="de"><b>am …-sten</b></span>. چند صفت اوملاوت می‌گیرند و چند تا کاملاً بی‌قاعده‌اند — جدول را حفظ کنید.')
      + """<div class="scale">
        <div class="bar" style="height:11mm;background:#14b8a6">gesund<br><small>سالم</small></div>
        <div class="bar" style="height:16mm;background:#6d28d9">gesünder<br><small>سالم‌تر</small></div>
        <div class="bar" style="height:21mm;background:#db2777">am gesündesten<br><small>سالم‌ترین</small></div>
        <div class="bar" style="height:11mm;background:#f59e0b">glücklich</div>
        <div class="bar" style="height:16mm;background:#2563eb">glücklicher</div>
        <div class="bar" style="height:21mm;background:#16a34a">am glücklichsten</div>
      </div>
      <table><tr><th class="de">Positiv</th><th class="de">Komparativ</th><th class="de">Superlativ</th><th>معنی</th><th>قاعده</th></tr>
      <tr><td class="de">glücklich</td><td class="de">glücklicher</td><td class="de">am glücklichsten</td><td>خوشحال</td><td>معمولی</td></tr>
      <tr><td class="de">freundlich</td><td class="de">freundlicher</td><td class="de">am freundlichsten</td><td>مهربان</td><td>معمولی</td></tr>
      <tr><td class="de">schnell</td><td class="de">schneller</td><td class="de">am schnellsten</td><td>سریع</td><td>معمولی</td></tr>
      <tr><td class="de">groß</td><td class="de">größer</td><td class="de">am größten</td><td>بزرگ</td><td>اوملاوت</td></tr>
      <tr><td class="de">gesund</td><td class="de">gesünder</td><td class="de">am gesündesten</td><td>سالم</td><td>اوملاوت</td></tr>
      <tr><td class="de">stark</td><td class="de">stärker</td><td class="de">am stärksten</td><td>قوی</td><td>اوملاوت</td></tr>
      <tr><td class="de">jung</td><td class="de">jünger</td><td class="de">am jüngsten</td><td>جوان</td><td>اوملاوت</td></tr>
      <tr><td class="de">gut</td><td class="de"><b>besser</b></td><td class="de"><b>am besten</b></td><td>خوب</td><td>⚠️ بی‌قاعده</td></tr>
      <tr><td class="de">viel</td><td class="de"><b>mehr</b></td><td class="de"><b>am meisten</b></td><td>زیاد</td><td>⚠️ بی‌قاعده</td></tr>
      <tr><td class="de">gern</td><td class="de"><b>lieber</b></td><td class="de"><b>am liebsten</b></td><td>با میل</td><td>⚠️ بی‌قاعده</td></tr>
      <tr><td class="de">hoch</td><td class="de">höher</td><td class="de">am höchsten</td><td>بلند/بالا</td><td>⚠️ خاص</td></tr>
      <tr><td class="de">nah</td><td class="de">näher</td><td class="de">am nächsten</td><td>نزدیک</td><td>⚠️ خاص</td></tr></table>
      <div class="cols"><div class="card c-teal"><h3>برترین قبل از اسم</h3>
      """ + ex("Sie ist die beste Ärztin in der Stadt.","او بهترین پزشک شهر است.") + ex("Das ist der glücklichste Tag.","این خوشبخت‌ترین روز است.") + """
      <p class="small">قبل از اسم: <span class="de">der/die/das + …-ste</span>؛ بعد از فعل: <span class="de">am …-sten</span>.</p></div>
      <div class="card c-amber"><h3>تقویت مقایسه</h3>
      """ + ex("Viel gesünder! / Etwas besser. / Immer besser.","خیلی سالم‌تر! / کمی بهتر. / هر روز بهتر.") + ex("Es geht mir immer besser.","حالم روزبه‌روز بهتر می‌شود.") + """
      <p class="small"><span class="de">immer + Komparativ</span> = روزبه‌روز …تر.</p></div></div>
      """ + trap('<span class="de">mehr gut</span> ❌ ← <span class="de">besser</span> ✅ &nbsp;|&nbsp; <span class="de">am gutsten</span> ❌ ← <span class="de">am besten</span> ✅ &nbsp;|&nbsp; <span class="de">gesunder</span> بدون اوملاوت در این درس ❌ ← <span class="de">gesünder</span> ✅')
      + """<div class="card c-blue"><h3>🎯 تمرین سریع: شکل درست را بسازید</h3>
      <p class="de">gut → ___ → ___ &nbsp;·&nbsp; viel → ___ → ___ &nbsp;·&nbsp; gern → ___ → ___ &nbsp;·&nbsp; stark → ___ → ___</p>
      <p class="tiny">پاسخ‌ها: <span class="de">besser, am besten · mehr, am meisten · lieber, am liebsten · stärker, am stärksten</span></p></div>"""))
    # 5 genauso vs als
    P.append(page(5,"گرامر ۳ب · Vergleichen",'برابر یا نابرابر؟ <span class="de">genauso … wie</span> در برابر <span class="de">als</span> ⚖️',
      glance('برابرند ← <span class="de"><b>genauso + صفت ساده + wie</b></span>. یکی بیشتر/بهتر است ← <span class="de"><b>تفضیلی + als</b></span>. این دو هرگز جابه‌جا نمی‌شوند.')
      + """<div class="cols"><div class="card c-teal"><h3>🟰 برابری</h3>
      <p class="de"><b>genauso / so / ebenso + Adjektiv + wie</b></p>
      """ + ex("Er ist genauso groß wie sein Bruder.","هم‌قد برادرش است.") + ex("Sie ist so freundlich wie ihre Mutter.","به مهربانی مادرش است.") + ex("Heute bin ich genauso müde wie gestern.","امروز به خستگی دیروزم.") + """
      </div><div class="card c-rose"><h3>📈 نابرابری</h3>
      <p class="de"><b>Komparativ + als</b></p>
      """ + ex("Heute geht es mir besser als gestern.","امروز بهتر از دیروزم.") + ex("Gesundheit ist wichtiger als Geld.","سلامتی مهم‌تر از پول است.") + ex("Sport ist gesünder als Stress.","ورزش سالم‌تر از استرس است.") + """
      </div></div>
      <table><tr><th>موقعیت</th><th class="de">Struktur</th><th class="de">Beispiel</th><th>ترجمه</th></tr>
      <tr><td>برابر</td><td class="de">genauso … wie</td><td class="de">genauso glücklich wie du</td><td>به خوشبختی تو</td></tr>
      <tr><td>تقریباً برابر</td><td class="de">fast so … wie</td><td class="de">fast so groß wie ich</td><td>تقریباً هم‌قد من</td></tr>
      <tr><td>نابرابر</td><td class="de">…er als</td><td class="de">glücklicher als früher</td><td>خوشحال‌تر از قبل</td></tr>
      <tr><td>خیلی نابرابر</td><td class="de">viel …er als</td><td class="de">viel gesünder als früher</td><td>خیلی سالم‌تر از قبل</td></tr>
      <tr><td>کمتر</td><td class="de">weniger … als</td><td class="de">weniger Stress als gestern</td><td>استرس کمتر از دیروز</td></tr>
      <tr><td>روزبه‌روز</td><td class="de">immer …er</td><td class="de">immer gesünder</td><td>روزبه‌روز سالم‌تر</td></tr></table>
      <div class="card c-violet"><h3>📊 نمودار خوشبختی من (مثال)</h3>
      <div class="scale">
        <div class="bar" style="height:10mm;background:#f43f5e">Stress<br><small>gestern</small></div>
        <div class="bar" style="height:15mm;background:#f59e0b">Schlaf<br><small>heute</small></div>
        <div class="bar" style="height:19mm;background:#14b8a6">Sport<br><small>heute</small></div>
        <div class="bar" style="height:23mm;background:#6d28d9">Glück<br><small>morgen</small></div>
      </div>
      <p class="de">Heute bin ich weniger gestresst als gestern und viel glücklicher.</p></div>
      """ + trap('<span class="de">größer <b>wie</b> ich</span> ❌ ← <span class="de">größer <b>als</b> ich</span> ✅ &nbsp;|&nbsp; <span class="de">genauso größer wie</span> ❌ ← <span class="de">genauso groß wie</span> ✅ (بعد از <span class="de">genauso</span> صفت ساده می‌آید)')
      + """<div class="card c-blue"><h3>🎯 تمرین سریع</h3>
      <p class="de">1) Er ist genauso alt ___ ich. 2) Sie ist jünger ___ er. 3) Das Medikament ist ___ (gut) als das alte. 4) Ich trinke ___ Wasser als früher. (viel)</p>
      <p class="tiny">پاسخ‌ها: <span class="de">1 wie · 2 als · 3 besser · 4 mehr</span></p></div>"""))
    # 6 adjective nominativ
    P.append(page(6,"گرامر ۴ · Adjektivdeklination",'پسوند صفت بعد از <span class="de">ein/eine</span> — Nominativ 🧩',
      glance('وقتی <span class="de">ein</span> پسوند ندارد (مذکر/خنثی)، صفت نشانه‌ی جنس را می‌گیرد: <span class="de"><b>ein guter Arzt · ein gutes Medikament</b></span>. مؤنث <span class="de">-e</span>، جمع <span class="de">-en</span>.')
      + """<table><tr><th>جنس</th><th class="de">ein-Wort + Adjektiv + Nomen</th><th>پسوند</th><th class="de">weitere Beispiele</th></tr>
      <tr><td><span class="der"><b>der</b></span> مذکر</td><td class="de">ein gut<b>er</b> Arzt</td><td><b>-er</b></td><td class="de">mein neuer Plan · kein guter Tag</td></tr>
      <tr><td><span class="die"><b>die</b></span> مؤنث</td><td class="de">eine gut<b>e</b> Ärztin</td><td><b>-e</b></td><td class="de">meine neue Chance · keine gute Idee</td></tr>
      <tr><td><span class="das"><b>das</b></span> خنثی</td><td class="de">ein gut<b>es</b> Medikament</td><td><b>-es</b></td><td class="de">mein neues Buch · kein gutes Gefühl</td></tr>
      <tr><td>جمع</td><td class="de">keine gut<b>en</b> Ärzte</td><td><b>-en</b></td><td class="de">meine neuen Freunde · keine starken Tabletten</td></tr></table>
      <p class="small">همین قاعده برای همه‌ی <span class="de">ein-Wörter</span> است: <span class="de">ein, kein, mein, dein, sein, ihr, unser, euer</span>.</p>
      <div class="grid2">
      <div class="card c-blue"><h3>🔵 مذکر <span class="de">-er</span></h3>
      """ + ex("Das ist ein freundlicher Arzt.","پزشک مهربانی است.") + ex("Mein neuer Hausarzt ist geduldig.","پزشک خانواده‌ی جدیدم صبور است.") + ex("Ein glücklicher Mensch lacht viel.","آدم خوشبخت زیاد می‌خندد.") + """
      </div><div class="card c-rose"><h3>🌸 مؤنث <span class="de">-e</span></h3>
      """ + ex("Das ist eine geduldige Ärztin.","پزشک صبوری است.") + ex("Meine neue Gewohnheit ist Sport.","عادت جدیدم ورزش است.") + ex("Eine gesunde Ernährung ist wichtig.","تغذیه‌ی سالم مهم است.") + """
      </div><div class="card c-green"><h3>🟢 خنثی <span class="de">-es</span></h3>
      """ + ex("Das ist ein gutes Medikament.","داروی خوبی است.") + ex("Ein ruhiges Leben macht glücklich.","زندگی آرام خوشبخت می‌کند.") + ex("Mein neues Ziel ist Gesundheit.","هدف جدیدم سلامتی است.") + """
      </div><div class="card c-amber"><h3>🟡 جمع <span class="de">-en</span></h3>
      """ + ex("Das sind keine guten Ärzte.","پزشکان خوبی نیستند.") + ex("Meine neuen Freunde sind hilfsbereit.","دوستان جدیدم کمک‌رسان‌اند.") + ex("Keine starken Schmerzen mehr!","دیگر درد شدید ندارم!") + """
      </div></div>
      """ + why('در <span class="de">ein guter Arzt</span> حرف تعریف ساکت است، پس صفت نشانه‌ی جنس را می‌گیرد؛ در <span class="de">eine gute Ärztin</span> خودِ <span class="de">eine</span> نشانه دارد.')
      + trap('صفت بعد از فعل پسوند نمی‌گیرد: <span class="de">Der Arzt ist gut<b>er</b></span> ❌ ← <span class="de">Der Arzt ist gut</span> ✅. پسوند فقط قبل از اسم است.')
      + """<div class="card c-blue"><h3>🎯 تمرین سریع</h3>
      <p class="de">ein ___ Tag (schön) · eine ___ Frau (mutig) · ein ___ Kind (fröhlich) · mein ___ Freund (ehrlich) · keine ___ Tabletten (stark) · eine ___ Chance (neu)</p>
      <p class="tiny">پاسخ‌ها: <span class="de">schöner · mutige · fröhliches · ehrlicher · starken · neue</span></p></div>"""))
    # 7 adjective akkusativ extra + mistakes
    P.append(page(7,"گرامر ۴ب · Extra",'صفت در Akkusativ و دام‌های مهم ⚠️',
      glance('این صفحه <b>اضافه‌ی مفید</b> است: در مفعولی فقط مذکر عوض می‌شود (<span class="de"><b>einen guten Arzt</b></span>)؛ مؤنث، خنثی و جمع مثل Nominativ می‌مانند.')
      + """<table><tr><th>جنس</th><th class="de">Nominativ</th><th class="de">Akkusativ</th><th class="de">Beispielsatz</th></tr>
      <tr><td><span class="der"><b>der</b></span></td><td class="de">ein guter Arzt</td><td class="de">einen gut<b>en</b> Arzt</td><td class="de">Ich suche einen guten Arzt.</td></tr>
      <tr><td><span class="die"><b>die</b></span></td><td class="de">eine gute Ärztin</td><td class="de">eine gut<b>e</b> Ärztin</td><td class="de">Ich kenne eine gute Ärztin.</td></tr>
      <tr><td><span class="das"><b>das</b></span></td><td class="de">ein gutes Medikament</td><td class="de">ein gut<b>es</b> Medikament</td><td class="de">Ich brauche ein gutes Medikament.</td></tr>
      <tr><td>جمع</td><td class="de">keine guten Ärzte</td><td class="de">keine gut<b>en</b> Ärzte</td><td class="de">Ich mag keine starken Tabletten.</td></tr></table>
      <div class="cols"><div class="card c-violet"><h3>جمله‌های مفعولی درس</h3>
      """ + ex("Ich habe einen neuen Termin.","نوبت جدیدی دارم.") + ex("Sie nimmt eine starke Tablette.","یک قرص قوی می‌خورد.") + ex("Er sucht einen ruhigen Ort.","دنبال جای آرامی است.") + ex("Wir brauchen einen guten Plan.","به برنامه‌ی خوبی نیاز داریم.") + """
      </div><div class="card c-teal"><h3>نمودار تصمیم‌گیری</h3>
      <div class="flow"><div style="background:#14b8a6">فاعل است؟<br><span class="de">Nominativ</span></div><span>←</span><div style="background:#6d28d9">مفعول است؟<br><span class="de">Akkusativ</span></div><span>←</span><div style="background:#db2777">مذکر؟<br><span class="de">-en</span></div></div>
      <p class="small">فقط اگر هر سه جواب «مفعول + مذکر» بود، پسوند <span class="de">-en</span> و <span class="de">einen/meinen/keinen</span> می‌آید.</p></div></div>
      <div class="card c-rose"><h3>⚠️ اشتباه‌های رایج این درس (همه با هم)</h3>
      <table><tr><th class="de">falsch ❌</th><th class="de">richtig ✅</th><th>دلیل</th></tr>
      <tr><td class="de">größer wie ich</td><td class="de">größer als ich</td><td>نابرابری با als</td></tr>
      <tr><td class="de">genauso größer wie</td><td class="de">genauso groß wie</td><td>برابری با صفت ساده</td></tr>
      <tr><td class="de">ein gute Arzt</td><td class="de">ein guter Arzt</td><td>مذکر Nominativ: -er</td></tr>
      <tr><td class="de">Ich suche ein guter Arzt</td><td class="de">Ich suche einen guten Arzt</td><td>مفعول مذکر: -en</td></tr>
      <tr><td class="de">seit drei Tage krank</td><td class="de">seit drei Tagen krank</td><td>seit + Dativ</td></tr>
      <tr><td class="de">Ich wäre gern ein Arzt</td><td class="de">Ich wäre gern Arzt</td><td>شغل بدون حرف تعریف</td></tr></table></div>
      <div class="card c-blue"><h3>🎯 تمرین سریع</h3>
      <p class="de">1) Ich brauche einen ___ Arzt. (gut) 2) Das ist eine ___ Ärztin. (freundlich) 3) Er hat ein ___ Gefühl. (gut) 4) Sie sucht keine ___ Tabletten. (stark)</p>
      <p class="tiny">پاسخ‌ها: <span class="de">1 guten · 2 freundliche · 3 gutes · 4 starken</span></p></div>"""))
    # 8 body & pain
    labels = [("der Kopf","سر"),("das Gesicht","صورت"),("das Auge","چشم"),("das Ohr","گوش"),("die Nase","بینی"),("der Mund","دهان"),("der Zahn","دندان"),("der Hals","گلو"),("die Schulter","شانه"),("die Brust","سینه"),("das Herz","قلب"),("der Arm","بازو"),("die Hand","دست"),("der Finger","انگشت"),("der Bauch","شکم"),("der Magen","معده"),("der Rücken","کمر"),("die Haut","پوست"),("das Bein","پا"),("das Knie","زانو"),("der Fuß","کف پا")]
    pills = "".join(f'<span class="pill" style="background:#ede9fe;color:#4c1d95;font-size:11.3pt;padding:.6mm 2.6mm"><span class="de">{d}</span> · {f}</span>' for d,f in labels)
    P.append(page(8,"صحبت کردن · Körper & Schmerz",'بدن، درد و نشانه‌ها 🩺',
      glance('درد را سه‌جور بگویید: <span class="de"><b>Mein Rücken tut weh. / Ich habe Kopfschmerzen. / Ich habe Schmerzen im Hals.</b></span>')
      + f"""<div class="cols"><div class="card c-violet" style="text-align:center;flex:.75">
        <svg width="96" height="192" viewBox="0 0 150 300">
          <circle cx="75" cy="34" r="26" fill="#fcd9b8" stroke="#6d28d9" stroke-width="3"/>
          <circle cx="66" cy="30" r="3.5" fill="#241b3a"/><circle cx="84" cy="30" r="3.5" fill="#241b3a"/>
          <path d="M64 44 Q75 52 86 44" stroke="#db2777" stroke-width="3" fill="none" stroke-linecap="round"/>
          <rect x="63" y="60" width="24" height="16" rx="6" fill="#fcd9b8"/>
          <path d="M45 82 Q75 70 105 82 L100 160 L50 160 Z" fill="#14b8a6"/>
          <path d="M75 104 c-10-12-26-2-18 10 c5 8 18 14 18 14 s13-6 18-14 c8-12-8-22-18-10z" fill="#f43f5e"/>
          <path d="M48 88 L22 150" stroke="#fcd9b8" stroke-width="15" stroke-linecap="round"/>
          <path d="M102 88 L128 150" stroke="#fcd9b8" stroke-width="15" stroke-linecap="round"/>
          <path d="M58 162 L54 252" stroke="#4c1d95" stroke-width="19" stroke-linecap="round"/>
          <path d="M92 162 L96 252" stroke="#4c1d95" stroke-width="19" stroke-linecap="round"/>
          <ellipse cx="50" cy="262" rx="15" ry="7" fill="#241b3a"/><ellipse cx="100" cy="262" rx="15" ry="7" fill="#241b3a"/>
        </svg><p><b>قلب</b> <span class="de">das Herz</span> ❤️ · <b>سر</b> <span class="de">der Kopf</span></p></div>
        <div style="flex:1.6"><div class="card c-teal"><h3>اعضای بدن (۲۱ واژه)</h3><p>{pills}</p></div>
        <div class="card c-rose"><h3>سه الگوی گفتن درد</h3>
        <table><tr><th class="de">Muster</th><th class="de">Beispiele</th><th>فارسی</th></tr>
        <tr><td class="de">… tut weh</td><td class="de">Mein Kopf / Rücken / Zahn tut weh. Meine Augen tun weh.</td><td>…م درد می‌کند (جمع: tun)</td></tr>
        <tr><td class="de">Ich habe …schmerzen</td><td class="de">Kopfschmerzen, Zahnschmerzen, Bauchschmerzen, Rückenschmerzen</td><td>سردرد/دندان‌درد/دل‌درد/کمردرد دارم</td></tr>
        <tr><td class="de">Schmerzen in/im …</td><td class="de">Schmerzen im Hals, im Bauch, in der Brust, im Rücken</td><td>درد در گلو/شکم/سینه/کمر</td></tr></table></div></div></div>
      <div class="grid3">
      <div class="card c-amber"><h3>🌡️ دماسنج بدن</h3>
        <div class="scale"><div class="bar" style="height:9mm;background:#22c55e">36,5°</div><div class="bar" style="height:13mm;background:#84cc16">37,5°</div><div class="bar" style="height:17mm;background:#f59e0b">38,5°</div><div class="bar" style="height:21mm;background:#ef4444">39,5°</div></div>
        <p class="small de">normal · leichtes Fieber · Fieber · hohes Fieber</p></div>
      <div class="card c-violet"><h3>🤒 نشانه‌ها</h3>
        <p class="de">Fieber · Husten · Schnupfen · Übelkeit · Schwindel · Durchfall · Allergie · Entzündung</p>
        <p class="small">تب، سرفه، آبریزش بینی، تهوع، سرگیجه، اسهال، حساسیت، التهاب</p></div>
      <div class="card c-green"><h3>😊 از استرس تا خوشبختی</h3>
        <p style="font-size:19pt">😖 ← 😐 ← 🙂 ← 😄</p>
        <p class="de">gestresst · müde · zufrieden · glücklich</p>
        <p class="small">خواب + حرکت + غذای سالم + دوستان = استرس کمتر</p></div></div>
      """ + why('دام: <span class="de">Schmerzen <b>im</b> Hals</span> ✅ نه <span class="de">am Hals</span>؛ جمع: <span class="de">Meine Augen <b>tun</b> weh</span>.')
      + """<div class="card c-blue"><h3>🎯 تمرین سریع: به آلمانی بگویید</h3>
      <p>۱) کمرم درد می‌کند. ۲) سردرد دارم. ۳) در سینه‌ام درد دارم. ۴) چشم‌هایم درد می‌کنند.</p>
      <p class="tiny"><span class="de">Mein Rücken tut weh. · Ich habe Kopfschmerzen. · Ich habe Schmerzen in der Brust. · Meine Augen tun weh.</span></p></div>"""))
    # 9 doctor dialogue
    def dlg(rows):
        return '<div class="card dlg">' + "".join(
            f'<p><b class="de">{who}:</b> <span class="de">{de}</span><br><span class="fa">{fa}</span></p>' for who,de,fa in rows) + '</div>'
    P.append(page(9,"گفت‌وگو ۱ · Beim Arzt",'نزد پزشک — گفت‌وگوی کامل + جمله‌های آماده 🩺',
      glance('جریان ویزیت: سلام و کارت بیمه ← نشانه‌ها ← از کی؟ ← معاینه ← دارو و استراحت ← خداحافظی.')
      + """<div class="flow"><div style="background:#14b8a6">۱. نوبت و کارت بیمه</div><span>←</span><div style="background:#6d28d9">۲. نشانه‌ها</div><span>←</span><div style="background:#db2777">۳. از کی؟</div><span>←</span><div style="background:#f59e0b">۴. معاینه</div><span>←</span><div style="background:#16a34a">۵. دارو و استراحت</div></div>"""
      + dlg([
        ("Arzt","Guten Tag! Was fehlt Ihnen?","سلام! چه‌تان است؟ / کجایتان درد می‌کند؟"),
        ("Patient","Guten Tag, Frau Doktor. Ich habe seit gestern Fieber und starken Husten.","سلام خانم دکتر. از دیروز تب و سرفه‌ی شدید دارم."),
        ("Arzt","Haben Sie auch Schmerzen?","درد هم دارید؟"),
        ("Patient","Ja, mein Hals tut weh und ich habe Kopfschmerzen. Ich bin sehr müde.","بله، گلویم درد می‌کند و سردرد دارم. خیلی خسته‌ام."),
        ("Arzt","Öffnen Sie bitte den Mund. … Sie haben eine Entzündung im Hals, aber keine Grippe.","دهانتان را باز کنید… گلویتان التهاب دارد، اما آنفلوآنزا نیست."),
        ("Patient","Ist das schlimm? Muss ich ins Krankenhaus?","خطرناک است؟ باید بیمارستان بروم؟"),
        ("Arzt","Nein, keine Sorge. Nehmen Sie diese Tabletten dreimal täglich, von heute bis Freitag. Trinken Sie viel Wasser und bleiben Sie zu Hause.","نه، نگران نباشید. این قرص‌ها را روزی سه بار، از امروز تا جمعه بخورید. آب زیاد بنوشید و خانه بمانید."),
        ("Patient","Brauche ich eine Krankschreibung für die Arbeit?","برای کار گواهی استعلاجی لازم دارم؟"),
        ("Arzt","Ja, ich schreibe Sie bis Freitag krank. Wenn es nicht besser wird, kommen Sie wieder.","بله، تا جمعه برایتان استعلاجی می‌نویسم. اگر بهتر نشد، دوباره بیایید."),
        ("Patient","Vielen Dank! Auf Wiedersehen.","خیلی ممنون! خداحافظ."),
        ("Arzt","Gute Genesung!","بهبودی سریع! / زود خوب شوید!"),
      ])
      + """<div class="cols"><div class="card c-teal"><h3>🗣️ جمله‌های آماده‌ی بیمار</h3>
      <p class="de">Ich brauche einen Termin. · Mir geht es nicht gut. · Ich habe Fieber / Husten / Schmerzen. · Seit gestern / seit drei Tagen. · Ist das schlimm? · Brauche ich ein Rezept?</p></div>
      <div class="card c-violet"><h3>🩺 جمله‌های پزشک (بشنوید و بفهمید)</h3>
      <p class="de">Was fehlt Ihnen? · Seit wann? · Öffnen Sie den Mund. · Keine Sorge. · Nehmen Sie … täglich. · Bleiben Sie zu Hause. · Gute Genesung!</p></div></div>"""))
    # 10 pharmacy
    P.append(page(10,"گفت‌وگو ۲ · In der Apotheke",'در داروخانه — نسخه، دوز و برنامه‌ی دارو 💊',
      glance('در داروخانه سه چیز را دقیق بپرسید: <b>چند تا؟ چند بار در روز؟ تا کی؟</b> — <span class="de">Wie viele? Wie oft? Bis wann?</span>')
      + dlg([
        ("Patient","Guten Tag, ich habe ein Rezept von meiner Ärztin.","سلام، از پزشکم نسخه دارم."),
        ("Apotheker","Gern. Einen Moment, bitte. … Hier ist Ihr Medikament: Tabletten und eine Salbe.","حتماً. یک لحظه… این داروی شماست: قرص و یک پماد."),
        ("Patient","Wie oft muss ich die Tabletten nehmen?","قرص‌ها را چند بار باید بخورم؟"),
        ("Apotheker","Dreimal täglich: morgens, mittags und abends, immer nach dem Essen. Von heute bis Sonntag.","روزی سه بار: صبح، ظهر و عصر، همیشه بعد از غذا. از امروز تا یکشنبه."),
        ("Patient","Und die Salbe?","و پماد چطور؟"),
        ("Apotheker","Die Salbe zweimal täglich auf den Hals. Sie ist genauso gut wie die alte, aber leichter.","پماد روزی دو بار روی گلو. به خوبی قبلی است، اما سبک‌تر."),
        ("Patient","Was kostet das zusammen?","همه‌اش با هم چقدر می‌شود؟"),
        ("Apotheker","Die Krankenkasse bezahlt die Tabletten. Die Salbe kostet fünf Euro.","بیمه قرص‌ها را می‌پردازد. پماد پنج یورو است."),
        ("Patient","Gut, ich nehme beides. Vielen Dank!","خوب، هر دو را می‌برم. خیلی ممنون!"),
        ("Apotheker","Gern geschehen. Gute Genesung!","خواهش می‌کنم. زود خوب شوید!"),
      ])
      + """<div class="cols"><div class="card c-green"><h3>📋 جدول دوز دارو</h3>
      <table><tr><th class="de">Medikament</th><th class="de">Wie oft?</th><th class="de">Wann?</th><th class="de">Bis wann?</th></tr>
      <tr><td class="de">Tabletten</td><td class="de">3-mal täglich</td><td class="de">nach dem Essen</td><td class="de">bis Sonntag</td></tr>
      <tr><td class="de">Salbe</td><td class="de">2-mal täglich</td><td class="de">morgens/abends</td><td class="de">bis Freitag</td></tr>
      <tr><td class="de">Tee + Wasser</td><td class="de">oft</td><td class="de">immer</td><td class="de">bis es besser ist</td></tr></table></div>
      <div class="card c-amber"><h3>🗣️ جمله‌های آماده</h3>
      <p class="de">Ich habe ein Rezept. · Wie oft muss ich das nehmen? · Vor oder nach dem Essen? · Was kostet das? · Bezahlt die Krankenkasse? · Ich brauche ein Pflaster.</p>
      <p class="small"><span class="de">vor dem Essen</span> = قبل از غذا · <span class="de">nach dem Essen</span> = بعد از غذا · <span class="de">auf nüchternen Magen</span> = ناشتا (خارج از درس)</p></div></div>"""))
    # 11 happiness
    P.append(page(11,"گفت‌وگو ۳ · Glück & Stress",'خوشبختی، استرس و آرزوها 🌿',
      glance('درباره‌ی خوشبختی با سه ابزار حرف بزنید: آرزو با <span class="de">wäre</span>، مقایسه با <span class="de">als/wie</span> و عادت‌های سالم.')
      + dlg([
        ("Sara","Du siehst heute viel glücklicher aus als letzte Woche!","امروز خیلی خوشحال‌تر از هفته‌ی پیش به نظر می‌رسی!"),
        ("Ali","Ja, ich schlafe besser und mache jeden Tag Sport. Ich habe weniger Stress als früher.","بله، بهتر می‌خوابم و هر روز ورزش می‌کنم. استرسم کمتر از قبل است."),
        ("Sara","Was macht dich am glücklichsten?","چه چیزی بیشتر از همه خوشبختت می‌کند؟"),
        ("Ali","Zeit mit Freunden. Und ich wäre gern öfter in der Natur.","وقت با دوستان. و دوست داشتم بیشتر در طبیعت باشم."),
        ("Sara","Ich wäre gern genauso ruhig wie du. Ich bin oft nervös.","کاش به آرامی تو بودم. من اغلب مضطربم."),
        ("Ali","An deiner Stelle wäre ich jeden Abend eine Stunde ohne Handy.","اگر جای تو بودم، هر عصر یک ساعت بدون موبایل بودم."),
        ("Sara","Gute Idee! Gesundheit ist wichtiger als Geld, oder?","ایده‌ی خوبی است! سلامتی مهم‌تر از پول است، نه؟"),
        ("Ali","Genau. Ein glücklicher Mensch braucht guten Schlaf, Bewegung und ehrliche Freunde.","دقیقاً. آدم خوشبخت خواب خوب، تحرک و دوستان صادق می‌خواهد."),
      ])
      + """<div class="grid3">
      <div class="card c-green"><h3>🌿 عادت‌های سالم</h3><p class="de">gut schlafen · Sport machen · gesund essen · viel Wasser trinken · Freunde treffen</p>
      <div class="scale"><div class="bar" style="height:10mm;background:#22c55e">Schlaf</div><div class="bar" style="height:15mm;background:#14b8a6">Sport</div><div class="bar" style="height:20mm;background:#6d28d9">Freunde</div></div></div>
      <div class="card c-rose"><h3>😖 ضد استرس</h3><p class="de">tief atmen · Musik hören · spazieren gehen · Pausen machen · positiv denken</p>
      <p class="small">نفس عمیق، موسیقی، پیاده‌روی، استراحت، مثبت‌اندیشی</p></div>
      <div class="card c-violet"><h3>🗣️ جمله‌های آماده</h3><p class="de">Was macht dich glücklich? · Ich bin zufrieden mit … · Mein Traum ist … · Ich wäre gern … · Das ist wichtiger als …</p></div></div>
      <div class="card c-blue"><h3>✍️ درباره‌ی خودتان بنویسید (۴ جمله)</h3>
      <p class="de">Ich bin glücklich, wenn … · Ich wäre gern … · … ist wichtiger als … · Am liebsten … ich …</p></div>"""))
    # 12-14 vocab dense
    P.extend(vocab_pages(12))
    # 15 guided exercises
    P.append(page(15,"تمرین راهنما · Übungen",'۲۴ تمرین راهنما — همه‌ی گرامر درس ✍️',
      glance('اول همه را حل کنید، بعد پاسخ‌ها را در صفحه‌ی ۱۸ چک کنید. هر بخش یک قاعده را تمرین می‌دهد.')
      + """<div class="grid2">
      <div class="card c-violet"><h3>الف) <span class="de">wäre</span> را کامل کنید</h3>
      <p class="de">1) Ich ___ gern gesund.<br>2) Du ___ ein guter Arzt.<br>3) Wir ___ gern in Dänemark.<br>4) ___ es möglich, heute zu kommen?<br>5) Wenn ich reich ___, ___ ich glücklich.<br>6) An deiner Stelle ___ ich ruhig.</p></div>
      <div class="card c-teal"><h3>ب) <span class="de">bis / von…bis / seit / ab</span></h3>
      <p class="de">7) Die Praxis ist ___ 8 ___ 12 Uhr offen.<br>8) Ich bin ___ Montag krank.<br>9) Bleiben Sie ___ Freitag zu Hause.<br>10) ___ morgen arbeite ich wieder.<br>11) Er lernt ___ einem Jahr Deutsch.<br>12) Die Apotheke ist ___ 20 Uhr offen.</p></div>
      <div class="card c-rose"><h3>ج) مقایسه بسازید</h3>
      <p class="de">13) Heute geht es mir ___ als gestern. (gut)<br>14) Sie ist genauso ___ wie ihre Schwester. (freundlich)<br>15) Sport ist ___ als Stress. (gesund)<br>16) Er ist der ___ Arzt hier. (gut)<br>17) Ich trinke ___ Wasser als früher. (viel)<br>18) Am ___ trinke ich Tee. (gern)</p></div>
      <div class="card c-blue"><h3>د) پسوند صفت</h3>
      <p class="de">19) Das ist ein ___ Arzt. (freundlich)<br>20) Das ist eine ___ Ärztin. (geduldig)<br>21) Ich brauche ein ___ Medikament. (gut)<br>22) Ich suche einen ___ Arzt. (gut)<br>23) Meine ___ Freunde helfen mir. (neu)<br>24) Ein ___ Mensch lacht viel. (glücklich)</p></div></div>
      <div class="card c-amber"><h3>🗣️ گفت‌وگو را کامل کنید (شفاهی)</h3>
      <p class="de">— Was ___ Ihnen? — Ich habe seit ___ Fieber. — Nehmen Sie die Tabletten ___ Freitag. — Vielen Dank, Frau Doktor. — Gute ___!</p></div>
      <div class="grid2"><div class="card c-violet"><h3>✍️ نوشتن آزاد</h3>
      <p class="de">Schreiben Sie 5 Sätze: Was macht Sie glücklich? Was wäre Ihr Wunsch? Was ist gesünder: Sport oder Stress? Seit wann lernen Sie Deutsch? Bis wann arbeiten Sie heute?</p></div>
      <div class="card c-teal"><h3>🧠 مرور واژه</h3>
      <p class="de">der Schmerz · das Fieber · die Apotheke · das Rezept · die Tablette · der Wunsch · der Stress · zufrieden · ehrlich · geduldig</p>
      <p class="small">برای هر واژه یک جمله‌ی خودتان بسازید.</p></div></div>
      <div class="card c-green"><h3>✍️ ترجمه کنید</h3>
      <p>۱) کاش سالم بودم. ۲) از دوشنبه بیمارم. ۳) امروز حالم بهتر از دیروز است. ۴) او بهترین پزشک شهر است.</p></div>"""))
    # 16 quiz
    qs = ""
    for i,(prompt,a,b,c,_) in enumerate(QUESTIONS,1):
        opts=[a,b,c]; r=i%3; opts=opts[r:]+opts[:r]
        qs += f'<div class="q"><span class="no">{i}</span><span class="de">{esc(prompt)}</span><br>' + ''.join(f'<span class="opt">{"abc"[j]}) {esc(o)}</span>' for j,o in enumerate(opts)) + '</div>'
    P.append(page(16,"آزمون · Quiz",'آزمون ۲۰ سؤالی — گزینه‌ی درست را انتخاب کنید 🎯',
      glance('بدون نگاه به پاسخ‌ها حل کنید؛ برای هر سؤال اول قاعده‌اش را در ذهنتان بگویید: آرزو؟ زمان؟ مقایسه؟ پسوند صفت؟')
      + f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 6mm">{qs}</div>'
      + """<div class="card c-amber"><h3>⭐ سؤال امتیازی</h3>
      <p class="de">Schreiben Sie drei Sätze über Ihre Gesundheit: einen mit <b>wäre</b>, einen mit <b>als</b> und einen mit <b>seit</b>.</p></div>"""))
    # 17 answers quiz
    trs = ""
    for i,(prompt,a,b,c,why_) in enumerate(QUESTIONS,1):
        letter="abc"[(3-(i%3))%3]
        trs += f'<tr><td><b>{i}</b></td><td class="de" style="text-align:left"><b>{letter}) {esc(a)}</b></td><td>{esc(why_)}</td></tr>'
    P.append(page(17,"پاسخ‌ها · Lösungen",'پاسخ آزمون با دلیل ✅',
      glance('حرف گزینه مهم نیست؛ دلیل فارسی هر پاسخ قاعده را در ذهنتان تثبیت می‌کند.')
      + f'<table class="ans"><tr><th>شماره</th><th class="de">Antwort</th><th>چرا؟</th></tr>{trs}</table>'
      + """<div class="card c-green"><h3>نمره‌ی شما</h3>
      <p>اگر سؤالی را اشتباه زدید، شماره‌اش را یادداشت کنید و صفحه‌ی گرامر همان قاعده را دوباره بخوانید؛ بعد تمرین صفحه‌ی ۱۵ را تکرار کنید.</p>
      <p>۱۸–۲۰ ⭐⭐⭐ عالی! &nbsp; ۱۴–۱۷ ⭐⭐ خیلی خوب، دام‌ها را مرور کنید. &nbsp; زیر ۱۴ ⭐ صفحه‌های ۲ تا ۷ را دوباره بخوانید و تمرین صفحه‌ی ۱۵ را تکرار کنید.</p></div>"""))
    # 18 exercise key + mistakes
    P.append(page(18,"پاسخ تمرین‌ها · Übungslösungen",'پاسخ ۲۴ تمرین راهنما + اشتباه‌های رایج 🔑',
      glance('پاسخ‌هایتان را یکی‌یکی چک کنید؛ هر اشتباه یعنی همان صفحه‌ی گرامر را یک بار دیگر بخوانید.')
      + """<div class="grid2">
      <div class="card c-violet"><h3>الف) <span class="de">wäre</span></h3><p class="de">1 wäre · 2 wärst · 3 wären · 4 Wäre · 5 wäre, wäre · 6 wäre</p></div>
      <div class="card c-teal"><h3>ب) زمان</h3><p class="de">7 von…bis · 8 seit · 9 bis · 10 Ab · 11 seit · 12 bis</p></div>
      <div class="card c-rose"><h3>ج) مقایسه</h3><p class="de">13 besser · 14 freundlich · 15 gesünder · 16 beste · 17 mehr · 18 liebsten</p></div>
      <div class="card c-blue"><h3>د) پسوند صفت</h3><p class="de">19 freundlicher · 20 geduldige · 21 gutes · 22 guten · 23 neuen · 24 glücklicher</p></div></div>
      <div class="cols"><div class="card c-amber"><h3>گفت‌وگو</h3>
      <p class="de">Was <b>fehlt</b> Ihnen? — Ich habe seit <b>gestern</b> Fieber. — Nehmen Sie die Tabletten <b>bis</b> Freitag. — Gute <b>Genesung</b>!</p></div>
      <div class="card c-green"><h3>ترجمه‌ها</h3>
      <p class="de">1) Ich wäre gern gesund. 2) Ich bin seit Montag krank. 3) Heute geht es mir besser als gestern. 4) Sie ist die beste Ärztin in der Stadt.</p></div></div>
      <div class="card c-rose"><h3>⚠️ شش اشتباه رایج — دیگر تکرار نکنید</h3>
      <table><tr><th class="de">falsch ❌</th><th class="de">richtig ✅</th><th>دلیل کوتاه</th></tr>
      <tr><td class="de">größer wie ich</td><td class="de">größer als ich</td><td>نابرابری = als</td></tr>
      <tr><td class="de">genauso größer wie</td><td class="de">genauso groß wie</td><td>برابری = صفت ساده + wie</td></tr>
      <tr><td class="de">ein gute Arzt</td><td class="de">ein guter Arzt</td><td>مذکر Nominativ: -er</td></tr>
      <tr><td class="de">seit drei Tage</td><td class="de">seit drei Tagen</td><td>seit + Dativ</td></tr>
      <tr><td class="de">Ich wäre gern ein Arzt</td><td class="de">Ich wäre gern Arzt</td><td>شغل بدون حرف تعریف</td></tr>
      <tr><td class="de">Meine Augen tut weh</td><td class="de">Meine Augen tun weh</td><td>جمع: tun</td></tr></table></div>"""))
    # 19 cheat sheet
    P.append(page(19,"برگه‌ی تقلب · Cheat Sheet",'همه‌ی درس ۸ در یک صفحه‌ی پر 🗂️',
      glance('قبل از امتحان فقط همین صفحه: آرزو، زمان، مقایسه، پسوند صفت و جمله‌های پزشک.')
      + """<div class="grid2">
      <div class="card c-violet"><h3>🌟 <span class="de">wäre</span></h3>
      <p class="de">ich wäre · du wärst · er/sie wäre<br>wir wären · ihr wärt · sie/Sie wären</p>
      <p class="de">Ich wäre gern gesund. · Wäre es möglich …?<br>Wenn ich reich wäre, wäre ich glücklich.<br>An deiner Stelle wäre ich ruhig.</p></div>
      <div class="card c-teal"><h3>🕐 زمان</h3>
      <p class="de"><b>bis</b> Freitag / bis 18 Uhr (تا)<br><b>von</b> 8 <b>bis</b> 12 Uhr (از…تا)<br><b>seit</b> gestern / seit drei Tagen (از گذشته تا حالا)<br><b>ab</b> morgen (از آینده)</p></div>
      <div class="card c-rose"><h3>⚖️ مقایسه</h3>
      <p class="de">genauso groß <b>wie</b> … · größer <b>als</b> …<br>gut – <b>besser</b> – am <b>besten</b><br>viel – <b>mehr</b> – am <b>meisten</b><br>gern – <b>lieber</b> – am <b>liebsten</b><br>gesund – gesünder – am gesündesten<br>immer besser · viel gesünder · weniger Stress</p></div>
      <div class="card c-blue"><h3>🧩 صفت بعد از <span class="de">ein/eine</span></h3>
      <p class="de">ein gut<b>er</b> Arzt (der, Nom.)<br>eine gut<b>e</b> Ärztin (die)<br>ein gut<b>es</b> Medikament (das)<br>keine gut<b>en</b> Ärzte (Pl.)<br>einen gut<b>en</b> Arzt (der, Akk. ⭐)</p></div></div>
      <div class="card c-green"><h3>🩺 جمله‌های نجات‌بخش</h3>
      <p class="de">Was fehlt Ihnen? · Ich habe Kopfschmerzen / Fieber / Husten. · Mein Rücken tut weh. · Schmerzen im Hals. · Seit gestern. · Ich brauche ein Rezept / einen Termin. · Wie oft muss ich das nehmen? · Gute Genesung!</p></div>
      <div class="cols"><div class="card c-amber"><h3>✔️ چک‌لیست امتحان</h3>
      <p>☐ صرف <span class="de">wäre</span> &nbsp; ☐ <span class="de">bis/von…bis/seit/ab</span><br>☐ <span class="de">wie</span> در برابر <span class="de">als</span> &nbsp; ☐ بی‌قاعده‌ها: <span class="de">besser/mehr/lieber</span><br>☐ پسوند صفت &nbsp; ☐ بدن و دردها &nbsp; ☐ گفت‌وگو با پزشک و داروخانه</p></div>
      <div class="card c-violet"><h3>➡️ درس بعدی</h3>
      <p><span class="de"><b>Lektion 9 · Freie Zeit</b></span><br>اوقات فراغت، تلویزیون و جشن‌ها — به‌زودی!</p></div></div>
      <div class="grid2"><div class="card c-teal"><h3>واژه‌های کلیدی</h3>
      <p class="de">der Kopf · der Rücken · das Herz · der Schmerz · das Fieber · die Grippe · der Husten · die Apotheke · das Medikament · die Tablette · das Rezept · das Glück · der Wunsch · der Stress</p></div>
      <div class="card c-rose"><h3>گفت‌وگوی ۳۰ ثانیه‌ای</h3>
      <p class="de">— Was fehlt Ihnen? — Ich habe seit gestern Fieber. — Nehmen Sie die Tabletten bis Freitag. — Danke! — Gute Genesung!</p></div></div>
      <p style="text-align:center;font-size:16pt">💜 <span class="de"><b>Bleiben Sie gesund und glücklich!</b></span> 💜 سالم و خوشبخت بمانید!</p>"""))
    return f"""<!DOCTYPE html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<title>Deutsch-A2-L08 · Glück und Gesundheit · نسخه‌ی مفصل</title><style>{font_css}{B.CSS}{CSS2}</style></head>
<body>{''.join(P)}</body></html>"""

def main():
    out_html = HERE / "booklet.html"
    out_pdf = HERE / "Deutsch-A2-L08.pdf"
    out_html.write_text(build_html(), encoding="utf-8")
    try:
        from weasyprint import HTML
        HTML(filename=str(out_html)).write_pdf(str(out_pdf))
    except ImportError:
        subprocess.run([B.CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                        "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}",
                        out_html.as_uri()], check=True, capture_output=True, text=True)
    print(out_pdf, out_pdf.stat().st_size, "vocab", len(ALLVOCAB))

if __name__ == "__main__":
    main()
