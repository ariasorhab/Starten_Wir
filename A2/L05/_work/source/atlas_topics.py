"""Short illustrated drills for shopping, restaurant visits, and recipes."""


def topic(title, german, first, second, third):
    shapes = []
    for kind, label, nodes, caption in (first, second, third):
        shapes.append({"kind": kind, "title": label, "nodes": nodes, "caption": caption})
    return {"title": title, "de": german, "visuals": shapes}


SHOPPING_TOPICS = [
    topic(
        "تاریخ جشن", "Geburtstag und Datum",
        ("chain", "از عدد تا تاریخ", ["8. Mai", "am achten Mai"], "بعد از am در این مثال achten می‌آید."),
        ("matrix", "دو عدد ترتیبی", ["1. Juni", "am ersten Juni", "3. Juli", "am dritten Juli"], "نقطهٔ بعد از عدد در نوشتار یعنی عدد ترتیبی."),
        ("fork", "روز یا ساعت؟", ["Wann ist die Feier?", "am Samstag", "um 15 Uhr"], "روز با am و ساعت با um می‌آید."),
    ),
    topic(
        "جشن تولد در گذشته", "Früher feiern",
        ("chain", "از زمان تا کار", ["früher", "habe ich", "gefeiert"], "gefeiert در پایان جمله می‌نشیند."),
        ("matrix", "دو کارِ انجام‌شده", ["einen Kuchen backen", "einen Kuchen gebacken", "in den Garten gehen", "in den Garten gegangen"], "در جمله، habe و bin را با توجه به فعل انتخاب کنید."),
        ("tiles", "ساخت دو جمله", ["Ich habe gespielt.", "Wir sind nach Hause gegangen."], "با spielen از haben و با gehen از sein استفاده می‌کنیم."),
    ),
    topic(
        "فهرست خرید و تقسیم کار", "Einkaufsliste und Aufgaben",
        ("chain", "برنامهٔ خرید", ["Was fehlt?", "Was kaufen wir?", "Wer kauft es?"], "اول کمبود را مشخص کنید، بعد مسئول خرید را."),
        ("matrix", "هر نفر یک کار", ["Lea", "zwei Flaschen Saft", "Omid", "eine Tüte Nudeln"], "می‌توانید بگویید Lea kauft zwei Flaschen Saft."),
        ("fork", "از خرید تا مهمانی", ["Wer bringt was?", "Ich bringe Brot mit.", "Du bringst Saft mit."], "در جملهٔ ساده، پیشوند mit آخر می‌آید."),
    ),
    topic(
        "موجودی یخچال", "Was ist noch da?",
        ("fork", "داریم یا لازم داریم؟", ["Sind noch Eier da?", "Ja, wir haben vier.", "Nein, wir brauchen welche."], "اگر اسم از سؤال روشن است، می‌توان از عدد یا ضمیر استفاده کرد."),
        ("matrix", "مفرد و جمع", ["die Milch", "Ist noch Milch da?", "die Birnen", "Sind noch Birnen da?"], "با شیر ist و با گلابی‌های جمع sind می‌آید."),
        ("chain", "از تصویر تا خرید", ["4 Eier da", "6 Eier nötig", "2 Eier kaufen"], "اختلافِ نیاز و موجودی، مقدار خرید است."),
    ),
    topic(
        "کم، کافی یا زیاد", "Zu wenig, genug, zu viel",
        ("scale", "مقدار لازم دو بطری است", ["1 · zu wenig", "2 · genug", "3 · zu viel"], "عددِ لازم مبناست. کمتر از دو کافی نیست."),
        ("matrix", "کمبود یا اضافه", ["1 Flasche da", "1 fehlt.", "3 Flaschen da", "1 ist übrig."], "fehlt یعنی کم است. übrig یعنی اضافه مانده."),
        ("fork", "چیزی بخریم؟", ["Wir brauchen 2 Flaschen.", "1 da → eine kaufen", "2 da → genug"], "اگر فهرست کامل است، دوباره خرید نمی‌کنیم."),
    ),
    topic(
        "قیدهای تکرار", "Nie, manchmal, oft, immer",
        ("scale", "از کمترین تا بیشترین", ["nie", "manchmal", "oft", "immer"], "هرگز، گاهی، اغلب، همیشه."),
        ("chain", "جای قید در یک مثال", ["Ich habe", "oft", "Käse im Kühlschrank."], "oft اینجا بعد از فعل صرف‌شده آمده است."),
        ("matrix", "دو عادت متفاوت", ["Ich habe nie …", "Cola.", "Ich habe immer …", "Wasser."], "بقیهٔ جمله می‌تواند همان الگو را داشته باشد."),
    ),
]


