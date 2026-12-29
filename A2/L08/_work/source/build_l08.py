#!/usr/bin/env python3
"""Build Starten wir! A2 Lektion 8 review booklet (original content).
Persian-first RTL HTML -> PDF via headless Chromium.
Fonts: B Nazanin (Persian) + Liberation Sans (Latin), embedded as data URIs.
Set FONT_DIR to a folder containing B-Nazanin.ttf and B-Nazanin-Bold.ttf.
"""
import base64, html, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONT_DIR = Path(os.environ.get("FONT_DIR", HERE / "fonts"))
CHROME = os.environ.get("CHROME", "/opt/meta-chromium/chrome")

def data_uri(p):
    return "data:font/ttf;base64," + base64.b64encode(Path(p).read_bytes()).decode()

# ---------------- vocabulary: (article, word, plural, english, persian, example, difficulty, outside) ----------------
VOCAB = [
 # Körper
 ("der","Kopf","Köpfe","head","سر","Mein Kopf tut weh.",1,0),
 ("der","Hals","Hälse","neck / throat","گردن / گلو","Ich habe Schmerzen im Hals.",2,0),
 ("der","Rücken","Rücken","back","پشت، کمر","Mein Rücken tut weh.",2,0),
 ("der","Bauch","Bäuche","belly, stomach","شکم","Ich habe Bauchschmerzen.",2,0),
 ("das","Herz","Herzen","heart","قلب","Das Herz ist wichtig.",2,0),
 ("der","Zahn","Zähne","tooth","دندان","Ein Zahn tut weh.",1,0),
 ("das","Auge","Augen","eye","چشم","Meine Augen sind müde.",1,0),
 ("das","Ohr","Ohren","ear","گوش","Mein Ohr tut weh.",1,0),
 ("die","Nase","Nasen","nose","بینی","Die Nase läuft.",1,0),
 ("der","Mund","Münder","mouth","دهان","Öffnen Sie bitte den Mund.",2,0),
 ("der","Arm","Arme","arm","بازو","Mein Arm ist verletzt.",1,0),
 ("die","Hand","Hände","hand","دست","Wasch dir die Hände!",1,0),
 ("das","Bein","Beine","leg","پا (ساق و ران)","Mein Bein tut weh.",1,0),
 ("der","Fuß","Füße","foot","پا (کف پا)","Ich gehe zu Fuß.",2,0),
 ("die","Schulter","Schultern","shoulder","شانه","Die Schulter schmerzt.",3,0),
 ("der","Magen","Mägen","stomach (organ)","معده","Mein Magen ist leer.",3,0),
 # Arzt / Krankheit
 ("der","Arzt","Ärzte","doctor (m)","پزشک (مرد)","Der Arzt hilft mir.",1,0),
 ("die","Ärztin","Ärztinnen","doctor (f)","پزشک (زن)","Die Ärztin ist freundlich.",2,0),
 ("die","Arztpraxis","Arztpraxen","doctor's practice","مطب پزشک","Die Arztpraxis ist bis 18 Uhr offen.",3,0),
 ("die","Apotheke","Apotheken","pharmacy","داروخانه","Die Apotheke ist in der Nähe.",2,0),
 ("das","Medikament","Medikamente","medicine","دارو","Das Medikament hilft schnell.",2,0),
 ("die","Tablette","Tabletten","tablet, pill","قرص","Nehmen Sie zwei Tabletten.",2,0),
 ("das","Rezept","Rezepte","prescription","نسخه","Ich brauche ein Rezept.",2,0),
 ("der","Schmerz","Schmerzen","pain","درد","Der Schmerz ist stark.",2,0),
 ("","Kopfschmerzen","(Pl.)","headache","سردرد","Ich habe Kopfschmerzen.",2,0),
 ("","Zahnschmerzen","(Pl.)","toothache","دندان‌درد","Sie hat Zahnschmerzen.",2,0),
 ("das","Fieber","–","fever","تب","Das Kind hat Fieber.",2,0),
 ("die","Grippe","Grippen","flu","آنفلوآنزا","Ich habe die Grippe.",2,0),
 ("der","Husten","–","cough","سرفه","Er hat starken Husten.",2,0),
 ("","krank","–","ill, sick","بیمار","Ich bin heute krank.",1,0),
 ("","gesund","–","healthy","سالم","Sport ist gesund.",1,0),
 ("","müde","–","tired","خسته","Ich bin sehr müde.",1,0),
 ("","verletzt","–","injured","زخمی، آسیب‌دیده","Sein Fuß ist verletzt.",3,0),
 ("das","Blut","–","blood","خون","Der Arzt prüft das Blut.",3,0),
 ("der","Unfall","Unfälle","accident","تصادف، حادثه","Nach dem Unfall war er im Krankenhaus.",3,0),
 ("die","Sprechstunde","Sprechstunden","consultation hours","ساعت ویزیت","Die Sprechstunde ist von 8 bis 12 Uhr.",4,0),
 # Glück / Charakter
 ("das","Glück","–","happiness, luck","خوشبختی، شانس","Viel Glück!",1,0),
 ("","glücklich","–","happy","خوشحال، خوشبخت","Ich bin glücklich.",1,0),
 ("","zufrieden","–","satisfied, content","راضی","Sie ist mit dem Leben zufrieden.",3,0),
 ("","optimistisch","–","optimistic","خوش‌بین","Er bleibt optimistisch.",3,0),
 ("","positiv","–","positive","مثبت","Denken Sie positiv!",2,0),
 ("der","Stress","–","stress","استرس","Ich habe viel Stress.",2,0),
 ("","gestresst","–","stressed","پراسترس","Sie ist heute gestresst.",3,0),
 ("der","Wunsch","Wünsche","wish","آرزو، خواسته","Mein Wunsch ist Gesundheit.",2,0),
 ("der","Traum","Träume","dream","رؤیا","Mein Traum ist ein Haus am Meer.",2,0),
 ("","freundlich","–","friendly","مهربان، دوستانه","Der Arzt ist freundlich.",1,0),
 ("","hilfsbereit","–","helpful","کمک‌رسان","Sie ist sehr hilfsbereit.",4,0),
 ("","ehrlich","–","honest","صادق","Sei ehrlich zu mir!",3,0),
 ("","geduldig","–","patient","صبور","Ein guter Arzt ist geduldig.",3,0),
 ("","mutig","–","brave","شجاع","Das Kind ist mutig.",3,0),
 ("","ruhig","–","calm, quiet","آرام","Bleiben Sie ruhig!",2,0),
 ("","nervös","–","nervous","عصبی، مضطرب","Vor dem Arzt bin ich nervös.",3,0),
 ("","fröhlich","–","cheerful","شاد","Sie lacht fröhlich.",3,0),
 # Nationalitäten / Arbeit / mehr
 ("der","Australier","Australier","Australian (m)","استرالیایی (مرد)","Er ist Australier.",3,0),
 ("der","Spanier","Spanier","Spaniard (m)","اسپانیایی (مرد)","Der Spanier wohnt in Berlin.",3,0),
 ("der","Ire","Iren","Irishman","ایرلندی (مرد)","Mein Freund ist Ire.",4,0),
 ("","Dänemark","–","Denmark","دانمارک","Sie kommt aus Dänemark.",3,0),
 ("die","Integration","–","integration","ادغام، یکپارچگی","Integration braucht Zeit.",4,0),
 ("der","Kulturschock","Kulturschocks","culture shock","شوک فرهنگی","Am Anfang hatte er einen Kulturschock.",4,0),
 ("die","Chance","Chancen","chance, opportunity","فرصت، شانس","Das ist eine gute Chance.",2,0),
 ("","übersetzen","–","to translate","ترجمه کردن","Sie übersetzt den Text.",3,0),
 ("die","Buchhändlerin","Buchhändlerinnen","bookseller (f)","کتاب‌فروش (زن)","Die Buchhändlerin empfiehlt ein Buch.",4,0),
 ("der","LKW","LKWs","truck","کامیون","Der LKW ist groß.",3,0),
 ("","aufhören","–","to stop, quit","دست کشیدن، متوقف شدن","Hör bitte auf!",3,0),
 ("","täglich","–","daily","روزانه","Nehmen Sie täglich eine Tablette.",3,0),
 ("","schwer","–","heavy; difficult","سنگین؛ دشوار","Die Tasche ist schwer.",2,0),
 ("","heiß","–","hot","داغ","Der Tee ist heiß.",1,0),
 ("","leicht","–","light; easy","سبک؛ آسان","Die Übung ist leicht.",2,0),
 ("die","Genesung","–","recovery","بهبودی","Gute Genesung!",4,1),
 ("die","Krankschreibung","Krankschreibungen","sick note","گواهی استعلاجی","Ich brauche eine Krankschreibung.",5,1),
 ("die","Notaufnahme","Notaufnahmen","emergency department","اورژانس بیمارستان","Die Notaufnahme ist immer offen.",5,1),
 ("der","Termin","Termine","appointment","قرار، نوبت","Ich habe einen Termin beim Arzt.",2,1),
]

