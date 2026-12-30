#!/usr/bin/env python3
# بسته سوم: منابع مجاز مشاغل (2026-12-30، موافقت محمدجواد با پیشنهاد منابع مجاز)
# Lunes: واژه‌ها CC0 1.0 (بررسی صفحه‌به‌صفحه از API عمومی مشاغل)؛ معنی و مثال فارسی اصل این اپ.
# Berufs-ABC (Bertelsmann Stiftung): موضوع جمله‌های شروع کار، CC BY-SA 4.0 با ذکر منبع؛ متن جزوه کپی نشده.
# ZUM Deutsch Lernen: قالب تطبیق شغل با جمله موصولی، CC BY-SA 4.0 با ذکر منبع؛ جمله‌ها اصل این اپ.
# vhs/گوته/DW/IQ وارد محتوا نشدند. راه‌آهن و طلا و حسابداری محتوای اصل خودمان می‌ماند.
import pathlib, json
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "batch3View" in s:
    raise SystemExit("already applied")

def W(de, fa, note, ex, exfa):
    return [de, fa, note, ex, exfa]

SECTIONS = [
{"id":"l1","title":"واژه‌های تازه برق","level":"A2–B1 · منبع واژه: Lunes (CC0)",
"intro":"هشت واژه واقعی کارگاه برق که در اپ نبود. واژه‌ها از فهرست آزاد Lunes با مجوز CC0 آمده‌اند؛ معنی و مثال فارسی را خودمان نوشته‌ایم. آرتیکل و جمع را با هم یاد بگیر.",
"cards":[
W("die Abisolierzange","انبردست روکش‌بردار سیم","برای برداشتن روکش سیم بدون بریدن رشته‌های مسی. جمعش در فهرست منبع نیامده؛ با آرتیکل die یادش بگیر.","Mit der Abisolierzange entferne ich die Isolierung vom Kabel.","با انبردست روکش‌بردار، روکش کابل را برمی‌دارم."),
W("die Abzweigdose (جمع: Abzweigdosen)","قوطی تقسیم برق","جعبه‌ای در دیوار یا سقف که سیم‌ها آنجا به هم وصل و تقسیم می‌شوند.","Die Abzweigdose sitzt über der Tür.","قوطی تقسیم بالای در قرار دارد."),
W("der Bewegungsmelder (جمع: Bewegungsmelder)","سنسور حرکت","حرکت را تشخیص می‌دهد و چراغ یا زنگ را روشن می‌کند.","Der Bewegungsmelder schaltet das Licht im Flur ein.","سنسور حرکت چراغ راهرو را روشن می‌کند."),
W("die Brandmeldeanlage (جمع: Brandmeldeanlagen)","سیستم اعلام حریق","مجموعه حسگرها و آژیرهایی که دود و آتش را زود خبر می‌دهند.","Die Brandmeldeanlage wird einmal im Jahr geprüft.","سیستم اعلام حریق سالی یک بار بررسی می‌شود."),
W("die Crimpzange (جمع: Crimpzangen)","انبر پرس سرسیم","سرسیم را با فشار روی سیم پرس و محکم می‌کند.","Mit der Crimpzange presse ich die Aderendhülse fest.","با انبر پرس، سرسیم را محکم پرس می‌کنم."),
W("der Durchgangsprüfer (جمع: Durchgangsprüfer)","تستر پیوستگی مدار","نشان می‌دهد مسیر سیم قطع است یا جریان از آن رد می‌شود.","Der Durchgangsprüfer piept, die Leitung ist in Ordnung.","تستر بوق می‌زند؛ مسیر سیم سالم است."),
W("der Fehlerstromschutzschalter","کلید محافظ جان (FI)","اگر جریان نشتی خطرناک شود، برق را فوراً قطع می‌کند تا آدم برق نگیرد.","Der Fehlerstromschutzschalter hat ausgelöst.","کلید محافظ جان قطع کرده است."),
W("die Erdungsanlage (جمع: Erdungsanlagen)","سیستم ارت و اتصال زمین","جریان خطا را به زمین می‌برد و از آدم و دستگاه محافظت می‌کند.","Die Erdungsanlage muss regelmäßig gemessen werden.","سیستم ارت باید مرتب اندازه‌گیری شود.")],
"quiz":[
["«سنسور حرکت» کدام است؟",["der Bewegungsmelder","die Abzweigdose","die Crimpzange"],0,"Bewegung یعنی حرکت و Melder یعنی خبرکننده."],
["کلید محافظ جان چه می‌کند؟",["چراغ را روشن می‌کند","هنگام نشتی خطرناک برق را قطع می‌کند","سیم را پرس می‌کند"],1,"Fehlerstrom یعنی جریان خطا و نشتی."],
["با Abisolierzange چه می‌کنی؟",["روکش سیم را برمی‌داری","دیوار را سوراخ می‌کنی","ولتاژ را اندازه می‌گیری"],0,"Isolierung همان روکش سیم است."]]},

{"id":"l2","title":"واژه‌های تازه فناوری اطلاعات","level":"A2–B1 · منبع واژه: Lunes (CC0)",
"intro":"هشت واژه پرکاربرد اداره و پشتیبانی فنی. واژه‌ها از Lunes با مجوز CC0؛ معنی و مثال فارسی اصل این اپ است.",
"cards":[
W("das Benutzerkonto (جمع: Benutzerkonten)","حساب کاربری","حسابی که با آن وارد سیستم یا برنامه می‌شوی.","Mein Benutzerkonto ist gesperrt.","حساب کاربری‌ام قفل شده است."),
W("das Betriebssystem (جمع: Betriebssysteme)","سیستم‌عامل","برنامه اصلی رایانه، مثل ویندوز یا لینوکس، که بقیه برنامه‌ها روی آن کار می‌کنند.","Das Betriebssystem braucht ein Update.","سیستم‌عامل به به‌روزرسانی نیاز دارد."),
W("die Datensicherung (جمع: Datensicherungen)","پشتیبان‌گیری از داده","نسخه دوم از فایل‌ها برای وقتی که دستگاه خراب شود.","Die Datensicherung läuft jede Nacht automatisch.","پشتیبان‌گیری هر شب خودکار انجام می‌شود."),
W("die Firewall (جمع: Firewalls)","دیوار آتش، فایروال","دسترسی‌های خطرناک شبکه را می‌بندد و از سیستم محافظت می‌کند.","Die Firewall blockiert den unbekannten Zugriff.","فایروال دسترسی ناشناس را مسدود می‌کند."),
W("die Festplatte (جمع: Festplatten)","هارد دیسک","جای ذخیره فایل‌ها و برنامه‌ها در رایانه.","Die Festplatte ist fast voll.","هارد تقریباً پر شده است."),
W("die IP-Adresse (جمع: IP-Adressen)","نشانی آی‌پی","نشانی عددی هر دستگاه در شبکه.","Wie lautet die IP-Adresse des Druckers?","نشانی آی‌پی چاپگر چیست؟"),
W("die Malware","بدافزار","برنامه زیان‌آوری که به سیستم آسیب می‌زند یا داده می‌دزدد.","Das Antivirenprogramm hat Malware gefunden.","آنتی‌ویروس بدافزار پیدا کرده است."),
W("die Benutzeroberfläche (جمع: Benutzeroberflächen)","رابط کاربری","همان صفحه و دکمه‌هایی که کاربر می‌بیند و با آن‌ها کار می‌کند.","Die neue Benutzeroberfläche ist übersichtlicher.","رابط کاربری تازه مرتب‌تر و روشن‌تر است.")],
"quiz":[
["«حساب کاربری» کدام است؟",["das Benutzerkonto","die Festplatte","die Firewall"],0,"Benutzer یعنی کاربر و Konto یعنی حساب."],
["Datensicherung برای چیست؟",["سریع‌تر شدن اینترنت","داشتن نسخه پشتیبان از فایل‌ها","بستن دسترسی شبکه"],1,"Sicherung اینجا یعنی امن نگه داشتن نسخه دوم."],
["Malware یعنی چه؟",["برنامه مفید","بدافزار","رابط کاربری"],1,"Malware برنامه زیان‌آور است."]]},

{"id":"l3","title":"واژه‌های تازه لجستیک و انبار","level":"A2–B1 · منبع واژه: Lunes (CC0)",
"intro":"هشت واژه انبار و ارسال که در شیفت زیاد می‌شنوی. واژه‌ها از Lunes با مجوز CC0؛ معنی و مثال فارسی اصل این اپ است.",
"cards":[
W("das Ablaufdatum (جمع: Ablaufdaten)","تاریخ انقضا","آخرین روزی که کالا قابل فروش یا مصرف است.","Prüf bitte das Ablaufdatum auf jeder Packung.","لطفاً تاریخ انقضای روی هر بسته را بررسی کن."),
W("die Chargennummer","شماره سری ساخت (بچ)","شماره‌ای که دسته تولید کالا را مشخص می‌کند؛ برای پیگیری خرابی مهم است.","Die Chargennummer steht auf dem Etikett.","شماره سری ساخت روی برچسب است."),
W("der Frachtbrief (جمع: Frachtbriefe)","بارنامه","سند همراه بار که فرستنده، گیرنده و نوع کالا را نشان می‌دهد.","Der Fahrer unterschreibt den Frachtbrief.","راننده بارنامه را امضا می‌کند."),
W("das Hochregal (جمع: Hochregale)","قفسه بلند انبار","قفسه‌های چندطبقه بلند که با لیفتراک پر و خالی می‌شوند.","Die Palette steht oben im Hochregal.","پالت بالای قفسه بلند است."),
W("der Kommissionierwagen (جمع: Kommissionierwagen)","گاری جمع‌آوری سفارش","گاری‌ای که سفارش‌ها را با آن از قفسه‌ها جمع می‌کنی.","Mit dem Kommissionierwagen sammle ich die Bestellung.","با گاری جمع‌آوری، سفارش را جمع می‌کنم."),
W("der Lagerbestand (جمع: Lagerbestände)","موجودی انبار","مقدار کالایی که همین حالا در انبار هست.","Der Lagerbestand stimmt nicht mit der Liste überein.","موجودی انبار با فهرست نمی‌خواند."),
W("die Laderampe (جمع: Laderampen)","سکوی بارگیری","سکوی هم‌سطح کامیون برای بار زدن و خالی کردن.","Der Lkw steht schon an der Laderampe.","کامیون همین حالا کنار سکوی بارگیری است."),
W("der Etikettendrucker (جمع: Etikettendrucker)","چاپگر برچسب","برچسب نشانی و بارکد بسته‌ها را چاپ می‌کند.","Der Etikettendrucker hat kein Papier mehr.","چاپگر برچسب دیگر کاغذ ندارد.")],
"quiz":[
["«بارنامه» کدام است؟",["der Frachtbrief","das Hochregal","die Laderampe"],0,"Fracht یعنی بار و Brief اینجا سند است."],
["Ablaufdatum را کجا بررسی می‌کنی؟",["روی بسته کالا","روی کامیون","روی قفسه"],0,"تاریخ انقضا روی بسته چاپ می‌شود."],
["Lagerbestand یعنی چه؟",["سکوی بارگیری","موجودی انبار","شماره سری ساخت"],1,"Bestand یعنی موجودی."]]},

{"id":"l4","title":"واژه‌های تازه فروش و خدمات","level":"A2–B1 · منبع واژه: Lunes (CC0)",
"intro":"هشت واژه فروشگاه و صندوق. واژه‌ها از Lunes با مجوز CC0؛ معنی و مثال فارسی اصل این اپ است.",
"cards":[
W("die Aktionsware (جمع: Aktionswaren)","کالای حراج و تبلیغاتی","کالایی که برای مدت کوتاه با قیمت ویژه فروخته می‌شود.","Die Aktionsware steht am Eingang.","کالای حراج کنار ورودی است."),
W("die Anprobe (جمع: Anproben)","اتاق پرو و پرو کردن","هم جای پرو کردن لباس است، هم خودِ پرو کردن.","Die Anprobe ist hinten links.","اتاق پرو عقب سمت چپ است."),
W("der Einkaufswagen (جمع: Einkaufswagen)","چرخ خرید فروشگاه","چرخ بزرگی که مشتری خریدش را در آن می‌گذارد.","Der Einkaufswagen steht vor dem Regal.","چرخ خرید جلوی قفسه است."),
W("das Falschgeld","پول تقلبی","اسکناس جعلی؛ جمع ندارد و در صندوق باید مراقبش بود.","An der Kasse prüfen wir große Scheine auf Falschgeld.","در صندوق اسکناس‌های درشت را برای تقلبی بودن بررسی می‌کنیم."),
W("die Filiale (جمع: Filialen)","شعبه فروشگاه","هر فروشگاه یک زنجیره، یک شعبه است.","Unsere Filiale schließt um zwanzig Uhr.","شعبه ما ساعت هشت شب می‌بندد."),
W("der Grundpreis (جمع: Grundpreise)","قیمت پایه (به ازای واحد)","قیمت هر کیلو یا هر لیتر، تا مشتری بتواند مقایسه کند.","Der Grundpreis steht klein auf dem Preisschild.","قیمت پایه با خط کوچک روی برچسب قیمت است."),
W("die Girokarte (جمع: Girokarten)","کارت بانکی آلمانی","کارت پرداخت رایج آلمان که مستقیم از حساب برداشت می‌کند.","Zahlen Sie bar oder mit Girokarte?","نقدی پرداخت می‌کنید یا با کارت بانکی؟"),
W("die Bestandskontrolle (جمع: Bestandskontrollen)","کنترل موجودی","شمردن و بررسی کالای قفسه و انبار.","Heute Abend machen wir die Bestandskontrolle.","امشب کنترل موجودی انجام می‌دهیم.")],
"quiz":[
["«شعبه» کدام است؟",["die Filiale","die Anprobe","das Falschgeld"],0,"Filiale یعنی شعبه یک زنجیره."],
["Grundpreis برای چیست؟",["مقایسه قیمت هر کیلو یا لیتر","تخفیف کارکنان","قیمت چرخ خرید"],0,"قیمت پایه برای مقایسه منصفانه است."],
["مشتری لباس را کجا پرو می‌کند؟",["an der Kasse","in der Anprobe","am Eingang"],1,"Anprobe اتاق پرو است."]]},

{"id":"l5","title":"واژه‌های تازه پرستاری و درمان","level":"B1 · منبع واژه: Lunes (CC0)",
"intro":"هشت واژه بخش و درمانگاه. واژه‌ها از Lunes با مجوز CC0؛ معنی و مثال فارسی اصل این اپ است.",
"cards":[
W("die Ampulle (جمع: Ampullen)","آمپول شیشه‌ای دارو","ظرف شیشه‌ای کوچک داروی تزریقی.","Die Ampulle wird vor dem Aufziehen geprüft.","آمپول پیش از کشیدن دارو بررسی می‌شود."),
W("der Befund (جمع: Befunde)","نتیجه معاینه و آزمایش","گزارش پزشک از یافته‌های معاینه یا آزمایش بیمار.","Der Befund ist noch nicht da.","نتیجه آزمایش هنوز نیامده است."),
W("die Blutuntersuchung","آزمایش خون","بررسی نمونه خون در آزمایشگاه.","Morgen früh machen wir eine Blutuntersuchung.","فردا صبح آزمایش خون انجام می‌دهیم."),
W("die Einverständniserklärung","فرم رضایت بیمار","برگه‌ای که بیمار با امضایش به درمان یا عمل رضایت می‌دهد.","Der Patient unterschreibt die Einverständniserklärung.","بیمار فرم رضایت را امضا می‌کند."),
W("das Beatmungsgerät","دستگاه تنفس مصنوعی (ونتیلاتور)","به بیمار در نفس کشیدن کمک می‌کند یا به جای او نفس می‌کشد.","Das Beatmungsgerät läuft ruhig und gleichmäßig.","دستگاه تنفس آرام و یکنواخت کار می‌کند."),
W("der Duschstuhl","صندلی حمام بیمار","صندلی مخصوص دوش گرفتن بیمار کم‌توان.","Der Duschstuhl steht schon im Bad.","صندلی حمام همین حالا در حمام است."),
W("die Ergotherapie","کاردرمانی","درمان با تمرین‌های روزمره برای برگشتن توان دست و بدن.","Nach dem Schlaganfall bekommt er Ergotherapie.","بعد از سکته، کاردرمانی می‌گیرد."),
W("die Blinddarmentzündung","التهاب آپاندیس (آپاندیسیت)","التهاب آپاندیس که معمولاً با درد شکم و عمل همراه است.","Bei Blinddarmentzündung muss oft operiert werden.","در آپاندیسیت اغلب باید عمل کرد.")],
"quiz":[
["«نتیجه آزمایش» کدام است؟",["der Befund","die Ampulle","der Duschstuhl"],0,"Befund یافته و نتیجه معاینه است."],
["Einverständniserklärung را چه کسی امضا می‌کند؟",["بیمار","راننده","آشپز"],0,"بیمار با امضایش رضایت می‌دهد."],
["Beatmungsgerät برای چیست؟",["اندازه‌گیری فشار","کمک به نفس کشیدن بیمار","آزمایش خون"],1,"Atmung یعنی تنفس."]]},

{"id":"l6","title":"واژه‌های تازه نجاری و چوب","level":"A2–B1 · منبع واژه: Lunes (CC0)",
"intro":"هشت واژه کارگاه چوب. واژه‌ها از Lunes با مجوز CC0؛ معنی و مثال فارسی اصل این اپ است.",
"cards":[
W("die Absauganlage (جمع: Absauganlagen)","دستگاه مکش خاک‌اره","گرد و خاک‌اره را از روی دستگاه‌ها می‌مکد و هوا را تمیز نگه می‌دارد.","Schalt bitte die Absauganlage ein.","لطفاً دستگاه مکش خاک‌اره را روشن کن."),
W("der Bandschleifer (جمع: Bandschleifer)","سنباده نواری برقی","با نوار سنباده چرخان، سطح چوب را صاف می‌کند.","Mit dem Bandschleifer glätte ich die Tischplatte.","با سنباده نواری صفحه میز را صاف می‌کنم."),
W("die Bohle (جمع: Bohlen)","تخته کلفت چوبی","تخته ضخیم و سنگین برای کارهای سازه‌ای و کف.","Die Bohle ist zu schwer für eine Person.","تخته کلفت برای یک نفر زیادی سنگین است."),
W("die Fertigungszeichnung (جمع: Fertigungszeichnungen)","نقشه ساخت","نقشه دقیق با اندازه‌ها که قطعه طبق آن ساخته می‌شود.","Alle Maße stehen in der Fertigungszeichnung.","همه اندازه‌ها در نقشه ساخت هست."),
W("die Formatkreissäge (جمع: Formatkreissägen)","اره گرد برش صفحه","اره بزرگ کارگاه برای برش دقیق صفحه‌های چوبی.","An der Formatkreissäge gilt: Schutzbrille tragen.","پای اره برش صفحه قانون این است: عینک ایمنی بزن."),
W("die Gehrung (جمع: Gehrungen)","برش فارسی (زاویه‌دار)","برش با زاویه، معمولاً ۴۵ درجه، برای گوشه قاب و قرنیز.","Für den Rahmen schneide ich eine Gehrung.","برای قاب، برش فارسی می‌زنم."),
W("der Holzdübel (جمع: Holzdübel)","دوبل چوبی اتصال","میله چوبی کوچکی که دو قطعه را به هم وصل می‌کند.","Die Teile werden mit Holzdübeln verbunden.","قطعه‌ها با دوبل چوبی به هم وصل می‌شوند."),
W("die Holzmaserung (جمع: Holzmaserungen)","رگه و نقش چوب","خط‌های طبیعی روی چوب که جهت و زیبایی‌اش را نشان می‌دهد.","Die Holzmaserung läuft längs zur Platte.","رگه چوب در طول صفحه می‌رود.")],
"quiz":[
["«برش فارسی» کدام است؟",["die Gehrung","die Bohle","der Holzdübel"],0,"Gehrung برش زاویه‌دار گوشه است."],
["Absauganlage چه می‌کند؟",["چوب را می‌برد","خاک‌اره را می‌مکد","رنگ می‌زند"],1,"saugen یعنی مکیدن."],
["اندازه‌های ساخت کجا نوشته شده؟",["in der Fertigungszeichnung","im Holz","auf dem Boden"],0,"نقشه ساخت همه اندازه‌ها را دارد."]]},

{"id":"l7","title":"واژه‌های تازه عمران و ساختمان","level":"A2–B1 · منبع واژه: Lunes (CC0)",
"intro":"هشت واژه کارگاه ساختمانی. واژه‌ها از Lunes با مجوز CC0؛ معنی و مثال فارسی اصل این اپ است. برای معماری و عمران هنوز منبع آزاد کامل نداریم و بقیه مسیر اصل خودمان است.",
"cards":[
W("die Armierung (جمع: Armierungen)","آرماتوربندی، میلگرد بتن","میلگردهای داخل بتن که آن را در برابر کشش قوی می‌کنند.","Die Armierung liegt schon in der Schalung.","آرماتور همین حالا داخل قالب است."),
W("die Außendämmung (جمع: Außendämmungen)","عایق‌کاری بیرونی دیوار","لایه عایق روی نمای ساختمان برای نگه داشتن گرما.","Die Außendämmung spart Heizkosten.","عایق بیرونی هزینه گرمایش را کم می‌کند."),
W("der Betonmischer (جمع: Betonmischer)","بتونیر، دستگاه مخلوط بتن","سیمان و شن و آب را می‌چرخاند و بتن می‌سازد.","Der Betonmischer läuft seit dem Morgen.","بتونیر از صبح کار می‌کند."),
W("die Dämmplatte (جمع: Dämmplatten)","صفحه عایق","تخته عایق گرما و صدا برای دیوار و سقف.","Die Dämmplatten werden an die Wand geklebt.","صفحه‌های عایق به دیوار چسبانده می‌شوند."),
W("die Fensterlaibung","داخل قاب پنجره در دیوار","سطح داخلی دور پنجره که باید صاف و تمیز تمام شود.","Die Fensterlaibung wird morgen verputzt.","داخل قاب پنجره فردا گچ‌کاری می‌شود."),
W("die Fuge","درز و بند بین قطعه‌ها","شکاف باریک میان آجر، کاشی یا صفحه‌ها که با ملات پر می‌شود.","Die Fuge zwischen den Fliesen ist zu breit.","درز میان کاشی‌ها زیادی پهن است."),
W("der Gliedermaßstab","متر تاشو چوبی","متر مفصلی تاشویی که در جیب کارگر ساختمان همیشه هست.","Der Gliedermaßstab steckt in meiner Tasche.","متر تاشو در جیبم است."),
W("die Kabeltrommel","قرقره کابل برق کارگاه","کابل بلند برق که دور قرقره پیچیده و در کارگاه پهن می‌شود.","Roll die Kabeltrommel bitte ganz ab.","لطفاً قرقره کابل را کامل باز کن.")],
"quiz":[
["«آرماتور» کدام است؟",["die Armierung","die Fuge","der Betonmischer"],0,"Armierung میلگرد داخل بتن است."],
["Dämmplatte برای چیست؟",["عایق گرما و صدا","برش چوب","اندازه‌گیری"],0,"dämmen یعنی عایق کردن."],
["متر تاشو کدام است؟",["die Kabeltrommel","der Gliedermaßstab","die Fensterlaibung"],1,"Glieder یعنی مفصل‌ها؛ متر مفصلی تاشو."]]},

{"id":"l8","title":"واژه‌های تازه بانک و اداره","level":"B1 · منبع واژه: Lunes (CC0)",
"intro":"هشت واژه نزدیک به حسابداری از مسیر بانکی Lunes. صادقانه: برای حسابداری جزوه آزاد تخصصی پیدا نشد و مسیر حسابداری اصل خودمان می‌ماند؛ این‌ها واژه‌های بانکی و اداریِ نزدیک‌اند. واژه‌ها CC0 و مثال‌ها اصل این اپ است.",
"cards":[
W("der Dauerauftrag (جمع: Daueraufträge)","دستور پرداخت ثابت ماهانه","بانک هر ماه خودکار مبلغ ثابتی مثل اجاره را پرداخت می‌کند.","Die Miete läuft über einen Dauerauftrag.","اجاره با دستور پرداخت ثابت پرداخت می‌شود."),
W("die Gutschrift (جمع: Gutschriften)","واریز به حساب، بستانکار","پولی که به حسابت می‌نشیند.","Die Gutschrift ist heute angekommen.","واریز امروز به حساب نشست."),
W("die Kreditkarte (جمع: Kreditkarten)","کارت اعتباری","کارت پرداختی که مبلغش بعداً از حساب کم می‌شود.","Mit Kreditkarte können Sie hier auch zahlen.","اینجا با کارت اعتباری هم می‌توانید پرداخت کنید."),
W("die Lastschrift (جمع: Lastschriften)","برداشت مستقیم از حساب","شرکت با اجازه تو مبلغ را مستقیم از حسابت برمی‌دارد.","Die Stromrechnung wird per Lastschrift bezahlt.","قبض برق با برداشت مستقیم پرداخت می‌شود."),
W("die Fremdwährung (جمع: Fremdwährungen)","ارز خارجی","پول کشور دیگر، مثل دلار یا فرانک.","Die Bank tauscht auch Fremdwährung.","بانک ارز خارجی هم تبدیل می‌کند."),
W("die Bonitätsprüfung (جمع: Bonitätsprüfungen)","بررسی اعتبار مالی","بانک بررسی می‌کند مشتری توان بازپرداخت دارد یا نه.","Vor dem Kredit gibt es eine Bonitätsprüfung.","پیش از وام، بررسی اعتبار مالی انجام می‌شود."),
W("die Kontoführungsgebühr (جمع: Kontoführungsgebühren)","کارمزد نگهداری حساب","هزینه ماهانه‌ای که بانک برای حساب می‌گیرد.","Die Kontoführungsgebühr beträgt fünf Euro im Monat.","کارمزد حساب ماهی پنج یورو است."),
W("der Geldautomat (جمع: Geldautomaten)","خودپرداز","دستگاه گرفتن پول نقد با کارت.","Der Geldautomat steht vor der Filiale.","خودپرداز جلوی شعبه است.")],
"quiz":[
["اجاره ثابت ماهانه با چه پرداختی راحت است؟",["Dauerauftrag","Fremdwährung","Gutschrift"],0,"Dauerauftrag پرداخت ثابت خودکار است."],
["Gutschrift یعنی چه؟",["برداشت از حساب","واریز به حساب","کارمزد حساب"],1,"Gutschrift پولی است که به حسابت می‌نشیند."],
["Lastschrift یعنی چه؟",["برداشت مستقیم با اجازه تو","پول نقد","کارت اعتباری"],0,"شرکت مبلغ را مستقیم برمی‌دارد."]]},

{"id":"l9","title":"جمله‌های شروع کار تازه","level":"A1–A2 · موضوع از Berufs-ABC (CC BY-SA)",
"intro":"موضوع این بخش از جزوه «جمله‌های مهم برای شروع کار» در Berufs-ABC آمده است؛ منبع: Bertelsmann Stiftung، مجوز CC BY-SA 4.0. جمله‌ها و مثال‌های این بخش را با زبان خودمان نوشته‌ایم و متن جزوه کپی نشده است. این بخش و اقتباس‌هایش با همان مجوز اشتراک‌گذاری مشابه منتشر می‌شود.",
"cards":[
W("Ich bin heute den ersten Tag hier.","امروز اولین روز کاری من اینجاست.","جمله معرفی روز اول؛ بعدش اسمت را بگو و بپرس از کجا شروع کنی.","Guten Morgen, ich bin heute den ersten Tag hier. Wo fange ich an?","صبح بخیر، امروز اولین روزم اینجاست. از کجا شروع کنم؟"),
W("Ich freue mich auf die Zusammenarbeit.","از همکاری با شما خوشحالم.","جمله گرم و مؤدبانه برای معرفی به تیم تازه.","Ich freue mich auf die Zusammenarbeit mit dem Team.","از همکاری با تیم خوشحالم."),
W("Entschuldigung, ich bin neu hier. Könnte ich Sie etwas fragen?","ببخشید، من تازه آمده‌ام. می‌توانم چیزی بپرسم؟","Könnte ich …? درخواست را مؤدبانه می‌کند.","Entschuldigung, ich bin neu hier. Könnte ich Sie etwas fragen?","ببخشید، من تازه آمده‌ام. می‌توانم چیزی بپرسم؟"),
W("Könnten Sie das bitte wiederholen?","می‌شود لطفاً تکرار کنید؟","وقتی جمله‌ای را نشنیدی؛ خجالت ندارد، حرفه‌ای است.","Könnten Sie das bitte langsamer wiederholen?","می‌شود لطفاً آهسته‌تر تکرار کنید؟"),
W("Das habe ich nicht ganz verstanden.","کامل متوجه نشدم.","به جای سکوت، همین را بگو تا دوباره توضیح بدهند.","Das habe ich nicht ganz verstanden. Könnten Sie es erklären?","کامل متوجه نشدم. می‌شود توضیحش بدهید؟"),
W("Wer ist hier für … zuständig?","مسئول … اینجا کیست؟","zuständig یعنی مسئول و پاسخ‌گوی یک کار.","Wer ist hier für den Dienstplan zuständig?","مسئول برنامه شیفت اینجا کیست؟"),
W("Bis wann muss das fertig sein?","این تا کی باید تمام شود؟","برای روشن شدن مهلت کار؛ جوابش را یادداشت کن.","Bis wann muss der Bericht fertig sein?","گزارش تا کی باید تمام شود؟"),
W("Ich kann heute leider nicht kommen. Ich bin krank.","متأسفانه امروز نمی‌توانم بیایم. مریضم.","خبر بیماری را زود و روشن بده و درباره گواهی پزشک بپرس.","Ich bin krank und gehe heute zum Arzt.","مریضم و امروز پیش پزشک می‌روم.")],
"quiz":[
["روز اول کار کدام جمله درست است؟",["Ich bin heute den ersten Tag hier.","Ich war gestern hier.","Ich komme nie."],0,"یعنی امروز اولین روزم اینجاست."],
["«کامل متوجه نشدم» کدام است؟",["Das habe ich nicht ganz verstanden.","Das ist fertig.","Ich freue mich."],0,"verstanden یعنی فهمیده‌ام؛ با nicht یعنی نفهمیدم."],
["مسئول یک کار را با کدام کلمه می‌پرسی؟",["zuständig","fertig","krank"],0,"zuständig یعنی مسئول آن کار."]]},

{"id":"l10","title":"شغل را با جمله موصولی بگو","level":"B1–B2 · قالب از ZUM (CC BY-SA)",
"intro":"قالب این تمرین از ZUM Deutsch Lernen آمده است؛ تمرین‌های آنجا با مجوز CC BY-SA 4.0 منتشر شده‌اند. جمله‌های این بخش اصل این اپ‌اند: شغل را با جمله موصولی توضیح بده و حدس بزن. این بخش و اقتباس‌هایش با همان مجوز اشتراک‌گذاری مشابه منتشر می‌شود.",
"cards":[
W("Ein Elektriker ist eine Person, die Leitungen verlegt und Anlagen prüft.","برقکار کسی است که سیم‌کشی می‌کند و تأسیسات را بررسی می‌کند.","جمله موصولی با die چون Person مؤنث است؛ فعل جمله موصولی آخر می‌رود.","Die Kollegin, die die Anlage prüft, ist Elektrikerin.","همکاری که تأسیسات را بررسی می‌کند، برقکار است."),
W("Eine Pflegekraft ist eine Person, die kranke Menschen versorgt.","پرستار کسی است که از بیماران مراقبت می‌کند.","versorgen یعنی مراقبت و رسیدگی کردن.","Der Patient, den die Pflegekraft versorgt, schläft jetzt.","بیماری که پرستار از او مراقبت می‌کند، حالا خواب است."),
W("Ein Tischler ist eine Person, die Möbel aus Holz baut.","نجار کسی است که از چوب مبلمان می‌سازد.","در جمله موصولی فاعل همان شخص است، پس die می‌آید.","Der Tisch, den der Tischler gebaut hat, ist aus Eiche.","میزی که نجار ساخته، از چوب بلوط است."),
W("Eine Verkäuferin ist eine Person, die Kunden berät.","فروشنده کسی است که به مشتری‌ها مشاوره می‌دهد.","beraten یعنی راهنمایی و مشاوره دادن.","Die Kundin, die die Verkäuferin berät, sucht eine Jacke.","مشتری‌ای که فروشنده راهنمایی‌اش می‌کند، دنبال یک کاپشن است."),
W("Ein Fachinformatiker ist eine Person, die Systeme betreut und Fehler sucht.","متخصص فناوری اطلاعات کسی است که سیستم‌ها را نگه می‌دارد و خطا پیدا می‌کند.","betreuen یعنی پشتیبانی و نگهداری کردن.","Das System, das der Fachinformatiker betreut, läuft wieder.","سیستمی که متخصص فناوری اطلاعات نگهش می‌دارد، دوباره کار می‌کند."),
W("Eine Lagerfachkraft ist eine Person, die Waren annimmt, prüft und einlagert.","انباردار کسی است که کالا را تحویل می‌گیرد، بررسی و انبار می‌کند.","einlagern یعنی در انبار گذاشتن.","Die Ware, die die Lagerfachkraft prüft, ist vollständig.","کالایی که انباردار بررسی می‌کند، کامل است.")],
"quiz":[
["«کسی که از بیماران مراقبت می‌کند» کدام شغل است؟",["die Pflegekraft","der Tischler","die Verkäuferin"],0,"Pflege یعنی مراقبت و پرستاری."],
["در جمله «Die Person, ___ Möbel baut» جای خالی چیست؟",["der","die","das"],1,"Person مؤنث است، پس die می‌آید."],
["فعل جمله موصولی کجا می‌رود؟",["اول جمله","دومین جا","آخر جمله موصولی"],2,"در جمله موصولی فعل آخر می‌رود."]]}
]