RESTAURANT_TOPICS = [
    topic(
        "دعوت، زمان و مکان", "Zum Essen einladen",
        ("chain", "سه جزء دعوت", ["mit mir essen?", "am Freitag", "im Café"], "دعوت را با روز و مکان روشن‌تر کنید."),
        ("fork", "دو واکنش به دعوت", ["Möchtest du mitkommen?", "Ja, gern!", "Heute leider nicht."], "یک پذیرش کوتاه یا رد مؤدبانه."),
        ("matrix", "جای ملاقات", ["Wann?", "um sieben", "Wo?", "vor dem Restaurant"], "زمان و مکان را جداگانه بپرسید."),
    ),
    topic(
        "رزرو و درخواست میز", "Einen Tisch reservieren",
        ("chain", "اطلاعات رزرو", ["einen Tisch", "für zwei", "um sieben"], "تعداد نفر و ساعت را مشخص کنید."),
        ("fork", "میز آزاد است؟", ["Haben Sie einen Tisch frei?", "Ja, hier bitte.", "Nein, leider nicht."], "frei یعنی میز خالی است."),
        ("matrix", "دو تعداد", ["2 Personen", "ein Tisch für zwei", "4 Personen", "ein Tisch für vier"], "بعد از für عدد تعداد نفرات را می‌گویید."),
    ),
    topic(
        "خواندن منو و قیمت", "Speisekarte und Preise",
        ("chain", "از غذا تا قیمت", ["Tomatensuppe", "5,50 €", "fünf Euro fünfzig"], "در نوشتارِ منو اعشار با ویرگول می‌آید."),
        ("matrix", "غذای سبک و اصلی", ["Vorspeise", "Tomatensuppe", "Hauptgericht", "Gemüse mit Reis"], "Vorspeise پیش‌غذا و Hauptgericht غذای اصلی است."),
        ("tiles", "سؤال و پاسخ", ["Was kostet die Suppe?", "Sie kostet 5,50 €."], "با kostet قیمت یک مورد را می‌پرسیم."),
    ),
    topic(
        "پیشنهاد غذا گرفتن", "Eine Empfehlung erfragen",
        ("chain", "پرسش ساده", ["Was", "empfehlen", "Sie?"], "در پرسش با Was، فعل صرف‌شده بعد از آن می‌آید."),
        ("fork", "پیشنهاد به دو سلیقه", ["Was mögen Sie?", "Gemüse → Reisgericht", "Süßes → Apfelkuchen"], "پیشنهاد می‌تواند به سلیقهٔ مهمان بستگی داشته باشد."),
        ("matrix", "پرسش و واکنش", ["Was empfehlen Sie?", "Den Salat.", "Ist das gut?", "Ja, sehr gut."], "den Salat مفعولِ جملهٔ کامل Ich empfehle den Salat است."),
    ),
    topic(
        "سفارش غذا و مخلفات", "Ein Gericht bestellen",
        ("chain", "ساخت سفارش", ["Ich hätte gern", "Gemüse", "mit Reis."], "mit Reis همراهِ غذا را مشخص می‌کند."),
        ("fork", "یک غذا، دو انتخاب", ["Möchten Sie eine Beilage?", "Ja, Reis, bitte.", "Nein, danke."], "Beilage یعنی مخلفات کنار غذا."),
        ("matrix", "انتخاب با آرتیکل", ["der Salat", "Für mich den Salat.", "die Suppe", "Für mich die Suppe."], "آرتیکلِ مذکر در حالت مفعولی به den تبدیل می‌شود."),
    ),
    topic(
        "نوشیدنی یا دسر", "Getränk und Nachtisch",
        ("fork", "دو بخش منو", ["Was möchten Sie noch?", "ein Glas Wasser", "ein Stück Kuchen"], "Glas برای نوشیدنی و Stück برای تکهٔ کیک."),
        ("chain", "یک سفارش اضافه", ["Ich hätte gern", "noch", "einen Tee."], "noch یعنی یک مورد دیگر یا علاوه بر این."),
        ("matrix", "پذیرش و رد", ["Etwas zu trinken?", "Ja, Wasser, bitte.", "Einen Nachtisch?", "Nein, danke."], "با یک پاسخ کوتاه هم می‌توانید مؤدب باشید."),
    ),
    topic(
        "با یا بدون مواد", "Mit oder ohne?",
        ("fork", "یک غذا، دو نسخه", ["Kartoffelsalat", "mit Zwiebeln", "ohne Zwiebeln"], "mit یعنی همراه و ohne یعنی بدون."),
        ("chain", "درخواست بدون یک ماده", ["Könnte ich die Suppe", "ohne Sahne", "bekommen?"], "ماده‌ای که نمی‌خواهید وسط جمله می‌آید."),
        ("matrix", "نمونه‌های کوتاه", ["mit Reis", "همراه برنج", "ohne Salz", "بدون نمک"], "اسم ماده را بعد از mit یا ohne بگذارید."),
    ),
    topic(
        "وقت برای انتخاب", "Noch einen Moment brauchen",
        ("fork", "آماده‌اید؟", ["Möchten Sie bestellen?", "Ja, die Suppe, bitte.", "Einen Moment, bitte."], "اگر آماده نیستید، یک لحظه وقت بخواهید."),
        ("chain", "از منو تا سفارش", ["die Karte lesen", "ein Gericht wählen", "bestellen"], "اول منو، بعد انتخاب، بعد سفارش."),
        ("matrix", "پاسخ کوتاه و کامل", ["Einen Moment, bitte.", "کوتاه و طبیعی", "Könnten Sie kurz warten?", "پرسش مؤدبانه"], "هر دو راه برای درخواست زمان مناسب‌اند."),
    ),
    topic(
        "وسایل کوچک روی میز", "Was liegt auf dem Tisch?",
        ("tiles", "اسم و آرتیکل", ["der Teller", "die Gabel", "das Messer", "das Glas"], "اسم هر وسیله را همراه آرتیکل یاد بگیرید."),
        ("matrix", "از اسم به درخواست", ["der Teller", "einen Teller", "die Serviette", "eine Serviette"], "بعد از Ich hätte gern از شکل مفعولی استفاده کنید."),
        ("fork", "چه چیزی کم است؟", ["Könnten Sie mir … bringen?", "ein Messer", "eine Gabel"], "یک گزینه را انتخاب کنید و جمله را کامل بگویید."),
    ),
    topic(
        "درخواست صورت‌حساب", "Um die Rechnung bitten",
        ("chain", "الگوی کوتاه", ["die Rechnung", "bitte"], "Die Rechnung, bitte. یک درخواست کامل و طبیعی است."),
        ("matrix", "برای من یا ما", ["ich", "Könnten Sie mir …?", "wir", "Könnten Sie uns …?"], "mir یعنی برای من و uns یعنی برای ما."),
        ("fork", "دو راه درخواست", ["Das Essen ist fertig.", "Könnten wir bitte zahlen?", "Die Rechnung, bitte."], "هر دو عبارت زمانِ پرداخت را نشان می‌دهند."),
    ),
    topic(
        "یکجا یا جداگانه", "Zusammen oder getrennt?",
        ("fork", "انتخاب پرداخت", ["Zahlen Sie …?", "zusammen: einmal", "getrennt: einzeln"], "در پرداخت جدا هر نفر سهم خودش را می‌پردازد."),
        ("matrix", "کدام پاسخ؟", ["eine Person zahlt alles", "Zusammen, bitte.", "jede Person zahlt selbst", "Getrennt, bitte."], "عبارت را بر اساس وضعیت انتخاب کنید."),
        ("chain", "یک پرداخت", ["beide Bestellungen", "eine Rechnung", "einmal zahlen"], "سفارش‌ها در یک مبلغ جمع می‌شوند."),
    ),
    topic(
        "پرداخت نقدی یا با کارت", "Bar oder mit Karte?",
        ("fork", "دو روش پرداخت", ["Wie möchten Sie zahlen?", "bar", "mit Karte"], "bar یعنی نقدی و mit Karte یعنی با کارت."),
        ("matrix", "جملهٔ آماده", ["Bargeld", "Ich zahle bar.", "Karte", "Ich zahle mit Karte."], "پیش از bar از mit استفاده نمی‌کنیم."),
        ("chain", "پرسش دربارهٔ روش پرداخت", ["Kann ich", "bar oder mit Karte", "zahlen?"], "در این پرسش، zahlen در پایان می‌آید."),
    ),
    topic(
        "جمع و سهم هر نفر", "Teilbeträge und Summe",
        ("chain", "جمع دو سفارش", ["11,90 €", "+ 8,30 €", "= 20,20 €"], "عدد آخر جمع هر دو سفارش است."),
        ("matrix", "پرداخت جدا", ["Person 1", "11,90 €", "Person 2", "8,30 €"], "هر نفر مبلغ غذای خودش را می‌پردازد."),
        ("fork", "صورت‌حساب را چطور بخوانیم؟", ["20,20 € gesamt", "eine Zahlung: 20,20 €", "zwei Zahlungen: 11,90 + 8,30"], "در هر دو روش مجموع ثابت است."),
    ),
    topic(
        "انعام و گفتن مبلغ نهایی", "Trinkgeld und Endbetrag",
        ("chain", "از حساب تا پرداخت", ["20,20 € Rechnung", "+ 1,80 € Trinkgeld", "= 22,00 €"], "انعامِ این مثال اختیاری است."),
        ("matrix", "دو مبلغ را جدا کنید", ["Rechnung", "مبلغ سفارش‌ها", "Endbetrag", "مبلغی که می‌پردازید"], "انعام در این مثال به مبلغ سفارش‌ها اضافه شده است."),
        ("tiles", "به پیشخدمت بگویید", ["Machen Sie 22 Euro, bitte.", "Das sind 1,80 € Trinkgeld."], "جملهٔ اول مبلغ نهایی را تعیین می‌کند."),
    ),
    topic(
        "بقیهٔ پول و «همین خوب است»", "Wechselgeld und Stimmt so",
        ("fork", "نقد داده‌اید", ["18 € Rechnung · 20 € bar", "2 € zurück", "Stimmt so."], "با Stimmt so می‌گویید بقیهٔ پول را نگه دارد."),
        ("matrix", "دو عبارت متفاوت", ["das Wechselgeld", "باقی‌ماندهٔ پول", "das Trinkgeld", "انعام"], "باقی‌مانده ممکن است به‌عنوان انعام داده شود."),
        ("chain", "از حساب تا انعام", ["Rechnung: 18 €", "Du gibst 20 €.", "Stimmt so, danke."], "در این موقعیت دو یورو به‌عنوان انعام می‌ماند."),
    ),
]


