#!/usr/bin/env python3
# بسته صف ۴۹ تا ۶۳ (2026-12-30، اجازه صریح محمدجواد ساعت ۱۹:۵۸ تهران)
# همه محتوا اصل است؛ از کانال و برگه گرامر فقط موضوع گرفته شده.
import pathlib, json
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "batch2View" in s:
    raise SystemExit("already applied")

SECTIONS = [
{"id":"s49","title":"رابط‌های دوتایی تازه: هرچه… همان‌قدر و نه… نه","level":"B1–B2",
"intro":"دو رابطی که جمله‌ات را یک پله رسمی‌تر می‌کنند. قانون ساده: je با صفت مقایسه‌ای می‌آید و فعل جمله‌اش آخر می‌رود؛ desto در جمله اصلی است و فعل بلافاصله بعدش می‌آید. weder … noch یعنی «نه این، نه آن».",
"cards":[
["je … desto …","هرچه … همان‌قدر …","ساختار: Je + صفت‌تر + فاعل + فعلِ آخر، desto + صفت‌تر + فعل + فاعل.","Je früher wir losfahren, desto ruhiger ist die Fahrt.","هرچه زودتر راه بیفتیم، سفر آرام‌تر است."],
["Je mehr Übung, desto sicherer.","هرچه تمرین بیشتر، مطمئن‌تر.","در گفتار روزمره می‌توانی بخش دوم را کوتاه کنی، ولی در نوشتار کاملش کن.","Je mehr du sprichst, desto sicherer wirst du im Dienst.","هرچه بیشتر حرف بزنی، در شیفت مطمئن‌تر می‌شوی."],
["weder … noch …","نه … نه …","فعل یک بار می‌آید و با فاعل هماهنگ می‌شود. بعد از noch اسم یا عبارت دوم می‌آید.","Der Zug hat weder Verspätung noch einen Defekt.","قطار نه تأخیر دارد، نه خرابی."],
["weder Zeit noch Lust","نه وقت، نه حوصله","ترکیب ثابت برای رد مؤدبانه یا خستگی بعد از شیفت.","Nach der Nachtschicht habe ich weder Zeit noch Lust zu kochen.","بعد از شیفت شب نه وقت آشپزی دارم، نه حوصله‌اش را."],
["je länger, desto besser","هرچه طولانی‌تر، بهتر","اشتباه رایج: بعد از desto فعل را آخر نبر؛ فعل دومین جای جمله است.","Je länger die Pause ist, desto besser erhole ich mich.","هرچه استراحت طولانی‌تر باشد، بهتر خستگی درمی‌کنم."]],
"quiz":[
["کدام جمله درست است؟",["Je früher wir starten, desto ruhiger ist es.","Je früher wir starten, desto es ruhiger ist.","Je wir früher starten, desto ruhiger es ist."],0,"بعد از desto فعل بلافاصله می‌آید: desto ruhiger ist es."],
["معنی «weder … noch» چیست؟",["هم … هم","نه … نه","یا … یا"],1,"weder … noch یعنی نه این و نه آن."],
["جای خالی: Je mehr Patienten kommen, ___ mehr Hilfe brauchen wir.",["desto","weil","aber"],0,"جفت je همیشه desto است."]]},

{"id":"s50","title":"بیان نظر رسمی، پله بالاتر","level":"B2–C1 پیش‌نمایش",
"intro":"برای جلسه و ایمیل رسمی: نظر بده، جنبه دیگر را ببین، مؤدبانه مخالفت کن و جمع‌بندی کن. این بخش پیش‌نمایش C1 هم دارد؛ لازم نیست همه را امروز حفظ کنی.",
"cards":[
["Meiner Ansicht nach …","به نظر من … (رسمی)","از meiner Meinung nach رسمی‌تر است؛ در جلسه و متن اداری خوب می‌نشیند.","Meiner Ansicht nach sollten wir den Plan noch einmal prüfen.","به نظر من باید برنامه را یک بار دیگر بررسی کنیم."],
["Einerseits …, andererseits …","از یک سو … از سوی دیگر …","برای دیدن دو جنبه یک تصمیم؛ فعل در هر دو بخش دومین جا می‌ماند.","Einerseits sparen wir Zeit, andererseits steigt das Risiko.","از یک سو وقت ذخیره می‌کنیم، از سوی دیگر خطر بالا می‌رود."],
["Da bin ich anderer Meinung.","اینجا نظر دیگری دارم.","مخالفت مؤدبانه بدون تندی؛ بعدش دلیلت را با weil بیاور.","Da bin ich anderer Meinung, weil die Zahlen etwas anderes zeigen.","اینجا نظر دیگری دارم، چون عددها چیز دیگری نشان می‌دهند."],
["etwas in Kauf nehmen","چیزی را به جان خریدن، پذیرفتنِ هزینه‌اش","یعنی عیب یا هزینه‌ای را آگاهانه قبول می‌کنی تا فایده بزرگ‌تری بگیری.","Für den neuen Job nimmt sie den längeren Weg in Kauf.","برای کار تازه، مسیر طولانی‌تر را به جان می‌خرد."],
["etwas infrage stellen","چیزی را زیر سؤال بردن","در بحث رسمی یعنی درستی یا فایده‌اش را به چالش می‌کشی، نه اینکه حتماً ردش کنی.","Der Bericht stellt die alte Regel infrage.","گزارش، قانون قدیمی را زیر سؤال می‌برد."],
["Zusammenfassend lässt sich sagen …","در جمع‌بندی می‌توان گفت …","پایان‌بندی رسمی متن و ارائه؛ بعدش نتیجه اصلی را یک جمله بگو.","Zusammenfassend lässt sich sagen, dass der neue Ablauf sicherer ist.","در جمع‌بندی می‌توان گفت روند تازه امن‌تر است."]],
"quiz":[
["برای مخالفت مؤدبانه در جلسه کدام بهتر است؟",["Das ist falsch!","Da bin ich anderer Meinung.","Nein, nie!"],1,"Da bin ich anderer Meinung مؤدبانه و رسمی است."],
["«in Kauf nehmen» یعنی چه؟",["خریدن با تخفیف","هزینه یا عیبی را آگاهانه پذیرفتن","قیمت گرفتن"],1,"یعنی هزینه‌اش را به جان می‌خری."],
["جای خالی: Einerseits ist es billiger, ___ ist es langsamer.",["andererseits","trotzdem aber","weil"],0,"جفت einerseits همیشه andererseits است."]]},

{"id":"s51","title":"داستان کوتاه کاری: اولین روز","level":"B2 با نسخه ساده‌تر",
"intro":"قالب تازه داستان: متن کوتاه اصل، واژه‌های کلیدی، یک نکته گرامری و شنیدن با صدای دستگاه. اول نسخه B2 را بخوان، بعد نسخه ساده‌تر را برای مرور ببین.",
"cards":[
["Der erste Arbeitstag","اولین روز کاری","داستان: Als Sara am ersten Morgen in die Werkstatt kam, war sie nervös. Der Meister begrüßte sie freundlich und zeigte ihr den Arbeitsplatz. Zuerst durfte sie nur zuschauen, aber am Nachmittag reparierte sie schon ein kleines Teil allein. Am Abend war sie müde, aber stolz: Der Anfang war geschafft.","Als Sara am ersten Morgen in die Werkstatt kam, war sie nervös.","وقتی سارا اولین صبح به کارگاه آمد، مضطرب بود."],
["nervös sein","مضطرب بودن","واژه داستان: nervös یعنی دلشوره داشتن؛ stolz یعنی مغرور و خوشحال از کار خودت.","Am Anfang war sie nervös, am Ende war sie stolz.","اول مضطرب بود، آخرش به خودش افتخار می‌کرد."],
["der Arbeitsplatz","محل کار، جای کار","واژه داستان: der Meister یعنی استادکار و سرپرست کارگاه؛ zuschauen یعنی تماشا کردن و یاد گرفتن.","Der Meister zeigte ihr den Arbeitsplatz.","استادکار محل کار را به او نشان داد."],
["نکته گرامری: als و wenn","als برای یک بار در گذشته","als + گذشته برای رویداد یک‌باره گذشته؛ wenn برای تکرار یا آینده. در داستان: Als Sara kam … چون فقط یک بار بود.","Als ich gestern ankam, regnete es.","وقتی دیروز رسیدم، باران می‌بارید."],
["نسخه ساده‌تر داستان","همان داستان با جمله‌های کوتاه","Sara ist neu in der Werkstatt. Sie ist nervös. Der Meister ist freundlich. Am Nachmittag arbeitet sie allein. Am Abend ist sie müde und stolz.","Am Nachmittag arbeitet sie allein.","بعدازظهر تنهایی کار می‌کند."]],
"quiz":[
["سارا صبح اول چه حسی داشت؟",["مضطرب بود","عصبانی بود","خواب‌آلود بود"],0,"nervös یعنی مضطرب."],
["برای رویداد یک‌باره گذشته کدام درست است؟",["wenn ich gestern kam","als ich gestern kam","dass ich gestern kam"],1,"als برای یک بار در گذشته است."],
["stolz یعنی چه؟",["خسته","افتخارکردن به کار خود","گرسنه"],1,"stolz یعنی به خودت افتخار می‌کنی."]]},

{"id":"s52","title":"ترکیب‌های ثابت هم‌سطح تو","level":"A2–B1",
"intro":"دو ترکیب ثابت که در محل کار زیاد می‌شنوی. این‌ها را تکه‌تکه ترجمه نکن؛ کل ترکیب را با جمله‌اش یاد بگیر.",
"cards":[
["sich Mühe geben","تلاش کردن، زحمت کشیدن","گذشته‌اش: Er hat sich Mühe gegeben. یعنی واقعاً تلاش کرد.","Gib dir Mühe, dann schaffst du die Prüfung.","تلاش کن، آن وقت امتحان را قبول می‌شوی."],
["Wert auf etwas legen","برای چیزی ارزش قائل بودن","حرف اضافه‌اش auf با آکوزاتیو است: Wert auf Pünktlichkeit legen.","Unser Chef legt Wert auf Pünktlichkeit.","رئیس ما برای وقت‌شناسی ارزش قائل است."],
["sich Mühe geben + zu","تلاش برای انجام کاری","با مصدر و zu می‌آید: sich Mühe geben, pünktlich zu sein.","Sie gibt sich Mühe, jeden Gast freundlich zu begrüßen.","تلاش می‌کند به هر مهمان مؤدبانه خوشامد بگوید."],
["Wert darauf legen, dass …","اهمیت دادن به اینکه …","وقتی بعدش جمله می‌آید، darauf می‌نشیند و جمله با dass ادامه پیدا می‌کند.","Wir legen Wert darauf, dass alle sicher arbeiten.","برای ما مهم است که همه ایمن کار کنند."]],
"quiz":[
["جای خالی: Er legt Wert ___ Pünktlichkeit.",["auf","an","mit"],0,"Wert auf etwas legen ترکیب ثابت است."],
["«sich Mühe geben» یعنی چه؟",["استراحت کردن","تلاش کردن","عجله کردن"],1,"یعنی زحمت می‌کشی و تلاش می‌کنی."],
["گذشته درست کدام است؟",["Er hat sich Mühe gegeben.","Er ist sich Mühe gegeben.","Er hat Mühe sich geben."],0,"با haben و gegeben ساخته می‌شود."]]},

{"id":"s53","title":"واژه‌های گیج‌کننده: scheinbar و anscheinend","level":"B2",
"intro":"دو واژه شبیه با معنای متفاوت. ترفند حافظه ما: scheinbar از Schein یعنی ظاهر فریبنده؛ anscheinend یعنی از شواهد پیداست و احتمالاً درست است.",
"cards":[
["scheinbar","به ظاهر، ولی در واقع نه","وقتی ظاهر گول می‌زند: scheinbar einfach یعنی ظاهراً ساده، ولی نیست.","Die Aufgabe ist nur scheinbar einfach.","این کار فقط ظاهراً ساده است."],
["anscheinend","از قرار معلوم، ظاهراً و احتمالاً درست","وقتی از نشانه‌ها نتیجه می‌گیری: Anscheinend ist der Zug schon weg.","Anscheinend hat der Kollege den Schlüssel vergessen.","از قرار معلوم همکار کلید را فراموش کرده است."],
["ترفند حافظه","Schein یعنی برقِ ظاهر","scheinbar برق ظاهر دارد و فریب می‌دهد؛ anscheinend از نشانه‌ها خبر می‌دهد.","Scheinbar ruhig, aber innerlich nervös.","ظاهراً آرام، ولی در درون مضطرب."],
["در محل کار","انتخاب درست در گزارش","در گزارش شیفت برای حدس مستند anscheinend بگو، نه scheinbar.","Anscheinend war die Tür nicht abgeschlossen.","از قرار معلوم در قفل نبوده است."]],
"quiz":[
["«ظاهراً ساده است ولی در واقع سخت است» کدام؟",["anscheinend einfach","scheinbar einfach","offensichtlich einfach"],1,"scheinbar یعنی ظاهر فریبنده."],
["«از نشانه‌ها پیداست قطار رفته» کدام؟",["Anscheinend ist der Zug weg.","Scheinbar ist der Zug weg.","Der Zug ist scheinbar hier."],0,"anscheinend برای نتیجه‌گیری از شواهد است."],
["Schein در ترفند ما یعنی چه؟",["برق و ظاهر","صدا","سرعت"],0,"scheinbar از ظاهر فریبنده می‌آید."]]},

{"id":"s54","title":"ضرب‌المثل تازه با هشدار موقعیت","level":"A2–B1",
"intro":"سه ضرب‌المثل پرکاربرد با مثال شغلی اصل. هشدار موقعیت را جدی بگیر: ضرب‌المثل را به رئیس و در موقعیت رسمی با احتیاط بگو.",
"cards":[
["Viele Köche verderben den Brei.","آشپز که دوتا شد، آش یا شور می‌شود یا بی‌نمک","وقتی آدم‌های زیاد در یک کار دخالت می‌کنند و کار خراب می‌شود. هشدار: به همکار بگو، نه مستقیم به مدیر.","Bei der Planung haben viele Köche den Brei verdorben.","در برنامه‌ریزی، دخالت زیاد کار را خراب کرد."],
["Wer anderen eine Grube gräbt, fällt selbst hinein.","چاه‌کن همیشه ته چاه است","کسی که برای دیگری دام می‌چیند، خودش گرفتار می‌شود. هشدار: لحنش نصیحت‌گرانه است؛ در بحث کاری کم استفاده کن.","Er wollte dem Kollegen schaden, aber wer anderen eine Grube gräbt, fällt selbst hinein.","می‌خواست به همکار آسیب بزند، ولی چاه‌کن ته چاه افتاد."],
["Lügen haben kurze Beine.","دروغ پایدار نمی‌ماند","یعنی دروغ زود لو می‌رود. هشدار: گفتنش به کسی یعنی متهمش می‌کنی؛ فقط در جمع دوستانه.","Früher oder später kommt alles heraus: Lügen haben kurze Beine.","دیر یا زود همه‌چیز معلوم می‌شود؛ دروغ پایدار نمی‌ماند."],
["در شیفت چطور بگویی؟","مثال امن‌تر","به جای ضرب‌المثل مستقیم، اول واقعیت را بگو و ضرب‌المثل را برای جمع‌بندی نگه دار.","Zu viele Leute haben entschieden. Viele Köche verderben den Brei.","آدم‌های زیادی تصمیم گرفتند؛ آشپز که دوتا شد…"]],
"quiz":[
["«Viele Köche verderben den Brei» کی گفته می‌شود؟",["وقتی غذا خوشمزه است","وقتی دخالت زیاد کار را خراب می‌کند","وقتی آشپز دیر می‌آید"],1,"یعنی مسئول زیاد، کار خراب."],
["«Lügen haben kurze Beine» یعنی چه؟",["دروغگو سریع می‌دود","دروغ زود لو می‌رود","دروغ کوتاه بهتر است"],1,"دروغ پایدار نمی‌ماند."],
["هشدار موقعیت یعنی چه؟",["همیشه بگو","به رئیس و در رسمی با احتیاط بگو","فقط بنویس"],1,"ضرب‌المثل لحن دارد؛ جایش را بشناس."]]},

{"id":"s55","title":"جفت گیج‌کننده: leihen و ausleihen","level":"A2",
"intro":"هر دو یعنی قرض دادن و گرفتن، ولی جهت حرکت فرق می‌کند. ترفند ما: aus یعنی بیرون؛ ausleihen یعنی از کتابخانه بیرون می‌بری، پس قرض می‌گیری.",
"cards":[
["leihen","قرض دادن یا قرض گرفتن (عمومی)","با mir و dir جهت روشن می‌شود: Kannst du mir dein Buch leihen؟ یعنی کتابت را به من قرض می‌دهی؟","Kannst du mir deinen Stift leihen?","می‌توانی خودکارت را به من قرض بدهی؟"],
["ausleihen","از کتابخانه یا جایی قرض گرفتن","در کتابخانه همیشه ausleihen: Ich leihe mir ein Buch aus. فعل جداشدنی است.","Ich leihe mir heute zwei Bücher aus.","امروز دو کتاب از کتابخانه قرض می‌گیرم."],
["verleihen","قرض دادن (رسمی‌تر)","کتابخانه کتاب را verleiht؛ تو آن را ausleihst. جهت‌ها برعکس هم‌اند.","Die Bibliothek verleiht Bücher für vier Wochen.","کتابخانه کتاب‌ها را چهار هفته قرض می‌دهد."],
["در محل کار","ابزار قرض گرفتن","از همکار ابزار می‌گیری: leihen کافی است؛ ausleihen بیشتر برای کتابخانه و مغازه کرایه است.","Darf ich mir deinen Schraubenzieher leihen?","می‌توانم پیچ‌گوشتی‌ات را قرض بگیرم؟"]],
"quiz":[
["در کتابخانه کدام درست است؟",["Ich leihe mir ein Buch aus.","Ich verleihe mir ein Buch.","Ich leihe das Buch der Bibliothek."],0,"از کتابخانه ausleihen می‌گیری."],
["aus در ترفند ما یعنی چه؟",["داخل","بیرون","بالا"],1,"کتاب را بیرون می‌بری، پس قرض می‌گیری."],
["کتابخانه کتاب را چه می‌کند؟",["ausleiht","verleiht","schenkt"],1,"کتابخانه verleihen می‌کند، تو ausleihen."]]},

{"id":"s56","title":"یادگیری با آهنگ و چالش تلفظ","level":"A2–B1",
"intro":"صادقانه: هنوز آهنگ مجاز یا اصل آماده در اپ نداریم و متن آهنگ دیگران را کپی نمی‌کنیم. قالبش آماده است: شنیدن، جای خالی، واژه وارد مرور و چالش زبان‌پیچون اصل خودمان. وقتی آهنگ مجاز رسید، همین قالب پر می‌شود.",
"cards":[
["قالب آهنگ","شنیدن، جای خالی، مرور","قدم‌ها: یک بار گوش کن، بار دوم جای خالی‌ها را پر کن، واژه‌های تازه را ذخیره کن و فردا مرور کن.","Hör zu, füll die Lücken aus, speichere die Wörter.","گوش کن، جای خالی‌ها را پر کن، واژه‌ها را ذخیره کن."],
["زبان‌پیچون اصل ما","سه بار پشت سر هم، بدون اشتباه","جمله تمرینی اصل اپ: Der Schaffner schafft es, den schweren Koffer zu he Schaffen. اول آهسته، بعد سریع‌تر.","Der Schaffner schafft es, den schweren Koffer zu heben.","مأمور قطار از پس بلند کردن چمدان سنگین برمی‌آید."],
["چالش تلفظ","ضبط کن و مقایسه کن","جمله را با صدای دستگاه گوش کن، بعد خودت بلند بگو و سه بار تکرار کن؛ دکمه شمارش پایین کارت است.","Sprich den Satz dreimal laut nach.","جمله را سه بار بلند تکرار کن."],
["جای خالی شنیداری","تمرین امروز","جمله را گوش کن و جای خالی را در تمرین پایین انتخاب کن: Der Zug kommt ___ an.","Der Zug kommt pünktlich an.","قطار سر وقت می‌رسد."]],
"quiz":[
["جای خالی شنیداری: Der Zug kommt ___ an.",["pünktlich","gestern Zug","Bahnhof"],0,"pünktlich یعنی سر وقت."],
["چرا آهنگ آماده در اپ نیست؟",["یادمان رفت","آهنگ مجاز یا اصل آماده نداریم و متن دیگران کپی نمی‌شود","صدا خراب است"],1,"قالب آماده است؛ فایل مجاز هنوز نرسیده."],
["قدم درست قالب آهنگ کدام است؟",["فقط یک بار گوش کن","شنیدن، جای خالی، ذخیره واژه و مرور","ترجمه حفظ کن"],1,"همین چرخه واژه را ماندگار می‌کند."]],
"extra":"<h4>چالش زبان‌پیچون</h4><p>جمله «Der Schaffner schafft es, den schweren Koffer zu heben» را سه بار پشت سر هم بگو و هر بار دکمه را بزن.</p><button class='chip' data-b2count='1'>گفتم، بشمار</button> <span class='mini' id='b2CountOut'>۰ از ۳</span>"},

{"id":"s57","title":"اسم‌های مذکر n‌دار","level":"A2–B1",
"intro":"گروهی از اسم‌های مذکر در همه حالت‌ها به جز فاعلی مفرد، پایان‌بندی n یا en می‌گیرند. بیشترشان آدم‌اند: همکار، دانشجو، مشتری.",
"cards":[
["der Kollege → den Kollegen","همکار","فاعلی: der Kollege. بقیه حالت‌ها: den, dem, des Kollegen.","Ich frage den Kollegen nach dem Plan.","از همکار درباره برنامه می‌پرسم."],
["der Student → dem Studenten","دانشجو","بعد از حرف اضافه داتیو هم n می‌ماند: mit dem Studenten.","Sie spricht mit dem Studenten.","او با دانشجو صحبت می‌کند."],
["der Kunde → des Kunden","مشتری","مضاف‌الیه هم n دارد: die Frage des Kunden یعنی سؤال مشتری.","Die Frage des Kunden ist wichtig.","سؤال مشتری مهم است."],
["der Herr → den Herrn","آقا (استثنای کوتاه)","Herr فقط یک n می‌گیرد: den Herrn, dem Herrn. این را جدا حفظ کن.","Ich begrüße den Herrn am Eingang.","به آقا در ورودی خوشامد می‌گویم."],
["der Name → des Namens","نام (استثنا با s)","Name در مضاف‌الیه s هم می‌گیرد: des Namens؛ بقیه: den Namen.","Die Schreibweise des Namens ist falsch.","املای نام اشتباه است."],
["شناخت گروه","بیشترشان آدم‌اند","پایان‌بندی‌های e و ist و ent و ant در اسم مذکر آدم، نشانه این گروه‌اند: der Polizist, der Patient.","Der Patient wartet auf den Arzt.","بیمار منتظر پزشک است."]],
"quiz":[
["جای خالی: Ich helfe dem ___.",["Kollege","Kollegen","Kolleges"],1,"داتیو هم n می‌گیرد: dem Kollegen."],
["کدام درست است؟",["den Herr","den Herrn","den Herren مفرد"],1,"Herr استثناست: den Herrn."],
["مضاف‌الیه Name کدام است؟",["des Name","des Namens","des Namen"],1,"des Namens با s پایانی."]]},

{"id":"s58","title":"ترتیب وسط جمله","level":"A2–B1",
"intro":"وسط جمله آلمانی ترتیب دارد: زمان، علت، روش، مکان. با جمله شیفت تمرینش کن تا خودکار شود.",
"cards":[
["زمان، علت، روش، مکان","ترتیب چهارتایی وسط جمله","مثال: Ich fahre morgen wegen der Arbeit mit dem Zug nach Berlin. اول زمان، بعد علت، بعد روش، آخر مکان.","Ich fahre morgen wegen der Arbeit mit dem Zug nach Berlin.","فردا به خاطر کار با قطار به برلین می‌روم."],
["اول زمان","morgen, heute, um acht","زمان معمولاً جلوتر از بقیه می‌نشیند: Wir beginnen um sechs mit der Kontrolle.","Wir beginnen um sechs mit der Kontrolle.","ساعت شش کنترل را شروع می‌کنیم."],
["ضمیر جلوتر از اسم","معلوم قبل از تازه","ضمیر و اطلاعات معلوم جلو می‌آیند: Ich gebe ihm das Buch. اول ihm، بعد das Buch.","Ich gebe ihm das Buch morgen.","کتاب را فردا به او می‌دهم."],
["در شیفت","جمله کامل بساز","امشب، به خاطر تأخیر، با اتوبوس، به خانه: Ich fahre heute Abend wegen der Verspätung mit dem Bus nach Hause.","Ich fahre heute Abend wegen der Verspätung mit dem Bus nach Hause.","امشب به خاطر تأخیر با اتوبوس به خانه می‌روم."]],
"quiz":[
["ترتیب درست وسط جمله کدام است؟",["مکان، روش، علت، زمان","زمان، علت، روش، مکان","روش، زمان، مکان، علت"],1,"زمان، علت، روش، مکان."],
["کدام جمله درست‌تر است؟",["Ich fahre mit dem Zug morgen nach Berlin.","Ich fahre morgen mit dem Zug nach Berlin.","Ich fahre nach Berlin morgen mit dem Zug."],1,"زمان قبل از روش و مکان می‌آید."],
["در «Ich gebe ihm das Buch» چرا ihm جلوست؟",["چون کوتاه است","ضمیر و معلوم جلوتر می‌آید","قانون خاص کتاب"],1,"معلوم قبل از اطلاعات تازه."]]},

{"id":"s59","title":"آدم بی‌نام و چیز بی‌نام","level":"A1–A2",
"intro":"کارت یکپارچه ضمیرهای نامعین: وقتی اسم شخص یا چیز را نمی‌دانی یا مهم نیست، این‌ها کارت را راه می‌اندازند.",
"cards":[
["man","آدم، مردم، «می‌شود»","فعلش مثل er است: Man darf hier nicht rauchen. یعنی اینجا نمی‌شود سیگار کشید.","Man darf hier nicht rauchen.","اینجا سیگار کشیدن ممنوع است."],
["jemand / niemand","کسی / هیچ‌کس","jemand یعنی یک نفر نامعلوم؛ niemand یعنی هیچ‌کس. در آکوزاتیو: jemanden.","Jemand hat den Schlüssel vergessen.","کسی کلید را فراموش کرده است."],
["etwas / nichts","چیزی / هیچ‌چیز","etwas برای چیز نامعلوم، nichts برای هیچ‌چیز: Ich brauche nichts.","Brauchst du etwas? Nein, ich brauche nichts.","چیزی لازم داری؟ نه، هیچ‌چیز لازم ندارم."],
["es gibt + آکوزاتیو","وجود دارد، هست","برای گفتن «هست»: Es gibt einen Kaffee im Zug. همیشه آکوزاتیو بعدش می‌آید.","Es gibt einen Speisewagen im Zug.","در قطار واگن رستوران هست."],
["was für ein","چه جور، چه نوع","برای پرسیدن نوع: Was für ein Ticket hast du؟ یعنی چه جور بلیتی داری؟","Was für ein Ticket hast du?","چه جور بلیتی داری؟"],
["derselbe","همان، همان یکی","یعنی دقیقاً همان قبلی: Wir fahren mit demselben Zug. حالت و جنسش عوض می‌شود.","Wir arbeiten in derselben Schicht.","ما در همان شیفت کار می‌کنیم."]],
"quiz":[
["«اینجا نمی‌شود پارک کرد» کدام؟",["Man darf hier nicht parken.","Jemand darf hier nicht parken.","Es parkt hier nicht."],0,"man برای قانون عمومی است."],
["جای خالی: Es gibt ___ Kaffee.",["ein","einen","einem"],1,"بعد از es gibt آکوزاتیو می‌آید."],
["niemand یعنی چه؟",["همه","هیچ‌کس","کسی"],1,"niemand یعنی هیچ‌کس."]]},

{"id":"s60","title":"صفت‌هایی که اسم می‌شوند","level":"B1",
"intro":"صفت می‌تواند اسم شود و پایان‌بندی صفت را نگه می‌دارد. با حرف بزرگ نوشته می‌شود: der Deutsche, etwas Neues.",
"cards":[
["der Deutsche / ein Deutscher","مرد آلمانی","با der پایان‌بندی e، با ein پایان‌بندی er: der Deutsche, ein Deutscher.","Ein Deutscher hilft mir am Bahnhof.","یک مرد آلمانی در ایستگاه به من کمک می‌کند."],
["etwas Neues","چیز تازه‌ای","بعد از etwas و nichts صفت اسم می‌شود و بزرگ نوشته می‌شود: nichts Gutes یعنی هیچ چیز خوبی.","Heute gibt es etwas Neues im Plan.","امروز چیز تازه‌ای در برنامه هست."],
["die Studierenden","دانشجویان","اسم فعلی هم همین‌طور است: die Studierenden, der Angestellte یعنی کارمند.","Die Studierenden lernen in der Bibliothek.","دانشجویان در کتابخانه درس می‌خوانند."],
["der Angestellte","کارمند","در محل کار: die Angestellten یعنی کارمندان؛ پایان‌بندی مثل صفت بعد از der.","Die Angestellten bekommen einen neuen Plan.","کارمندان برنامه تازه‌ای می‌گیرند."],
["اشتباه رایج","حرف بزرگ را فراموش نکن","صفت اسمی اسم است و بزرگ نوشته می‌شود: etwas Wichtiges، نه etwas wichtiges.","Das ist etwas Wichtiges für die Schicht.","این برای شیفت چیز مهمی است."]],
"quiz":[
["کدام درست است؟",["ein Deutsche","ein Deutscher","ein Deutschen فاعلی"],1,"با ein پایان‌بندی er می‌آید."],
["«چیز تازه‌ای» کدام است؟",["etwas neues","etwas Neues","etwas Neue"],1,"بزرگ نوشته می‌شود: etwas Neues."],
["die Angestellten یعنی چه؟",["مدیران","کارمندان","مشتری‌ها"],1,"Angestellte یعنی کارمند."]]},

{"id":"s61","title":"فعل و حرف اضافه‌اش یک تکه است","level":"A2–B1",
"intro":"فعل‌های حرف اضافه ثابت را مثل یک تکه حفظ کن: فعل، حرف اضافه و حالت با هم. گروه‌های تازه محل کار اینجاست.",
"cards":[
["warten auf + آکوزاتیو","منتظر چیزی بودن","auf با آکوزاتیو: Wir warten auf den Zug. نه für، نه an.","Wir warten auf den Zug nach Berlin.","منتظر قطار برلین هستیم."],
["sich freuen auf / über","خوشحال بودن برای آینده / از چیز حاضر","auf برای آینده: Ich freue mich auf den Urlaub. über برای حاضر و گذشته: Ich freue mich über die Nachricht.","Ich freue mich auf den freien Tag.","برای روز تعطیل خوشحالم و منتظرشم."],
["sich interessieren für","علاقه داشتن به","für با آکوزاتیو: Sie interessiert sich für Technik.","Er interessiert sich für alte Züge.","او به قطارهای قدیمی علاقه دارد."],
["teilnehmen an + داتیو","شرکت کردن در","an با داتیو: Ich nehme an dem Kurs teil. فعل جداشدنی است.","Ich nehme an dem Kurs teil.","در دوره شرکت می‌کنم."],
["sich bewerben um / bei","درخواست کار دادن برای / نزد","um برای خود شغل، bei برای شرکت: sich um eine Stelle bei der Bahn bewerben.","Sie bewirbt sich um eine Stelle bei der Bahn.","او برای یک شغل در راه‌آهن درخواست می‌دهد."],
["Angst haben vor + داتیو","ترسیدن از","vor با داتیو: Er hat Angst vor dem Fehler. در محل کار مؤدبانه‌تر: Ich mache mir Sorgen.","Ich habe keine Angst vor der Prüfung.","از امتحان نمی‌ترسم."]],
"quiz":[
["جای خالی: Wir warten ___ den Bus.",["auf","für","an"],0,"warten auf ترکیب ثابت است."],
["برای تعطیلی آینده کدام؟",["sich freuen über den Urlaub","sich freuen auf den Urlaub","sich freuen an den Urlaub"],1,"auf برای آینده است."],
["teilnehmen با کدام حالت؟",["an + آکوزاتیو","an + داتیو","mit + آکوزاتیو"],1,"teilnehmen an + داتیو."]]},

{"id":"s62","title":"مضاف‌الیه یا von؟","level":"A2–B1",
"intro":"مالکیت دو راه دارد: مضاف‌الیه در نوشتار رسمی، von با داتیو در گفتار روزمره. هر دو درست‌اند؛ جایشان فرق می‌کند.",
"cards":[
["das Auto meines Vaters","ماشین پدرم (نوشتاری)","مضاف‌الیه: meines Vaters. در نامه و متن رسمی این شکل می‌نشیند.","Das ist das Büro des Chefs.","این دفتر رئیس است."],
["das Auto von meinem Vater","ماشین پدرم (گفتاری)","von با داتیو: von meinem Vater. در حرف زدن روزمره طبیعی‌تر است.","Das ist das Auto von meinem Kollegen.","این ماشین همکارم است."],
["نام‌ها با s","Annas Buch","برای نام شخص فقط s می‌چسبد: Annas Buch, Marias Schicht. آپاستروف ندارد.","Das ist Annas Arbeitsplatz.","این محل کار آناست."],
["در اداره","کدام را کجا بگو؟","ایمیل رسمی: die Entscheidung der Leitung. حرف با همکار: die Entscheidung von der Leitung هم شنیده می‌شود ولی رسمی نیست.","Die Entscheidung der Leitung ist klar.","تصمیم مدیریت روشن است."]],
"quiz":[
["در ایمیل رسمی کدام بهتر است؟",["das Büro von dem Chef","das Büro des Chefs","das Büro dem Chef"],1,"مضاف‌الیه نوشتاری رسمی است."],
["«کتاب آنا» کدام است؟",["Annas Buch","Anna's Buch","Buch von Anna همیشه غلط"],0,"نام با s و بدون آپاستروف."],
["von با کدام حالت می‌آید؟",["آکوزاتیو","داتیو","مضاف‌الیه"],1,"von همیشه داتیو می‌گیرد."]]},

{"id":"s63","title":"برگه جیب گرامر من","level":"A1–B2",
"intro":"مرجع سریع یک‌نگاهه از گرامر خودمان، بر اساس سطح و مسیرت. کارت‌ها را بخوان و با دکمه پایین برگه‌ات را به صورت متن دانلود و چاپ کن.",
"cards":[
["جایگاه فعل","فعل دومین جای جمله است","قانون طلایی: Ich lerne heute Deutsch. Heute lerne ich Deutsch. فعل همیشه دوم است.","Heute arbeite ich im Zug.","امروز در قطار کار می‌کنم."],
["حرف تعریف و حالت","der, die, das و تغییرشان","آکوزاتیو فقط مذکر را عوض می‌کند: der → den. داتیو: dem, der, dem, den + n.","Ich sehe den Zug und helfe dem Fahrgast.","قطار را می‌بینم و به مسافر کمک می‌کنم."],
["گذشته گفتاری","haben یا sein + اسم مفعول در پایان","حرکت و تغییر با sein: Ich bin gefahren. بقیه با haben: Ich habe gearbeitet.","Gestern habe ich lange gearbeitet.","دیروز طولانی کار کردم."],
["فعل وجهی","مودال دوم، مصدر در پایان","Ich muss heute lernen. nicht müssen یعنی لازم نیست؛ nicht dürfen یعنی ممنوع است.","Ich muss heute früh aufstehen.","امروز باید زود بیدار شوم."],
["رابط‌ها","weil فعل را آخر می‌برد","weil و dass و wenn فعل را آخر می‌برند؛ aber و denn ترتیب را عوض نمی‌کنند.","Ich bleibe, weil ich müde bin.","می‌مانم، چون خسته‌ام."],
["حرف اضافه","آکوزاتیو، داتیو، دوطرفه","durch و für و ohne آکوزاتیو؛ aus و mit و von و zu داتیو؛ in و an و auf با حرکت آکوزاتیو و با سکون داتیو.","Ich gehe in die Küche. Ich bin in der Küche.","به آشپزخانه می‌روم. در آشپزخانه هستم."]],
"quiz":[
["فعل در جمله اصلی کجاست؟",["اول","دوم","آخر"],1,"فعل دومین جای جمله است."],
["بعد از weil فعل کجا می‌رود؟",["دوم","آخر","اول"],2,"weil فعل را آخر می‌برد."],
["«nicht müssen» یعنی چه؟",["ممنوع است","لازم نیست","نمی‌توانم"],1,"nicht müssen یعنی لازم نیست."]],
"extra":"<h4>برگه جیبی تو</h4><p>دکمه زیر متن برگه جیب را دانلود می‌کند تا چاپش کنی و در جیب شیفت بگذاری.</p><button class='chip' data-b2dl='1'>دانلود برگه جیب گرامر</button>"}
]