QUESTIONS = [
 ("Ich ___ gern gesund und fit.","wäre","bist","war","Konjunktiv II از sein برای آرزو: ich wäre."),
 ("Du ___ doch ein guter Arzt!","wärst","bist","wäre","برای du شکل درست wärst است."),
 ("___ es möglich, heute einen Termin zu bekommen?","Wäre","Ist","War","درخواست مؤدبانه با Wäre es möglich …؟"),
 ("Die Praxis ist heute ___ 18 Uhr geöffnet.","bis","von","als","نقطه‌ی پایان زمان با bis می‌آید."),
 ("Die Sprechstunde ist ___ 8 ___ 12 Uhr.","von … bis","bis … von","als … wie","بازه‌ی زمانی: von … bis …"),
 ("Nehmen Sie die Tabletten ___ Freitag.","bis","wie","als","«تا جمعه» یعنی bis Freitag."),
 ("Heute geht es mir ___ als gestern.","besser","gut","am besten","بعد از als صفت تفضیلی می‌آید: besser als."),
 ("Er ist genauso groß ___ sein Bruder.","wie","als","bis","با genauso همیشه wie می‌آید، نه als."),
 ("Sie ist die ___ Ärztin in der Stadt.","beste","besser","gut","برترین با am …-sten یا die beste ساخته می‌شود."),
 ("Gesundheit ist ___ als Geld.","wichtiger","wichtig","am wichtigsten","مقایسه‌ی دو چیز: Komparativ + als."),
 ("Das ist ein ___ Arzt.","guter","gute","gutes","مذکر در Nominativ با ein: پسوند -er."),
 ("Das ist eine ___ Ärztin.","gute","guter","gutes","مؤنث در Nominativ: پسوند -e."),
 ("Das ist ein ___ Medikament.","gutes","guter","gute","خنثی در Nominativ با ein: پسوند -es."),
 ("Das sind keine ___ Ärzte.","guten","gute","guter","جمع بعد از keine: پسوند -en."),
 ("Mein Rücken ___ weh.","tut","macht","ist","ترکیب ثابت: wehtun یعنی درد کردن."),
 ("Was ___ dir? – Ich habe Fieber.","fehlt","fehlen","fehlt es","پرسش ثابت نزد پزشک: Was fehlt dir?"),
 ("Ich habe Schmerzen ___ Hals.","im","am","vom","درد در داخل بدن: im Hals، im Bauch."),
 ("Sie nimmt ___ eine Tablette.","täglich","tägliche","Tag","قید زمان täglich یعنی هر روز."),
 ("Wenn ich reich ___, wäre ich glücklich.","wäre","bin","war","جمله‌ی شرطی غیرواقعی هم wäre می‌گیرد."),
 ("Viel Sport macht ___ als viel Stress.","gesünder","gesund","am gesündesten","مقایسه با als: gesünder als."),
]

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'B Nazanin','Liberation Sans','Noto Sans Arabic',sans-serif;color:#241b3a;background:#fff}
.page{width:210mm;height:297mm;padding:13mm 14mm 12mm;position:relative;overflow:hidden;page-break-after:always;background:linear-gradient(180deg,#faf8ff,#fff 30%)}
.page:last-child{page-break-after:auto}
.pn{position:absolute;bottom:7mm;left:14mm;font-size:11pt;color:#8b7fb8}
.foot{position:absolute;bottom:7mm;right:14mm;font-size:11.5pt;color:#8b7fb8}
h1{font-size:34pt;line-height:1.15;color:#4c1d95}
h2{font-size:23pt;color:#4c1d95;margin-bottom:3mm}
h3{font-size:16.5pt;margin-bottom:1.5mm}
p,li{font-size:14.5pt;line-height:1.55}
.de{direction:ltr;unicode-bidi:isolate;font-family:'Liberation Sans','B Nazanin',sans-serif}
.tag{display:inline-block;background:#6d28d9;color:#fff;border-radius:99px;padding:1mm 4mm;font-size:12.5pt;font-weight:700}
.glance{background:#ede9fe;border:2px dashed #6d28d9;border-radius:4mm;padding:3.5mm 4.5mm;margin:3.5mm 0}
.glance b{color:#4c1d95}
.why{background:#fff7ed;border-right:5px solid #f59e0b;border-radius:3mm;padding:3mm 4mm;margin:3mm 0}
.card{border-radius:4mm;padding:4mm;margin:3mm 0;border:1.5px solid #e5e0f5;background:#fff}
.c-violet{background:#f3efff}.c-teal{background:#e6f7f5}.c-rose{background:#fdeef4}.c-amber{background:#fff6e0}.c-green{background:#e9f9ee}.c-blue{background:#eaf1fe}
table{width:100%;border-collapse:collapse;margin:2.5mm 0}
th,td{padding:1.8mm 2.5mm;font-size:14pt;text-align:right;border-bottom:1px solid #e7e2f7}
th{background:#6d28d9;color:#fff}
td.de,th.de{text-align:left}
.ex{background:#fff;border:1.5px solid #d9d0f7;border-radius:3mm;padding:2.5mm 4mm;margin:2mm 0;font-size:15pt}
.ex .de{font-weight:700;color:#4c1d95}
.cols{display:flex;gap:4mm}.cols>*{flex:1}
.pill{display:inline-block;border-radius:99px;padding:1mm 3.5mm;margin:.7mm;font-size:13.5pt;font-weight:700}
.scale{display:flex;align-items:flex-end;gap:3mm;direction:ltr;margin:3mm 0}
.bar{flex:1;border-radius:3mm 3mm 0 0;color:#fff;text-align:center;padding:2mm 1mm;font-family:'Liberation Sans',sans-serif;font-weight:700}
.timeline{direction:ltr;display:flex;align-items:center;margin:5mm 0}
.tl-dot{width:11mm;height:11mm;border-radius:50%;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-family:'Liberation Sans',sans-serif;flex:none}
.tl-line{flex:1;height:3.5mm;background:linear-gradient(90deg,#14b8a6,#6d28d9,#f43f5e);border-radius:99px}
.vocab td{font-size:12.5pt;padding:1.05mm 2mm;line-height:1.3}
.vocab .w{font-family:'Liberation Sans',sans-serif;font-weight:700;direction:ltr;text-align:left;}
.vocab{table-layout:fixed}.vocab .ex2{font-family:'Liberation Sans',sans-serif;direction:ltr;text-align:left;font-size:11.2pt;color:#444}
.der{color:#1d4ed8}.die{color:#be185d}.das{color:#15803d}.other{color:#b45309}
.dots{color:#f59e0b;letter-spacing:1px;}
.out{background:#fef3c7;color:#92400e;border-radius:99px;padding:0 2mm;font-size:11pt;font-weight:700}
.q{margin:2.2mm 0;font-size:13.5pt}
.q .no{display:inline-block;background:#6d28d9;color:#fff;border-radius:50%;width:7mm;height:7mm;text-align:center;line-height:7mm;font-weight:700;margin-left:2mm}
.opt{font-family:'Liberation Sans',sans-serif;direction:ltr;display:inline-block;background:#f3efff;border-radius:2mm;padding:.5mm 3mm;margin:.5mm}
.ans td{font-size:13pt;padding:1.4mm 2mm}
.cover{background:linear-gradient(150deg,#4c1d95,#6d28d9 45%,#db2777);color:#fff}
.cover h1{color:#fff}.cover p{color:#ede9fe}
.map{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm;margin-top:5mm}
.map div{background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.35);border-radius:4mm;padding:4mm}
.map b{font-size:16pt}
.heart{font-size:64pt;line-height:1}
"""

def esc(s): return html.escape(s)
def dots(n): return "●"*n + "○"*(5-n)

def vocab_page(title_fa, title_de, rows, page_no, note):
    trs = ""
    for art, w, pl, en, fa, ex, diff, out in rows:
        cls = art if art in ("der","die","das") else "other"
        word = f"{art} {w}" if art else w
        trs += (f'<tr><td class="w {cls}">{esc(word)} <small style="color:#888;font-weight:400">({esc(pl)})</small></td>'
                f'<td>{esc(fa)}' + (' <span class="out">خارج از درس</span>' if out else '') +
                f' <small class="de" style="color:#666">{esc(en)}</small></td>'
                f'<td class="ex2">{esc(ex)}</td><td class="dots">{dots(diff)}</td></tr>')
    return f"""<section class="page" dir="rtl">
    <span class="tag">واژگان · Wortschatz</span>
    <h2>{title_fa} <span class="de" style="font-size:16pt;color:#db2777">{title_de}</span></h2>
    <div class="glance"><b>در یک نگاه:</b> {note} رنگ‌ها: <span class="der"><b>der</b></span> آبی، <span class="die"><b>die</b></span> صورتی، <span class="das"><b>das</b></span> سبز. نقطه‌ها = سختی واژه از ۱ تا ۵.</div>
    <table class="vocab"><colgroup><col style="width:30%"><col style="width:27%"><col style="width:33%"><col style="width:10%"></colgroup><tr><th class="de">Wort (Plural)</th><th>معنی فارسی / English</th><th class="de">Beispiel</th><th>سختی</th></tr>{trs}</table>
    <div class="pn">{page_no}</div><div class="foot">Starten wir! A2 · Lektion 8 · Glück und Gesundheit</div></section>"""

def build_html():
    font_css = f"""
@font-face{{font-family:'B Nazanin';src:url({data_uri(FONT_DIR/'B-Nazanin.ttf')}) format('truetype');font-weight:400}}
@font-face{{font-family:'B Nazanin';src:url({data_uri(FONT_DIR/'B-Nazanin-Bold.ttf')}) format('truetype');font-weight:700}}
"""
    pages = []
    # 1 cover
    pages.append(f"""<section class="page cover" dir="rtl">
      <span class="tag" style="background:#f59e0b;color:#4c1d95">Starten wir! A2 · Lektion 8</span>
      <div class="heart">💜🩺🌿</div>
      <h1>Glück und Gesundheit</h1>
      <p style="font-size:19pt">خوشبختی و سلامتی — جزوه‌ی مروری درس ۸</p>
      <p>گرامر تصویری با نمودار و شکل، توضیح ساده‌ی فارسی، {len(VOCAB)} واژه‌ی سه‌زبانه و ۲۰ تمرین با پاسخ تشریحی.</p>
      <div class="map">
        <div><b>الف) نزد پزشک</b><br><span class="de">Fragen Sie Ihren Arzt …</span><br>بدن، درد، داروخانه و نسخه</div>
        <div><b>ب) خوشحال و راضی</b><br><span class="de">Glücklich und zufrieden</span><br>آرزوها با <span class="de">wäre</span> و مقایسه</div>
        <div><b>ج) آدم خوشبخت</b><br><span class="de">Ein glücklicher Mensch</span><br>ویژگی‌های اخلاقی و استرس</div>
        <div><b>ابزارهای گرامری</b><br><span class="de">wäre · bis · von … bis</span><br><span class="de">genauso … wie / als · ein guter Arzt</span></div>
      </div>
      <div class="glance" style="background:rgba(255,255,255,.15);border-color:#fbbf24;color:#fff"><b style="color:#fde68a">در یک نگاه:</b> در این درس یاد می‌گیرید دردتان را بگویید، ساعت ویزیت را بفهمید، آرزو کنید و آدم‌ها و چیزها را با هم مقایسه کنید.</div>
      <div class="pn" style="color:#ddd6fe">1</div><div class="foot" style="color:#ddd6fe">Deutsch-A2-L08 · جزوه‌ی مروری</div></section>""")
    # 2 wäre
    pages.append("""<section class="page" dir="rtl">
      <span class="tag">گرامر ۱ · Konjunktiv II: sein</span>
      <h2>آرزو با <span class="de">wäre</span> 🌟</h2>
      <div class="glance"><b>در یک نگاه:</b> <span class="de"><b>wäre</b></span> یعنی «کاش بودم / ای کاش … بود». برای آرزو، خیال و درخواست خیلی مؤدبانه به کار می‌رود.</div>
      <div class="cols">
        <div class="card c-violet"><h3>صرف <span class="de">wäre</span></h3>
        <table><tr><td class="de">ich wäre</td><td>کاش بودم</td></tr><tr><td class="de">du wärst</td><td>کاش بودی</td></tr>
        <tr><td class="de">er/sie/es wäre</td><td>کاش بود</td></tr><tr><td class="de">wir wären</td><td>کاش بودیم</td></tr>
        <tr><td class="de">ihr wärt</td><td>کاش بودید</td></tr><tr><td class="de">sie/Sie wären</td><td>کاش بودند / باشید</td></tr></table></div>
        <div class="card c-rose"><h3>سه کاربرد مهم</h3>
        <p>🎈 <b>آرزو:</b> <span class="de">Ich wäre gern gesund.</span></p>
        <p>💭 <b>خیال:</b> <span class="de">Wenn ich reich wäre, wäre ich glücklich.</span></p>
        <p>🙏 <b>مؤدبانه:</b> <span class="de">Wäre es möglich, heute zu kommen?</span></p>
        <p>💡 <b>پیشنهاد:</b> <span class="de">An deiner Stelle wäre ich ruhig.</span> = اگر جای تو بودم، آرام می‌ماندم.</p></div>
      </div>
      <div class="ex">✏️ <span class="de">Ich wäre gern Arzt.</span> — کاش پزشک بودم. <small>(شغل بدون حرف تعریف!)</small></div>
      <div class="ex">✏️ <span class="de">Das wäre schön!</span> — چه خوب می‌شد!</div>
      <div class="why"><b>چرا؟</b> چون واقعیت نیست و فقط آرزوست، <span class="de">bin/ist</span> نمی‌گوییم؛ شکل خیالی فعل یعنی <span class="de">wäre</span> می‌آید. مقایسه کنید: <span class="de">Ich <b>bin</b> müde.</span> (واقعیت) ← <span class="de">Ich <b>wäre</b> gern fit.</span> (آرزو)</div>
      <div class="card c-amber"><h3>🎯 تمرین سریع</h3><p>کامل کنید: <span class="de">Du ___ ein guter Arzt. · Wir ___ gern in Dänemark. · ___ das möglich?</span></p>
      <p><small>پاسخ: <span class="de">wärst · wären · Wäre</span></small></p></div>
      <div class="pn">2</div><div class="foot">Starten wir! A2 · Lektion 8</div></section>""")
    # 3 bis
    pages.append("""<section class="page" dir="rtl">
      <span class="tag">گرامر ۲ · Temporale Präpositionen</span>
      <h2>تا کِی؟ <span class="de">bis</span> و <span class="de">von … bis</span> 🕐</h2>
      <div class="glance"><b>در یک نگاه:</b> <span class="de"><b>bis</b></span> = تا (نقطه‌ی پایان)؛ <span class="de"><b>von … bis …</b></span> = از … تا … (بازه‌ی زمانی).</div>
      <div class="timeline"><div class="tl-dot" style="background:#14b8a6">8</div><div class="tl-line"></div><div class="tl-dot" style="background:#6d28d9">12</div><div class="tl-line"></div><div class="tl-dot" style="background:#f43f5e">18</div></div>
      <p style="text-align:center" class="de"><b>von 8 bis 12 Uhr</b> Sprechstunde · <b>bis 18 Uhr</b> geöffnet</p>
      <div class="cols">
        <div class="card c-teal"><h3><span class="de">bis</span> + زمان</h3>
        <p class="de">bis morgen · bis Freitag · bis 18 Uhr</p>
        <div class="ex"><span class="de">Die Apotheke ist bis 20 Uhr offen.</span><br>داروخانه تا ساعت ۸ شب باز است.</div>
        <div class="ex"><span class="de">Nehmen Sie die Tabletten bis Sonntag.</span><br>قرص‌ها را تا یکشنبه بخورید.</div></div>
        <div class="card c-violet"><h3><span class="de">von … bis …</span></h3>
        <p class="de">von Montag bis Freitag</p>
        <div class="ex"><span class="de">Die Praxis ist von Montag bis Freitag geöffnet.</span><br>مطب از دوشنبه تا جمعه باز است.</div>
        <div class="ex"><span class="de">Ich arbeite von 9 bis 17 Uhr.</span><br>از ساعت ۹ تا ۵ کار می‌کنم.</div></div>
      </div>
      <div class="why"><b>چرا؟</b> در ساعت و روز معمولاً حرف تعریف نمی‌آید: <span class="de">bis Freitag</span> درست است، نه <span class="de">bis den Freitag</span>. اما با اسم‌های دیگر <span class="de">bis</span> مفعولی (Akkusativ) می‌خواهد: <span class="de">bis nächsten Montag</span>.</div>
      <div class="card c-green"><h3>💊 برنامه‌ی دارو</h3>
      <table><tr><th class="de">Wann?</th><th class="de">Medikament</th><th>توضیح</th></tr>
      <tr><td class="de">morgens</td><td class="de">1 Tablette</td><td>صبح‌ها یک قرص</td></tr>
      <tr><td class="de">abends</td><td class="de">1 Tablette</td><td>عصرها یک قرص</td></tr>
      <tr><td class="de">bis Freitag</td><td class="de">täglich</td><td>هر روز تا جمعه</td></tr></table></div>
      <div class="pn">3</div><div class="foot">Starten wir! A2 · Lektion 8</div></section>""")
    # 4 comparison
    pages.append("""<section class="page" dir="rtl">
      <span class="tag">گرامر ۳ · Komparativ &amp; Superlativ</span>
      <h2>مقایسه: <span class="de">genauso … wie</span> یا <span class="de">als</span>؟ ⚖️</h2>
      <div class="glance"><b>در یک نگاه:</b> برابرند؟ <span class="de"><b>genauso + صفت ساده + wie</b></span> — یکی بهتر/بیشتر است؟ <span class="de"><b>صفت تفضیلی + als</b></span>.</div>
      <div class="scale">
        <div class="bar" style="height:16mm;background:#14b8a6">gesund<br><small>سالم</small></div>
        <div class="bar" style="height:24mm;background:#6d28d9">gesünder<br><small>سالم‌تر</small></div>
        <div class="bar" style="height:32mm;background:#db2777">am gesündesten<br><small>سالم‌ترین</small></div>
      </div>
      <table><tr><th class="de">Positiv</th><th class="de">Komparativ</th><th class="de">Superlativ</th><th>معنی</th></tr>
      <tr><td class="de">glücklich</td><td class="de">glücklicher</td><td class="de">am glücklichsten</td><td>خوشحال</td></tr>
      <tr><td class="de">gut</td><td class="de">besser</td><td class="de">am besten</td><td>خوب ⚠️ بی‌قاعده</td></tr>
      <tr><td class="de">viel</td><td class="de">mehr</td><td class="de">am meisten</td><td>زیاد ⚠️ بی‌قاعده</td></tr>
      <tr><td class="de">gern</td><td class="de">lieber</td><td class="de">am liebsten</td><td>با میل ⚠️ بی‌قاعده</td></tr>
      <tr><td class="de">groß</td><td class="de">größer</td><td class="de">am größten</td><td>بزرگ (اوملاوت!)</td></tr></table>
      <div class="cols">
        <div class="card c-teal"><h3>🟰 برابر: <span class="de">genauso … wie</span></h3>
        <div class="ex"><span class="de">Er ist genauso groß wie sein Bruder.</span><br>او دقیقاً هم‌قد برادرش است.</div></div>
        <div class="card c-rose"><h3>📈 نابرابر: <span class="de">…er als</span></h3>
        <div class="ex"><span class="de">Heute geht es mir besser als gestern.</span><br>امروز حالم از دیروز بهتر است.</div></div>
      </div>
      <div class="why"><b>چرا؟</b> <span class="de">wie</span> برای برابری و <span class="de">als</span> برای تفاوت است؛ این دو را جابه‌جا نکنید. برای تأکید: <span class="de"><b>viel</b> gesünder</span> = خیلی سالم‌تر.</div>
      <div class="pn">4</div><div class="foot">Starten wir! A2 · Lektion 8</div></section>""")
    # 5 adjective declension
    pages.append("""<section class="page" dir="rtl">
      <span class="tag">گرامر ۴ · Adjektivdeklination</span>
      <h2>صفت بعد از <span class="de">ein / eine</span> در Nominativ 🧩</h2>
      <div class="glance"><b>در یک نگاه:</b> وقتی <span class="de">ein</span> پسوند ندارد (مذکر و خنثی)، صفت باید پسوند را نشان بدهد: <span class="de"><b>ein gut<u>er</u> Arzt · ein gut<u>es</u> Medikament</b></span>.</div>
      <table><tr><th>جنس</th><th class="de">Artikel + Adjektiv + Nomen</th><th>پسوند صفت</th><th>مثال دیگر</th></tr>
      <tr><td><span class="der"><b>der</b></span> مذکر</td><td class="de">ein gut<b>er</b> Arzt</td><td><b>-er</b></td><td class="de">kein guter Plan</td></tr>
      <tr><td><span class="die"><b>die</b></span> مؤنث</td><td class="de">eine gut<b>e</b> Ärztin</td><td><b>-e</b></td><td class="de">meine neue Chance</td></tr>
      <tr><td><span class="das"><b>das</b></span> خنثی</td><td class="de">ein gut<b>es</b> Medikament</td><td><b>-es</b></td><td class="de">ein glückliches Kind</td></tr>
      <tr><td>جمع</td><td class="de">keine gut<b>en</b> Ärzte</td><td><b>-en</b></td><td class="de">meine neuen Freunde</td></tr></table>
      <div class="cols">
        <div class="card c-blue"><h3>🔵 مذکر و خنثی: صفت «قوی»</h3><p>چون <span class="de">ein</span> هیچ نشانه‌ای ندارد، صفت نشانه‌ی جنس را می‌گیرد: <span class="de">-er</span> برای مذکر و <span class="de">-es</span> برای خنثی.</p></div>
        <div class="card c-rose"><h3>🌸 مؤنث و جمع: صفت «آرام»</h3><p>در مؤنث <span class="de">eine</span> خودش نشانه دارد، پس صفت فقط <span class="de">-e</span> می‌گیرد؛ در جمع همیشه <span class="de">-en</span>.</p></div>
      </div>
      <div class="ex">✏️ <span class="de">Das ist ein <b>freundlicher</b> Arzt und eine <b>geduldige</b> Ärztin.</span></div>
      <div class="ex">✏️ <span class="de">Ein <b>glücklicher</b> Mensch hat oft ein <b>ruhiges</b> Leben.</span></div>
      <div class="why"><b>چرا؟</b> همین قاعده برای <span class="de">kein-, mein-, dein-</span> هم هست: <span class="de">mein guter Freund, meine gute Freundin, mein gutes Buch</span>.</div>
      <div class="card c-amber"><h3>🎯 تمرین سریع</h3><p><span class="de">ein ___ Tag (schön) · eine ___ Frau (mutig) · ein ___ Kind (fröhlich) · keine ___ Tabletten (stark)</span></p>
      <p><small>پاسخ: <span class="de">schöner · mutige · fröhliches · starken</span></small></p></div>
      <div class="pn">5</div><div class="foot">Starten wir! A2 · Lektion 8</div></section>""")
    # 6 body + doctor phrases
    body_labels = [("der Kopf","سر"),("das Auge","چشم"),("die Nase","بینی"),("der Mund","دهان"),("der Hals","گلو"),("die Schulter","شانه"),("der Arm","بازو"),("die Hand","دست"),("das Herz","قلب"),("der Bauch","شکم"),("der Rücken","کمر"),("das Bein","پا"),("der Fuß","کف پا")]
    pills = "".join(f'<span class="pill" style="background:#ede9fe;color:#4c1d95"><span class="de">{d}</span> · {f}</span>' for d,f in body_labels)
    pages.append(f"""<section class="page" dir="rtl">
      <span class="tag">صحبت کردن · Beim Arzt</span>
      <h2>بدن من و جمله‌های نزد پزشک 🩺</h2>
      <div class="glance"><b>در یک نگاه:</b> درد را این‌طور بگویید: <span class="de"><b>Mein Rücken tut weh.</b></span> یا <span class="de"><b>Ich habe Kopfschmerzen.</b></span></div>
      <div class="cols">
        <div class="card c-violet" style="text-align:center">
          <svg width="150" height="300" viewBox="0 0 150 300">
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
          </svg>
          <p><b>قلب</b> <span class="de">das Herz</span> ❤️</p>
        </div>
        <div>
          <div class="card c-teal"><h3>اعضای بدن</h3><p>{pills}</p></div>
          <div class="card c-rose"><h3>💬 گفت‌وگو با پزشک</h3>
          <p class="de">— Was fehlt Ihnen?<br>— Ich habe Fieber und Husten.<br>— Seit wann?<br>— Seit gestern. Mein Hals tut auch weh.<br>— Nehmen Sie diese Tabletten bis Freitag.<br>— Vielen Dank, Frau Doktor!</p></div>
        </div>
      </div>
      <div class="cols">
        <div class="card c-amber"><h3>🌡️ دماسنج</h3><p class="de">37° normal · 38° Fieber · 39° hohes Fieber</p>
        <div class="scale"><div class="bar" style="height:10mm;background:#22c55e">37°</div><div class="bar" style="height:15mm;background:#f59e0b">38°</div><div class="bar" style="height:20mm;background:#ef4444">39°</div></div></div>
        <div class="card c-green"><h3>😊 سنجش خوشبختی</h3><p>خواب خوب + حرکت + دوستان خوب = استرس کمتر</p>
        <p style="font-size:20pt">😖 ← 😐 ← 🙂 ← 😄</p><p class="de">gestresst · müde · zufrieden · glücklich</p></div>
      </div>
      <div class="pn">6</div><div class="foot">Starten wir! A2 · Lektion 8</div></section>""")
    # 7-9 vocab (24 each = 72)
    pages.append(vocab_page("واژگان ۱: بدن","Körper",VOCAB[0:18],7,"اعضای بدن؛ هر واژه را با مثالش یاد بگیرید."))
    pages.append(vocab_page("واژگان ۲: پزشک و بیماری","Arzt & Krankheit",VOCAB[18:36],8,"از مطب و داروخانه تا درد و تب."))
    pages.append(vocab_page("واژگان ۳: خوشبختی و شخصیت","Glück & Charakter",VOCAB[36:54],9,"از آرزو و رؤیا تا ویژگی‌های اخلاقی."))
    pages.append(vocab_page("واژگان ۴: زندگی و کار","Leben & Arbeit",VOCAB[54:72],10,"ملیت‌ها و چند واژه‌ی کاربردی اضافه."))
    # 10 quiz
    qs = ""
    for i,(prompt,a,b,c,_) in enumerate(QUESTIONS,1):
        opts=[a,b,c]; r=i%3; opts=opts[r:]+opts[:r]
        qs += f'<div class="q"><span class="no">{i}</span><span class="de">{esc(prompt)}</span><br>' + ''.join(f'<span class="opt">{"abc"[j]}) {esc(o)}</span>' for j,o in enumerate(opts)) + '</div>'
    pages.append(f"""<section class="page" dir="rtl">
      <span class="tag">آزمون کوتاه · Quiz</span>
      <h2>۲۰ سؤال — گزینه‌ی درست را انتخاب کنید ✍️</h2>
      <div class="glance"><b>در یک نگاه:</b> اول بدون نگاه کردن به پاسخ‌ها حل کنید؛ بعد در صفحه‌ی بعد دلیل هر پاسخ را بخوانید.</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:0 6mm">{qs}</div>
      <div class="pn">11</div><div class="foot">Starten wir! A2 · Lektion 8</div></section>""")
    # 11 answers
    trs = ""
    for i,(prompt,a,b,c,why) in enumerate(QUESTIONS,1):
        letter="abc"[(3-(i%3))%3]
        trs += f'<tr><td><b>{i}</b></td><td class="de" style="text-align:left"><b>{letter}) {esc(a)}</b></td><td>{esc(why)}</td></tr>'
    pages.append(f"""<section class="page" dir="rtl">
      <span class="tag">پاسخ‌ها · Lösungen</span>
      <h2>پاسخ‌ها با دلیل کوتاه ✅</h2>
      <div class="glance"><b>در یک نگاه:</b> مهم‌تر از حرف گزینه، دلیل فارسی هر پاسخ است؛ آن را بخوانید تا قاعده در ذهنتان بماند.</div>
      <table class="ans"><tr><th>شماره</th><th class="de">Antwort</th><th>چرا؟</th></tr>{trs}</table>
      <div class="pn">12</div><div class="foot">Starten wir! A2 · Lektion 8</div></section>""")
    # 12 cheat sheet
    pages.append("""<section class="page" dir="rtl">
      <span class="tag">برگه‌ی تقلب · Cheat Sheet</span>
      <h2>همه‌ی درس ۸ در یک صفحه 🗂️</h2>
      <div class="glance"><b>در یک نگاه:</b> این صفحه را قبل از امتحان مرور کنید: آرزو، زمان، مقایسه و پسوند صفت.</div>
      <div class="cols">
        <div class="card c-violet"><h3>🌟 <span class="de">wäre</span></h3>
        <p class="de">ich wäre · du wärst · er wäre<br>wir wären · ihr wärt · sie wären</p>
        <p class="de">Ich wäre gern gesund.<br>Wäre es möglich …?</p></div>
        <div class="card c-teal"><h3>🕐 زمان</h3>
        <p class="de"><b>bis</b> Freitag / bis 18 Uhr<br><b>von</b> 8 <b>bis</b> 12 Uhr<br>von Montag bis Freitag</p></div>
      </div>
      <div class="cols">
        <div class="card c-rose"><h3>⚖️ مقایسه</h3>
        <p class="de">genauso groß <b>wie</b> …<br>größer <b>als</b> …<br>gut – besser – am besten</p></div>
        <div class="card c-blue"><h3>🧩 صفت در Nominativ</h3>
        <p class="de">ein gut<b>er</b> Arzt (der)<br>eine gut<b>e</b> Ärztin (die)<br>ein gut<b>es</b> Medikament (das)<br>keine gut<b>en</b> Ärzte (Pl.)</p></div>
      </div>
      <div class="card c-green"><h3>🩺 جمله‌های نجات‌بخش نزد پزشک</h3>
      <p class="de">Was fehlt Ihnen? · Ich habe Kopfschmerzen. · Mein Rücken tut weh. · Seit gestern. · Ich brauche ein Rezept. · Gute Genesung!</p></div>
      <div class="card c-amber"><h3>✔️ چک‌لیست امتحان</h3>
      <p>☐ صرف <span class="de">wäre</span> را بلدم &nbsp; ☐ <span class="de">bis / von … bis</span> را درست به کار می‌برم<br>
      ☐ <span class="de">wie</span> و <span class="de">als</span> را قاطی نمی‌کنم &nbsp; ☐ پسوند صفت بعد از <span class="de">ein/eine</span> را می‌دانم<br>
      ☐ اعضای بدن و دردها را می‌شناسم &nbsp; ☐ می‌توانم نزد پزشک حرف بزنم</p></div>
      <p style="text-align:center;font-size:17pt">💜 <span class="de"><b>Bleiben Sie gesund und glücklich!</b></span> 💜<br>سالم و خوشبخت بمانید!</p>
      <div class="pn">13</div><div class="foot">Starten wir! A2 · Lektion 8 · Glück und Gesundheit</div></section>""")
    return f"""<!DOCTYPE html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<title>Deutsch-A2-L08 · Glück und Gesundheit</title><style>{font_css}{CSS}</style></head>
<body>{''.join(pages)}</body></html>"""

def main():
    out_dir = Path(os.environ.get("OUT_DIR", HERE)); out_dir.mkdir(parents=True, exist_ok=True)
    out_html = out_dir / "booklet.html"
    out_pdf = out_dir / "Deutsch-A2-L08.pdf"
    out_html.write_text(build_html(), encoding="utf-8")
    try:
        from weasyprint import HTML
        HTML(filename=str(out_html)).write_pdf(str(out_pdf))
    except ImportError:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                        "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}",
                        out_html.as_uri()], check=True, capture_output=True, text=True)
    print(out_pdf, out_pdf.stat().st_size)

if __name__ == "__main__":
    main()
