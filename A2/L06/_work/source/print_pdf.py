"""Print the Lesson 6 booklet. Run build_l06.py first."""

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

SOURCE = Path(__file__).resolve().parent
BOOKLET = SOURCE / "booklet" / "booklet.html"
DEFAULT_OUTPUT = SOURCE.parent / "outputs" / "T2" / "Deutsch-A2-L06.pdf"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium", help="Use an installed Chromium executable")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.chromium)
        page = browser.new_page()
        page.goto(BOOKLET.as_uri())
        page.emulate_media(media="print")
        page.evaluate("document.fonts.ready")
        overflow = page.evaluate("""() => [...document.querySelectorAll('.sheet')]
            .filter(sheet => sheet.scrollHeight > sheet.clientHeight + 2 ||
                             sheet.scrollWidth > sheet.clientWidth + 2)
            .map(sheet => sheet.id)""")
        if overflow:
            raise SystemExit(f"Page overflow: {', '.join(overflow)}")
        page.pdf(path=str(args.output), print_background=True, prefer_css_page_size=True)
        browser.close()


if __name__ == "__main__":
    main()