html_block = """
<!-- licensed-sources-v1-html -->
<div id="batch3View" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="batch3Back" type="button">→ برگشت به تمرین‌ها</button>
<div class="lesson-head"><h2>بسته سوم: واژه‌های مجاز مشاغل</h2><div class="de" dir="ltr">Berufswortschatz · offene Quellen</div>
<p>ده بخش تازه از منابع آزاد و مجاز: واژه‌های واقعی هشت شغل از Lunes با مجوز CC0، جمله‌های شروع کار با موضوع Berufs-ABC و قالب جمله موصولی ZUM، هر دو CC BY-SA با ذکر منبع. معنی و مثال فارسی همه اصل همین اپ است و تصویر بیرونی استفاده نشده است.</p></div>
<section class="p0-card" aria-label="بسته سوم"><div id="batch3Body"></div></section>
</div></div>
<!-- /licensed-sources-v1-html -->
"""

js = """
<script>
/* ===== بسته سوم منابع مجاز (2026-12-30، موافقت محمدجواد) =====
   Lunes واژه CC0؛ Berufs-ABC و ZUM موضوع و قالب CC BY-SA با ذکر منبع؛
   معنی، مثال و تمرین اصل این اپ. بخش‌های l9 و l10 اقتباس CC BY-SA هستند. */
(function(){
"use strict";
var body=document.getElementById("batch3Body"); if(!body)return;
function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function fa(n){return typeof window.faNum==="function"?window.faNum(n):String(n);}
function mix(x){return typeof window.mixText==="function"?window.mixText(x):esc(x);}
function speakB(t,slow){if(!("speechSynthesis" in window))return;speechSynthesis.cancel();
 var u=new SpeechSynthesisUtterance(t);u.lang="de-DE";u.rate=slow?0.6:0.92;
 if(typeof pickGermanVoices==="function"){var p=pickGermanVoices();
  if(p&&(p.female||p.male))u.voice=p.female||p.male;}
 speechSynthesis.speak(u);}
function saved(de){return !!(window.state&&window.state.srs&&window.state.srs["batch3:"+de]);}
function saveW(de,faText){if(!(window.state&&window.state.srs))return;
 var id="batch3:"+de,r=window.state.srs[id]||{level:0,wrong:0};
 r.level=0;r.due=Date.now();r.story={de:de,fa:faText};window.state.srs[id]=r;
 if(typeof saveProgress==="function")saveProgress();
 if(typeof renderSrsStatus==="function")renderSrsStatus();}
var SECTIONS=__DATA__;
function renderHome(){
 body.innerHTML="<p class='mini'>"+fa(SECTIONS.length)+" بخش تازه؛ هر بخش کارت، شنیدن عادی و آهسته، ذخیره در جعبه مرور و تمرین فوری دارد.</p>"+
 "<div class='hub-list'>"+SECTIONS.map(function(s,i){
  return "<button class='hub-item' data-b3sec='"+i+"'><b>"+esc(s.title)+"</b><span>"+esc(s.level)+" · "+fa(s.cards.length)+" کارت · "+fa(s.quiz.length)+" تمرین</span></button>";}).join("")+"</div>";
 body.querySelectorAll("[data-b3sec]").forEach(function(b){b.onclick=function(){renderSection(SECTIONS[+b.getAttribute("data-b3sec")]);};});
}
function renderSection(sec){
 body.innerHTML="<button class='back-btn' id='batch3Home'>→ همه بخش‌ها</button>"+
 "<h3>"+esc(sec.title)+" <small>"+esc(sec.level)+"</small></h3><p>"+esc(sec.intro)+"</p>"+
 sec.cards.map(function(c,i){return "<div class='phrase-card' style='padding:14px;margin:10px 0'>"+
  "<div dir='ltr' style='text-align:left;font-weight:900;font-size:1.05rem'>"+esc(c[0])+"</div>"+
  "<div>"+esc(c[1])+"</div>"+(c[2]?"<p class='mini' style='white-space:pre-line'>"+esc(c[2])+"</p>":"")+
  (c[3]?"<div dir='ltr' style='text-align:left'>"+esc(c[3])+"</div><div class='mini'>"+esc(c[4]||"")+"</div>":"")+
  "<div class='row'><button class='chip' data-b3speak='"+i+"'>🔊 گوش کن</button>"+
  "<button class='chip' data-b3slow='"+i+"'>🐢 آهسته</button>"+
  "<button class='chip' data-b3save='"+i+"'>"+(saved(c[0])?"✓ در مرور":"＋ ذخیره در مرور")+"</button></div></div>";}).join("")+
 "<h4>تمرین فوری</h4>"+sec.quiz.map(function(q,qi){
  return "<div class='phrase-card qz-card'><div class='qz-q'><span class='qz-num'>"+fa(qi+1)+"</span><b class='qz-qtext'>"+mix(q[0])+"</b></div><div class='qz-opts'>"+
  q[1].map(function(opt,oi){return "<button type='button' class='qz-opt' dir='auto' data-b3q='"+qi+"' data-b3o='"+oi+"'>"+mix(opt)+"</button>";}).join("")+
  "</div><p class='mini qz-feed' id='b3Feed"+qi+"'></p></div>";}).join("");
 document.getElementById("batch3Home").onclick=function(){renderHome();window.scrollTo({top:0,behavior:"instant"});};
 body.querySelectorAll("[data-b3speak]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-b3speak")];speakB(c[3]||c[0],false);};});
 body.querySelectorAll("[data-b3slow]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-b3slow")];speakB(c[3]||c[0],true);};});
 body.querySelectorAll("[data-b3save]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-b3save")];saveW(c[0],c[1]);b.textContent="✓ در مرور";};});
 body.querySelectorAll("[data-b3q]").forEach(function(b){b.onclick=function(){
  var qi=+b.getAttribute("data-b3q"),oi=+b.getAttribute("data-b3o"),q=sec.quiz[qi];
  var feed=document.getElementById("b3Feed"+qi);
  if(oi===q[2]){feed.textContent="✓ درست است. "+q[3];
   if(window.state){window.state.xp=(window.state.xp||0)+2;if(typeof saveProgress==="function")saveProgress();}}
  else feed.textContent="✗ نه؛ دوباره فکر کن. "+q[3];};});
 window.scrollTo({top:0,behavior:"instant"});
}
function openBatch3(){if(typeof showOnly==="function")showOnly("batch3View");renderHome();window.scrollTo({top:0,behavior:"instant"});}
window.openBatch3=openBatch3;
var back=document.getElementById("batch3Back");
if(back)back.onclick=function(){showOnly("practiceView");};
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!document.getElementById("batch3Hub")){
 var b=document.createElement("button");b.className="hub-item";b.id="batch3Hub";b.type="button";
 b.innerHTML="<b>بسته سوم: واژه‌های مجاز مشاغل</b><span>واژه واقعی هشت شغل از منابع آزاد، جمله‌های شروع کار و شغل با جمله موصولی</span>";
 b.onclick=openBatch3;hub.insertBefore(b,hub.firstChild);
}
})();
</script>
"""
js = js.replace("__DATA__", json.dumps(SECTIONS, ensure_ascii=False))

