import sys, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
W=Path("/home/claude/starten_wir/A2/L06/_work")
out=W/"outputs/T2"; (out/"preview").mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(); pg.goto((W/"source/booklet/booklet.html").as_uri()); pg.emulate_media(media="print")
    pg.wait_for_timeout(500)
    info=pg.evaluate("""()=>[...document.querySelectorAll('.sheet')].map((s,i)=>({i:i+1,sh:s.scrollHeight,ch:s.clientHeight,sw:s.scrollWidth,cw:s.clientWidth}))""")
    for x in info:
        if x['sh']>x['ch']+2 or x['sw']>x['cw']+2: print("OVERFLOW",x)
    # free space measure
    free=pg.evaluate("""()=>[...document.querySelectorAll('.sheet')].map(s=>{const f=s.querySelector('.foot').getBoundingClientRect();const kids=[...s.children].filter(k=>!k.classList.contains('foot'));const last=kids[kids.length-1].getBoundingClientRect();return Math.round((f.top-last.bottom)/3.78*10)/10})""")
    print("gap before footer (mm):",free)
    pg.pdf(path=str(out/"Deutsch-A2-L06.pdf"),format="A4",print_background=True,prefer_css_page_size=True,display_header_footer=False)
    b.close()
import pypdfium2 as pdfium
pdf=pdfium.PdfDocument(str(out/"Deutsch-A2-L06.pdf"))
print("pages",len(pdf))
for i in range(len(pdf)):
    pdf[i].render(scale=1.3).to_pil().save(out/"preview"/f"p{i+1:02d}.png")