# fix known typo guard
for sec in SECTIONS:
    for c in sec["cards"]:
        for i,v in enumerate(c):
            c[i]=v.replace("zu he Schaffen","zu heben")

html_block = """
<!-- queue-49-63-v1-html -->
<div id="batch2View" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="batch2Back" type="button">→ برگشت به تمرین‌ها</button>
<div class="lesson-head"><h2>بسته دوم: از رابط تا برگه جیب</h2><div class="de" dir="ltr">Konnektoren · Redemittel · Grammatik-Extras</div>
<p>پانزده بخش تازه یکجا: رابط‌های دوتایی، بیان نظر رسمی، داستان کاری، ترکیب ثابت، واژه گیج‌کننده، ضرب‌المثل، قالب آهنگ و چالش تلفظ، و هفت کارت گرامر کاربردی تا برگه جیب. همه متن‌ها و تمرین‌ها اصل همین اپ‌اند.</p></div>
<section class="p0-card" aria-label="بسته دوم"><div id="batch2Body"></div></section>
</div></div>
<!-- /queue-49-63-v1-html -->
"""

js = """
<script>
/* ===== بسته صف ۴۹ تا ۶۳ (2026-12-30، اجازه صریح محمدجواد) =====
   همه محتوا اصل است؛ از کانال و برگه گرامر فقط موضوع گرفته شده. */
(function(){
"use strict";
var body=document.getElementById("batch2Body"); if(!body)return;
function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function fa(n){return typeof window.faNum==="function"?window.faNum(n):String(n);}
function mix(x){return typeof window.mixText==="function"?window.mixText(x):esc(x);}
function speakB(t,slow){if(!("speechSynthesis" in window))return;speechSynthesis.cancel();
 var u=new SpeechSynthesisUtterance(t);u.lang="de-DE";u.rate=slow?0.6:0.92;
 if(typeof pickGermanVoices==="function"){var p=pickGermanVoices();
  if(p&&(p.female||p.male))u.voice=p.female||p.male;}
 speechSynthesis.speak(u);}
function saved(de){return !!(window.state&&window.state.srs&&window.state.srs["batch2:"+de]);}
function saveW(de,faText){if(!(window.state&&window.state.srs))return;
 var id="batch2:"+de,r=window.state.srs[id]||{level:0,wrong:0};
 r.level=0;r.due=Date.now();r.story={de:de,fa:faText};window.state.srs[id]=r;
 if(typeof saveProgress==="function")saveProgress();
 if(typeof renderSrsStatus==="function")renderSrsStatus();}
var SECTIONS=__DATA__;
function renderHome(){
 body.innerHTML="<p class='mini'>"+fa(SECTIONS.length)+" بخش تازه؛ هر بخش کارت، شنیدن عادی و آهسته، ذخیره در جعبه مرور و تمرین فوری دارد.</p>"+
 "<div class='hub-list'>"+SECTIONS.map(function(s,i){
  return "<button class='hub-item' data-b2sec='"+i+"'><b>"+esc(s.title)+"</b><span>"+esc(s.level)+" · "+fa(s.cards.length)+" کارت · "+fa(s.quiz.length)+" تمرین</span></button>";}).join("")+"</div>";
 body.querySelectorAll("[data-b2sec]").forEach(function(b){b.onclick=function(){renderSection(SECTIONS[+b.getAttribute("data-b2sec")]);};});
}
function renderSection(sec){
 body.innerHTML="<button class='back-btn' id='batch2Home'>→ همه بخش‌ها</button>"+
 "<h3>"+esc(sec.title)+" <small>"+esc(sec.level)+"</small></h3><p>"+esc(sec.intro)+"</p>"+
 sec.cards.map(function(c,i){return "<div class='phrase-card' style='padding:14px;margin:10px 0'>"+
  "<div dir='ltr' style='text-align:left;font-weight:900;font-size:1.05rem'>"+esc(c[0])+"</div>"+
  "<div>"+esc(c[1])+"</div>"+(c[2]?"<p class='mini' style='white-space:pre-line'>"+esc(c[2])+"</p>":"")+
  (c[3]?"<div dir='ltr' style='text-align:left'>"+esc(c[3])+"</div><div class='mini'>"+esc(c[4]||"")+"</div>":"")+
  "<div class='row'><button class='chip' data-b2speak='"+i+"'>🔊 گوش کن</button>"+
  "<button class='chip' data-b2slow='"+i+"'>🐢 آهسته</button>"+
  "<button class='chip' data-b2save='"+i+"'>"+(saved(c[0])?"✓ در مرور":"＋ ذخیره در مرور")+"</button></div></div>";}).join("")+
 (sec.extra||"")+
 "<h4>تمرین فوری</h4>"+sec.quiz.map(function(q,qi){
  return "<div class='phrase-card qz-card'><div class='qz-q'><span class='qz-num'>"+fa(qi+1)+"</span><b class='qz-qtext'>"+mix(q[0])+"</b></div><div class='qz-opts'>"+
  q[1].map(function(opt,oi){return "<button type='button' class='qz-opt' dir='auto' data-b2q='"+qi+"' data-b2o='"+oi+"'>"+mix(opt)+"</button>";}).join("")+
  "</div><p class='mini qz-feed' id='b2Feed"+qi+"'></p></div>";}).join("");
 document.getElementById("batch2Home").onclick=function(){renderHome();window.scrollTo({top:0,behavior:"instant"});};
 body.querySelectorAll("[data-b2speak]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-b2speak")];speakB(c[3]||c[0],false);};});
 body.querySelectorAll("[data-b2slow]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-b2slow")];speakB(c[3]||c[0],true);};});
 body.querySelectorAll("[data-b2save]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-b2save")];saveW(c[0],c[1]);b.textContent="✓ در مرور";};});
 var cnt=0;
 body.querySelectorAll("[data-b2count]").forEach(function(b){b.onclick=function(){
  cnt=Math.min(3,cnt+1);
  var out=document.getElementById("b2CountOut");
  if(out)out.textContent=fa(cnt)+" از ۳"+(cnt>=3?" — آفرین، چالش تمام شد!":"");};});
 body.querySelectorAll("[data-b2dl]").forEach(function(b){b.onclick=function(){
  var lines=["برگه جیب گرامر من — آلمانی برای کار",""];
  sec.cards.forEach(function(c){lines.push(c[0]+" — "+c[1]);lines.push(c[2]||"");lines.push(c[3]||"");lines.push("");});
  var blob=new Blob([lines.join("\\n")],{type:"text/plain;charset=utf-8"});
  var a=document.createElement("a");a.href=URL.createObjectURL(blob);
  a.download="grammatik-taschenblatt.txt";document.body.appendChild(a);a.click();
  setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);};});
 body.querySelectorAll("[data-b2q]").forEach(function(b){b.onclick=function(){
  var qi=+b.getAttribute("data-b2q"),oi=+b.getAttribute("data-b2o"),q=sec.quiz[qi];
  var feed=document.getElementById("b2Feed"+qi);
  if(oi===q[2]){feed.textContent="✓ درست است. "+q[3];
   if(window.state){window.state.xp=(window.state.xp||0)+2;if(typeof saveProgress==="function")saveProgress();}}
  else feed.textContent="✗ نه؛ دوباره فکر کن. "+q[3];};});
 window.scrollTo({top:0,behavior:"instant"});
}
function openBatch2(){if(typeof showOnly==="function")showOnly("batch2View");renderHome();window.scrollTo({top:0,behavior:"instant"});}
window.openBatch2=openBatch2;
var back=document.getElementById("batch2Back");
if(back)back.onclick=function(){showOnly("practiceView");};
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!document.getElementById("batch2Hub")){
 var b=document.createElement("button");b.className="hub-item";b.id="batch2Hub";b.type="button";
 b.innerHTML="<b>بسته دوم: از رابط تا برگه جیب</b><span>پانزده بخش تازه: رابط دوتایی، نظر رسمی، داستان کاری، ضرب‌المثل، چالش تلفظ و گرامر کاربردی</span>";
 b.onclick=openBatch2;hub.insertBefore(b,hub.firstChild);
}
})();
</script>
"""
js = js.replace("__DATA__", json.dumps(SECTIONS, ensure_ascii=False))