anchor = "<!-- /queue-49-63-v1-html -->"
assert anchor in s
s = s.replace(anchor, anchor + html_block, 1)
assert "</body>" in s
s = s.replace("</body>", js + "\n</body>", 1)

# صفحه منابع و مجوزها: ثبت منابع مجاز
old_lic = '"<h4>آزمون‌ها</h4>'
new_lic = ('"<h4>منابع آزاد واژه و قالب تمرین</h4><ul>"'
 '+"<li><b>Lunes</b> (lunes.app) — واژه‌های شغلی بسته سوم از فهرست آزاد Lunes با مجوز <b>CC0 1.0</b> آمده‌اند؛ معنی فارسی، مثال و تمرین اصل همین اپ است و تصویر بیرونی استفاده نشده است.</li>"'
 '+"<li><b>Berufs-ABC</b> (Bertelsmann Stiftung) — موضوع بخش «جمله‌های شروع کار تازه» از جزوه جمله‌های شروع کار با مجوز <b>CC BY-SA 4.0</b> گرفته شده است؛ متن جزوه کپی نشده و آن بخش و اقتباس‌هایش با همان مجوز اشتراک‌گذاری مشابه منتشر می‌شود.</li>"'
 '+"<li><b>ZUM Deutsch Lernen</b> — قالب بخش «شغل را با جمله موصولی بگو» از تمرین‌های آن با مجوز <b>CC BY-SA 4.0</b> گرفته شده است؛ جمله‌ها اصل همین اپ‌اند و آن بخش و اقتباس‌هایش با همان مجوز اشتراک‌گذاری مشابه منتشر می‌شود.</li></ul>"'
 '+"<p>منابع رایگان اما غیرقابل استفاده در اپ پولی، مثل vhs-Lernportal و Goethe و Deutsche Welle و IQ، وارد محتوا نشده‌اند و فقط برای ترتیب موضوع‌ها مرجع بوده‌اند. مسیرهای راه‌آهن، طلا و جواهر و حسابداری محتوای اصل همین اپ‌اند.</p>"\n'
 '+"<h4>آزمون‌ها</h4>')