RECIPE_TOPICS = [
    topic(
        "مواد لازم و مقدارها", "Zutaten und Mengen",
        ("tiles", "چه چیز لازم داریم؟", ["zwei Tomaten", "eine Gurke", "100 g Käse", "zwei Löffel Öl"], "نام ماده و مقدار آن را با هم بخوانید."),
        ("matrix", "اندازه یا تعداد", ["100 g", "وزن پنیر", "zwei", "تعداد گوجه"], "برای وزن از Gramm و برای تعداد از عدد استفاده می‌کنیم."),
        ("chain", "از مواد تا فهرست", ["Was fehlt?", "100 g Käse", "Käse kaufen"], "اگر یک ماده کم است آن را به فهرست خرید اضافه کنید."),
    ),
    topic(
        "فعل‌های آماده‌سازی غذا", "Waschen, schneiden, mischen",
        ("chain", "سه کار پی‌درپی", ["Tomaten waschen", "Tomaten schneiden", "alles mischen"], "اول بشویید، بعد خرد کنید، سپس مخلوط کنید."),
        ("matrix", "دو دستور کوتاه", ["Käse dazugeben.", "پنیر را اضافه کنید.", "Salat servieren.", "سالاد را سرو کنید."], "در دستورهای کوتاه، فعل می‌تواند به شکل مصدر بیاید."),
        ("fork", "کدام کار را انجام دهم؟", ["Ist der Salat fertig?", "Noch nicht → mischen", "Ja → servieren"], "servieren پس از آماده‌شدن غذاست."),
    ),
    topic(
        "ترتیب دستور و فعل جداشدنی", "Zuerst, dann, zum Schluss",
        ("scale", "خط زمانی دستور", ["zuerst", "dann", "zum Schluss"], "اول، بعد، در پایان."),
        ("matrix", "مصدر و جملهٔ کامل", ["dazugeben", "Ich gebe das Öl dazu.", "mitbringen", "Ich bringe Brot mit."], "در جملهٔ ساده، پیشوند جدا می‌شود و به آخر می‌رود."),
        ("chain", "سه جملهٔ کوتاه", ["Zuerst schneiden.", "Dann mischen.", "Zum Schluss servieren."], "با کلمه‌های ترتیب، مراحل را روشن کنید."),
    ),
]