anchor = "<!-- /queue-23-35-v1-html -->"
assert anchor in s
s = s.replace(anchor, anchor + html_block, 1)
assert "</body>" in s
s = s.replace("</body>", js + "\n</body>", 1)

old_change = "<li><span class=\"af-dot\"></span><span><b>گفت‌وگوی زنده</b> در بخش گفتاری: سؤال، انتخاب جواب و بلند گفتن.</span></li>"
new_change = "<li><span class=\"af-dot\"></span><span><b>بسته دوم</b> در تمرین‌ها: پانزده بخش تازه از رابط دوتایی تا برگه جیب گرامر.</span></li>\n    " + old_change
if old_change in s:
    s = s.replace(old_change, new_change, 1)
    # keep list at 4 items: drop last flashcard item
    last = "\n    <li><span class=\"af-dot\"></span><span><b>فلش‌کارت درست شد:</b> «بلدم» از چرخه نزدیک بیرون می‌رود و فقط «هنوز نه» تکرار می‌شود.</span></li>"
    s = s.replace(last, "", 1)

p.write_text(s, encoding="utf-8")
print("sections", len(SECTIONS), "cards", sum(len(x["cards"]) for x in SECTIONS), "quiz", sum(len(x["quiz"]) for x in SECTIONS), "bytes", len(s.encode()))