assert old_lic in s
s = s.replace(old_lic, new_lic, 1)

# ثبت صفحه تازه در فهرست نمایش
old_views = '"batch2View","roadmapView"'
assert old_views in s
s = s.replace(old_views, '"batch2View","batch3View","roadmapView"', 1)
old_nav = 'batch2View:"navPractice",roadmapView'
assert old_nav in s
s = s.replace(old_nav, 'batch2View:"navPractice",batch3View:"navPractice",roadmapView', 1)

# کارت چه تازه است: بسته سوم اول، فهرست چهار مورد می‌ماند
old_change = "<li><span class=\"af-dot\"></span><span><b>بسته دوم</b> در تمرین‌ها: پانزده بخش تازه از رابط دوتایی تا برگه جیب گرامر.</span></li>"
new_change = "<li><span class=\"af-dot\"></span><span><b>بسته سوم</b> در تمرین‌ها: واژه‌های مجاز هشت شغل از منابع آزاد، جمله‌های شروع کار و شغل با جمله موصولی.</span></li>\n    " + old_change
if old_change in s:
    s = s.replace(old_change, new_change, 1)
    # drop last item to keep four
    import re
    items = re.findall(r"\n    <li><span class=\"af-dot\"></span><span>.*?</span></li>", s)
    # remove the 5th occurrence overall in that list region: find after new_change
    pos = s.index(new_change)
    tail = s[pos:]
    found = list(re.finditer(r"\n    <li><span class=\"af-dot\"></span><span>.*?</span></li>", tail))
    if len(found) >= 4:
        m = found[3]
        s = s[:pos] + tail[:m.start()] + tail[m.end():]

p.write_text(s, encoding="utf-8")
print("sections", len(SECTIONS), "cards", sum(len(x["cards"]) for x in SECTIONS),
      "quiz", sum(len(x["quiz"]) for x in SECTIONS), "bytes", len(s.encode()))
