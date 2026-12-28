# -*- coding: utf-8 -*-
"""افزودن دو مسیر شغلی تازه: برق و الکترونیک + انبار و لجستیک.
محتوا کاملاً اصل است؛ از منابع مرجع (Wirtschaft integriert CC0 و Berufs-ABC)
فقط حوزهٔ موضوعی گرفته شده، هیچ واژه‌نامه/متن/ترتیب کپی نشده است."""
import json, io, sys

# هر واژه: (آلمانی با آرتیکل، معنی فارسی)
ELEKTRO_WORDS = [
("der Strom","برق/جریان برق"),("die Spannung","ولتاژ"),("das Kabel","کابل"),
("die Leitung","سیم/خط برق"),("der Schalter","کلید برق"),("die Steckdose","پریز"),
("der Stecker","دوشاخه"),("die Sicherung","فیوز"),("der Sicherungskasten","جعبه فیوز"),
("die Lampe","چراغ"),("die Glühbirne","لامپ"),("der Elektriker / die Elektrikerin","برق‌کار"),
("das Werkzeug","ابزار"),("der Schraubenzieher","پیچ‌گوشتی"),("die Zange","انبردست"),
("das Messgerät","دستگاه اندازه‌گیری"),("der Spannungsprüfer","فازمتر/تستر ولتاژ"),
("die Batterie","باتری"),("der Akku","باتری قابل شارژ"),("das Ladegerät","شارژر"),
("der Motor","موتور"),("der Generator","ژنراتور"),("die Solaranlage","سیستم خورشیدی"),
("das Solarpanel","پنل خورشیدی"),("der Wechselrichter","اینورتر"),("die Erdung","ارت/زمین‌کردن"),
("der Schutzleiter","سیم ارت"),("die Isolierung","عایق"),("der Kurzschluss","اتصال کوتاه"),
("der Fehler","خرابی/خطا"),("die Störung","اختلال/خرابی"),("die Reparatur","تعمیر"),
("die Installation","نصب"),("die Wartung","سرویس و نگهداری"),("die Prüfung","بازرسی/تست"),
("die Sicherheit","ایمنی"),("die Schutzbrille","عینک ایمنی"),("die Handschuhe","دستکش‌ها"),
("der Helm","کلاه ایمنی"),("die Warnung","هشدار"),("die Gefahr","خطر"),
("der Schaltplan","نقشه مدار"),("die Zeichnung","نقاشی فنی/نقشه"),("das Bauteil","قطعه"),
("der Widerstand","مقاومت"),("der Kondensator","خازن"),("die Platine","برد الکترونیکی"),
("der Sensor","حسگر"),("die Steuerung","کنترل/فرمان"),("das Relais","رله"),
("die Klemme","ترمینال"),("die Schraube","پیچ"),("der Draht","سیم مفتولی"),
("die Verbindung","اتصال"),("der Anschluss","اتصال/ترمینال ورودی"),("die Leistung","توان/قدرت"),
("die Energie","انرژی"),("der Verbrauch","مصرف"),("die Rechnung","صورتحساب"),
("der Zähler","کنتور"),("die Anlage","تأسیسات/سیستم"),("der Betrieb","بهره‌برداری/کارخانه"),
]
LOGISTIK_WORDS = [
("das Lager","انبار"),("die Lagerhalle","سالن انبار"),("das Regal","قفسه"),
("die Palette","پالت"),("der Gabelstapler","لیفتراک"),("der Hubwagen","جک پالت"),
("die Ware","کالا"),("das Paket","بسته"),("der Karton","کارتن"),
("die Kiste","جعبه"),("der Lieferschein","بارنامه/برگ تحویل"),("die Lieferung","تحویل/محموله"),
("der Versand","ارسال"),("die Bestellung","سفارش"),("der Auftrag","سفارش کاری/مأموریت"),
("der Kunde / die Kundin","مشتری"),("die Adresse","نشانی"),("der Fahrer / die Fahrerin","راننده"),
("der Lkw","کامیون"),("die Rampe","سکوی بارگیری"),("die Verladung","بارگیری"),
("die Entladung","تخلیه بار"),("das Gewicht","وزن"),("die Waage","ترازو"),
("der Barcode","بارکد"),("das Etikett","برچسب"),("der Scanner","اسکنر"),
("das System","سیستم"),("die Liste","فهرست"),("der Bestand","موجودی"),
("die Inventur","انبارگردانی"),("der Lagerplatz","جای نگهداری در انبار"),("die Kommissionierung","جمع‌آوری سفارش"),
("die Verpackung","بسته‌بندی"),("das Klebeband","چسب نواری"),("die Folie","پلاستیک/سلفون"),
("der Schaden","آسیب/خسارت"),("die Reklamation","شکایت/اعتراض مشتری"),("die Rücksendung","مرجوعی"),
("die Schicht","شیفت"),("die Pause","استراحت"),("der Schichtleiter / die Schichtleiterin","سرشیفت"),
("die Sicherheit","ایمنی"),("die Warnweste","جلیقه شب‌رنگ"),("die Sicherheitsschuhe","کفش ایمنی"),
("der Helm","کلاه ایمنی"),("die Handschuhe","دستکش‌ها"),("der Notausgang","خروجی اضطراری"),
("die Gefahr","خطر"),("der Unfall","حادثه"),("die Vorschrift","مقررات/دستورالعمل"),
("die Route","مسیر"),("der Termin","موعد/قرار"),("die Verspätung","تأخیر"),
("die Grenze","مرز"),("der Zoll","گمرک"),("das Dokument","سند/مدرک"),
("die Unterschrift","امضا"),("die Kontrolle","کنترل/بازرسی"),("die Qualität","کیفیت"),
("die Menge","مقدار/تعداد"),("der Container","کانتینر"),
]

ELEKTRO_SENT = [
("Der Strom ist ausgefallen.","برق قطع شده است."),
("Bitte schalten Sie die Sicherung aus.","لطفاً فیوز را قطع کنید."),
("Ich prüfe die Spannung mit dem Messgerät.","ولتاژ را با دستگاه اندازه‌گیری بررسی می‌کنم."),
("Das Kabel ist beschädigt.","کابل آسیب دیده است."),
("Wir installieren eine neue Lampe.","یک چراغ تازه نصب می‌کنیم."),
("Die Steckdose funktioniert nicht.","پریز کار نمی‌کند."),
("Vorsicht, die Leitung steht unter Spannung!","مراقب باشید، سیم برق‌دار است!"),
("Ich brauche einen Schraubenzieher und eine Zange.","پیچ‌گوشتی و انبردست لازم دارم."),
("Der Motor läuft wieder.","موتور دوباره کار می‌کند."),
("Die Batterie ist leer.","باتری خالی است."),
("Wir warten die Anlage einmal im Jahr.","سیستم را سالی یک بار سرویس می‌کنیم."),
("Der Fehler liegt im Sicherungskasten.","خرابی در جعبه فیوز است."),
("Tragen Sie bitte eine Schutzbrille.","لطفاً عینک ایمنی بزنید."),
("Die Solaranlage produziert Strom.","سیستم خورشیدی برق تولید می‌کند."),
("Ich lese den Schaltplan.","نقشه مدار را می‌خوانم."),
("Der Zähler zeigt den Verbrauch.","کنتور مصرف را نشان می‌دهد."),
("Bitte ziehen Sie den Stecker heraus.","لطفاً دوشاخه را بکشید."),
("Die Erdung ist wichtig für die Sicherheit.","ارت برای ایمنی مهم است."),
("Wir reparieren die Steuerung.","سیستم کنترل را تعمیر می‌کنیم."),
("Der Sensor ist defekt.","حسگر خراب است."),
("Haben Sie die Prüfung schon gemacht?","بازرسی را انجام داده‌اید؟"),
("Die Isolierung ist alt und brüchig.","عایق قدیمی و شکننده است."),
("Ein Kurzschluss kann gefährlich sein.","اتصال کوتاه می‌تواند خطرناک باشد."),
("Ich messe den Widerstand.","مقاومت را اندازه می‌گیرم."),
("Die Rechnung für den Strom ist hoch.","صورتحساب برق بالاست."),
("Wir schließen das Kabel an die Klemme an.","کابل را به ترمینال وصل می‌کنیم."),
("Der Akku lädt langsam.","باتری آرام شارژ می‌شود."),
("Nach der Reparatur prüfen wir alles noch einmal.","بعد از تعمیر همه‌چیز را دوباره بررسی می‌کنیم."),
]
LOGISTIK_SENT = [
("Die Ware steht im Lager.","کالا در انبار است."),
("Bitte scannen Sie den Barcode.","لطفاً بارکد را اسکن کنید."),
("Der Gabelstapler bringt die Palette zur Rampe.","لیفتراک پالت را به سکو می‌برد."),
("Die Lieferung kommt um zehn Uhr.","محموله ساعت ده می‌رسد."),
("Ich prüfe den Lieferschein.","بارنامه را بررسی می‌کنم."),
("Das Paket ist schwer.","بسته سنگین است."),
("Wir packen die Bestellung in einen Karton.","سفارش را در کارتن می‌گذاریم."),
("Der Kunde wartet auf die Ware.","مشتری منتظر کالاست."),
("Die Adresse ist falsch.","نشانی اشتباه است."),
("Bitte unterschreiben Sie hier.","لطفاً اینجا امضا کنید."),
("Die Schicht beginnt um sechs Uhr.","شیفت ساعت شش شروع می‌شود."),
("Tragen Sie eine Warnweste und Sicherheitsschuhe.","جلیقه شب‌رنگ و کفش ایمنی بپوشید."),
("Der Bestand ist zu niedrig.","موجودی خیلی کم است."),
("Wir machen nächste Woche Inventur.","هفته آینده انبارگردانی می‌کنیم."),
("Das Etikett fehlt auf dem Karton.","برچسب روی کارتن نیست."),
("Der Fahrer hat Verspätung.","راننده تأخیر دارد."),
("Die Rücksendung geht zurück ins Lager.","مرجوعی به انبار برمی‌گردد."),
("Ich stelle die Kiste ins Regal.","جعبه را در قفسه می‌گذارم."),
("Die Menge stimmt nicht.","تعداد درست نیست."),
("Vorsicht, der Hubwagen ist schwer beladen.","مراقب باشید، جک پالت سنگین بار شده است."),
("Wir kontrollieren die Qualität der Ware.","کیفیت کالا را کنترل می‌کنیم."),
("Der Container steht am Zoll.","کانتینر در گمرک است."),
("Die Verpackung ist beschädigt.","بسته‌بندی آسیب دیده است."),
("Bitte bringen Sie die Palette zum Lagerplatz.","لطفاً پالت را به جای نگهداری ببرید."),
("Die Route ist heute lang.","مسیر امروز طولانی است."),
("Nach der Pause laden wir den Lkw.","بعد از استراحت کامیون را بار می‌زنیم."),
("Der Schichtleiter prüft die Liste.","سرشیفت فهرست را بررسی می‌کند."),
("Bei einem Unfall rufen wir sofort Hilfe.","در صورت حادثه فوراً کمک خبر می‌کنیم."),
]

ELEKTRO_DIALOG = [
["مشتری","Guten Tag, bei uns ist der Strom ausgefallen.","سلام، برق ما قطع شده است."],
["برق‌کار","Guten Tag. Haben Sie die Sicherung schon geprüft?","سلام. فیوز را بررسی کرده‌اید؟"],
["مشتری","Ja, aber sie springt immer wieder heraus.","بله، ولی مدام می‌پرد."],
["برق‌کار","Dann gibt es wahrscheinlich einen Fehler in der Leitung. Ich schaue mir das an.","پس احتمالاً در سیم‌کشی خرابی هست. نگاهش می‌کنم."],
["مشتری","Ist das gefährlich?","خطرناک است؟"],
["برق‌کار","Bitte fassen Sie nichts an. Ich schalte zuerst den Strom ab und messe dann die Spannung.","لطفاً به چیزی دست نزنید. اول برق را قطع می‌کنم و بعد ولتاژ را اندازه می‌گیرم."],
["مشتری","Gut, ich warte hier.","خوب، اینجا منتظر می‌مانم."],
["برق‌کار","Ich habe den Fehler gefunden: Ein Kabel ist beschädigt. Ich tausche es aus.","خرابی را پیدا کردم: یک کابل آسیب دیده است. عوضش می‌کنم."],
["مشتری","Wie lange dauert die Reparatur?","تعمیر چقدر طول می‌کشد؟"],
["برق‌کار","Ungefähr eine Stunde. Danach prüfen wir alles zusammen.","حدود یک ساعت. بعدش همه‌چیز را با هم بررسی می‌کنیم."],
]
LOGISTIK_DIALOG = [
["سرشیفت","Guten Morgen. Die Lieferung für Kunde Berger ist da.","صبح بخیر. محموله مشتری برگر رسیده است."],
["کارگر انبار","Gut. Ich prüfe zuerst den Lieferschein und die Menge.","خوب. اول بارنامه و تعداد را بررسی می‌کنم."],
["سرشیفت","Achtung, ein Karton ist beschädigt.","توجه، یک کارتن آسیب دیده است."],
["کارگر انبار","Ich mache ein Foto und schreibe den Schaden auf.","عکس می‌گیرم و آسیب را یادداشت می‌کنم."],
["سرشیفت","Dann scannen Sie alle Pakete und bringen die Palette ins Regal.","بعد همه بسته‌ها را اسکن کنید و پالت را به قفسه ببرید."],
["کارگر انبار","Mit dem Gabelstapler oder mit dem Hubwagen?","با لیفتراک یا جک پالت؟"],
["سرشیفت","Mit dem Hubwagen, die Palette ist nicht schwer. Tragen Sie Ihre Warnweste.","با جک پالت، پالت سنگین نیست. جلیقه‌تان را بپوشید."],
["کارگر انبار","Alles klar. Der Versand um vierzehn Uhr ist dann fertig.","حتماً. ارسال ساعت چهارده آن‌وقت آماده است."],
["سرشیفت","Genau. Und bitte die Liste unterschreiben.","دقیقاً. و لطفاً فهرست را امضا کنید."],
["کارگر انبار","Mache ich. Nach der Pause kontrolliere ich noch den Bestand.","انجام می‌دهم. بعد از استراحت موجودی را هم کنترل می‌کنم."],
]

def make_exercises(words, cloze):
    """۲۴ تمرین: ۱۲ معنی، ۶ آرتیکل، ۶ جمله کامل‌کردنی دست‌نویس.
    گزینه‌ها از همان خانواده واژه‌ها؛ جای پاسخ چرخشی و متعادل."""
    ex = []
    meanings = [w[1] for w in words]
    picked = [0,3,5,8,11,14,17,20,24,28,33,40]
    for n,i in enumerate(picked):
        de, fa = words[i]
        bare = de.split(" / ")[0]
        distract = [meanings[(i+7) % len(words)], meanings[(i+19) % len(words)]]
        pos = n % 3
        opts = distract[:]; opts.insert(pos, fa)
        ex.append(["«%s» یعنی چه؟" % bare, opts, pos, "%s یعنی %s." % (bare, fa)])
    art_picked = [1,6,12,21,30,45]
    for n,i in enumerate(art_picked):
        de, fa = words[i]
        parts = de.split(" / ")[0].split(" ",1)
        art, noun = parts[0], parts[1]
        opts_all = ["der","die","das"]
        pos = opts_all.index(art)
        ex.append(["آرتیکل درست «%s» (%s) کدام است؟" % (noun, fa), opts_all, pos,
                   "%s %s یعنی %s." % (art, noun, fa)])
    for q, opts, pos, why in cloze:
        ex.append([q, opts, pos, why])
    assert len(ex) == 24, len(ex)
    return ex

ELEKTRO_CLOZE = [
("«برق قطع شده است» به آلمانی؟",["Der Strom ist ausgefallen.","Der Strom ist voll.","Der Strom ist langsam."],0,"ausfallen یعنی قطع شدن (برق/سیستم)."),
("قبل از تعمیر، برق‌کار اول چه می‌کند؟",["Er schaltet den Strom ab.","Er trinkt Kaffee.","Er öffnet das Fenster."],0,"ایمنی اول: قطع برق، بعد اندازه‌گیری."),
("«فیوز می‌پرد» یعنی؟",["Die Sicherung springt heraus.","Die Sicherung singt.","Die Sicherung schläft."],0,"springt heraus یعنی فیوز قطع می‌کند/می‌پرد."),
("کدام جمله مؤدبانه و درست است؟",["Bitte fassen Sie nichts an.","Fassen Sie alles an!","Sie nichts fassen bitte."],0,"در خطر برق: به چیزی دست نزنید."),
("«کابل آسیب دیده است»؟",["Das Kabel ist beschädigt.","Das Kabel ist lecker.","Das Kabel ist müde."],0,"beschädigt یعنی آسیب‌دیده."),
("بعد از تعمیر چه کار می‌کنیم؟",["Wir prüfen alles noch einmal.","Wir vergessen alles.","Wir verkaufen das Werkzeug."],0,"بررسی نهایی بعد از تعمیر واجب است."),
]
LOGISTIK_CLOZE = [
("«محموله ساعت ده می‌رسد»؟",["Die Lieferung kommt um zehn Uhr.","Die Lieferung schläft um zehn.","Die Lieferung ist zehn Jahre alt."],0,"die Lieferung یعنی محموله/تحویل."),
("کارتن آسیب دیده؛ اول چه می‌کنی؟",["Foto machen und Schaden aufschreiben","Karton wegwerfen","Nichts sagen"],0,"ثبت آسیب قبل از تحویل، حق مشتری را حفظ می‌کند."),
("«لطفاً اینجا امضا کنید»؟",["Bitte unterschreiben Sie hier.","Bitte schlafen Sie hier.","Bitte kochen Sie hier."],0,"unterschreiben یعنی امضا کردن."),
("در انبار چه می‌پوشی؟",["Warnweste und Sicherheitsschuhe","Badeanzug","Schlafanzug"],0,"جلیقه شب‌رنگ و کفش ایمنی در انبار اجباری است."),
("«موجودی خیلی کم است»؟",["Der Bestand ist zu niedrig.","Der Bestand ist zu laut.","Der Bestand ist zu süß."],0,"der Bestand یعنی موجودی انبار."),
("بعد از اسکن بسته‌ها چه می‌شود؟",["Die Palette kommt ins Regal.","Die Palette geht ins Kino.","Die Palette wird gekocht."],0,"پالت بعد از اسکن به قفسه/جای نگهداری می‌رود."),
]

ELEKTRO_TRACK = ["elektro","برق و الکترونیک","Elektrotechnik",
 "برق‌کار و تکنسین الکترونیک در آلمان تقاضای بالا دارد؛ کار با برق فقط با آموزش رسمی، مدرک و رعایت مقررات ایمنی مجاز است. این مسیر زبانِ کارگاه و مشتری را یاد می‌دهد: ابزار، عیب‌یابی، ایمنی و توضیح تعمیر. جای آموزش فنی و مجوز کار را نمی‌گیرد.",
 ["%s — %s" % w for w in ELEKTRO_WORDS],
 [list(s) for s in ELEKTRO_SENT],
 make_exercises(ELEKTRO_WORDS, ELEKTRO_CLOZE),
 "A1: ابزار و قطعی برق → A2: عیب‌یابی و توضیح به مشتری → B1: نصب، سرویس و گزارش کار → B2: نقشه، مقررات ایمنی و مذاکره فنی.",
 ELEKTRO_DIALOG]
LOGISTIK_TRACK = ["logistik","انبار و لجستیک","Lager und Logistik",
 "انبار و لجستیک یکی از پرتقاضاترین ورودی‌های بازار کار آلمان است؛ از کارگر انبار تا سرشیفت. این مسیر زبانِ شیفت را یاد می‌دهد: تحویل و ارسال، اسکن و موجودی، ایمنی و ارتباط با سرشیفت و راننده. کار با لیفتراک نیازمند گواهی جداگانه است.",
 ["%s — %s" % w for w in LOGISTIK_WORDS],
 [list(s) for s in LOGISTIK_SENT],
 make_exercises(LOGISTIK_WORDS, LOGISTIK_CLOZE),
 "A1: کالا، بسته و قفسه → A2: تحویل، اسکن و شیفت → B1: موجودی، مرجوعی و شکایت مشتری → B2: برنامه‌ریزی مسیر، گمرک و مدیریت شیفت.",
 LOGISTIK_DIALOG]

# ---------- داستان‌های شاخه‌ای (قالب مثل بقیه: nodes با سه پایان) ----------
ELEKTRO_STORY = {
"label":"برق و الکترونیک","de":"Elektro",
"gloss":{"Strom":["der Strom","برق"],"Sicherung":["die Sicherung","فیوز"],
"Kundin":["die Kundin","مشتری (زن)"],"prüfen":["prüfen","بررسی کردن"],
"Kabel":["das Kabel","کابل"],"kaputt":["kaputt","خراب"],"Gefahr":["die Gefahr","خطر"],
"Messgerät":["das Messgerät","دستگاه اندازه‌گیری"],"ruhig":["ruhig","آرام"],
"Reparatur":["die Reparatur","تعمیر"],"dankt":["danken","تشکر کردن"],
"sicher":["sicher","امن"],"schnell":["schnell","سریع"]},
"nodes":{
"start":["برق قطع است","Der Strom ist weg","Eine [[Kundin]] ruft dich an: „Bei uns ist der [[Strom]] weg, und die [[Sicherung]] springt immer wieder heraus.“ Du fährst zu ihrer Wohnung.","مشتری زنگ می‌زند: «برق ما قطع است و فیوز مدام می‌پرد.» به خانه‌اش می‌روی.",
 [["„Ich prüfe zuerst alles in Ruhe.“","اول همه‌چیز را آرام بررسی کن","pruefen"],["„Schalten Sie die Sicherung einfach wieder ein.“","بگو فیوز را دوباره وصل کند","einschalten"]]],
"pruefen":["کابل خراب","Das kaputte Kabel","Du schaltest den [[Strom]] ab und misst mit dem [[Messgerät]]. Ein [[Kabel]] ist [[kaputt]]. Die Kundin fragt: „Geht die [[Reparatur]] [[schnell]]?“","برق را قطع می‌کنی و با دستگاه اندازه می‌گیری. یک کابل خراب است. مشتری می‌پرسد: «تعمیر سریع می‌شود؟»",
 [["Ehrlich sagen: eine Stunde, aber sicher.","صادقانه بگو: یک ساعت، ولی امن","ehrlich"],["Nur schnell flicken und gehen.","فقط سریع وصله کن و برو","halb"]]],
"einschalten":["دوباره پرید","Wieder heraus","Die Kundin schaltet die [[Sicherung]] ein. Es knallt kurz, und der [[Strom]] ist wieder weg. Sie hat Angst. Das war eine [[Gefahr]].","مشتری فیوز را وصل می‌کند. صدای کوتاهی می‌آید و برق دوباره قطع می‌شود. می‌ترسد. این خطر بود.",
 [["Jetzt richtig prüfen, Strom abschalten.","حالا درست بررسی کن، برق را قطع کن","pruefen"]]],
"halb":["دوباره قطع","Wieder weg","Am Abend ruft die [[Kundin]] wieder an: „Der [[Strom]] ist wieder weg!“ Die schnelle Arbeit war nicht gut. Jetzt musst du richtig reparieren.","شب مشتری دوباره زنگ می‌زند: «برق دوباره قطع است!» کار سریع خوب نبود. حالا باید درست تعمیر کنی.",
 [["Richtig reparieren und alles prüfen.","درست تعمیر کن و همه را بررسی کن","ehrlich"]]],
"ehrlich":["برنامه روشن","Ein klarer Plan","Du sagst [[ruhig]]: „Ich tausche das [[kaputt|kaputte]] [[Kabel]]. Das dauert eine Stunde, dann ist alles [[sicher]].“ Die Kundin nickt: „Gut, Sicherheit ist wichtig.“","آرام می‌گویی: «کابل خراب را عوض می‌کنم. یک ساعت طول می‌کشد، بعد همه‌چیز امن است.» مشتری سر تکان می‌دهد: «خوب، ایمنی مهم است.»",
 [["Kabel tauschen und am Ende alles messen.","کابل را عوض کن و در پایان همه را اندازه بگیر","good"],["Kabel tauschen, aber nicht messen.","کابل را عوض کن ولی اندازه نگیر","ok"],["Sagen: „Das wird schon gehen.“","بگو: «درست می‌شود»","learn"]]],
"good":["پایان خوب","Ein gutes Ende","Nach einer Stunde läuft alles. Du hast mit dem [[Messgerät]] geprüft: Die Wohnung ist [[sicher]]. Die Kundin [[dankt]] dir: „Endlich wieder Licht!“","بعد از یک ساعت همه‌چیز کار می‌کند. با دستگاه بررسی کرده‌ای: خانه امن است. مشتری تشکر می‌کند: «بالاخره دوباره نور!»",[],"good"],
"ok":["پایان آرام","Ein ruhiges Ende","Das Licht geht wieder, aber ohne Messung bist du nicht ganz [[sicher]]. Die Kundin ist froh, du fährst mit einem schlechten Gefühl nach Hause.","چراغ دوباره روشن می‌شود، ولی بدون اندازه‌گیری کاملاً مطمئن نیستی. مشتری خوشحال است، تو با حس بد به خانه می‌روی.",[],"ok"],
"learn":["پایان آموزشی","Ein lehrreiches Ende","In der Nacht springt die [[Sicherung]] wieder heraus. Die Kundin ist wütend. Du lernst: Bei [[Strom]] helfen [[prüfen]], [[ruhig]] arbeiten und [[sicher]] messen mehr als [[schnell]] sein.","شب فیوز دوباره می‌پرد. مشتری عصبانی است. یاد می‌گیری: در برق، بررسی کردن، آرام کار کردن و اندازه‌گیری امن بیشتر از سریع بودن کمک می‌کند.",[],"learn"]},
"quiz":[
 ["Warum springt die Sicherung heraus?","چرا فیوز می‌پرد؟",["Ein Kabel ist kaputt.","Die Wohnung ist zu groß.","Es regnet."],0],
 ["Was machst du zuerst?","اول چه می‌کنی؟",["Strom abschalten und messen","Sicherung wieder einschalten","Kaffee trinken"],0],
 ["Was ist am wichtigsten?","مهم‌ترین چیز چیست؟",["Sicherheit und Prüfung","Schnell gehen","Laut sprechen"],0]]}

LOGISTIK_STORY = {
"label":"انبار و لجستیک","de":"Logistik",
"gloss":{"Lager":["das Lager","انبار"],"Lieferung":["die Lieferung","محموله"],
"Karton":["der Karton","کارتن"],"beschädigt":["beschädigt","آسیب‌دیده"],
"prüfen":["prüfen","بررسی کردن"],"Liste":["die Liste","فهرست"],
"Schaden":["der Schaden","آسیب"],"ruhig":["ruhig","آرام"],
"Palette":["die Palette","پالت"],"Regal":["das Regal","قفسه"],
"Versand":["der Versand","ارسال"],"fertig":["fertig","آماده"],
"schnell":["schnell","سریع"],"ehrlich":["ehrlich","صادقانه"]},
"nodes":{
"start":["محموله رسیده","Die Lieferung ist da","Du arbeitest im [[Lager]]. Die [[Lieferung]] ist da, aber ein [[Karton]] ist [[beschädigt]]. Der Fahrer hat es eilig.","در انبار کار می‌کنی. محموله رسیده، ولی یک کارتن آسیب دیده است. راننده عجله دارد.",
 [["Karton und Liste zuerst prüfen.","اول کارتن و فهرست را بررسی کن","pruefen"],["Schnell unterschreiben, Fahrer wartet.","سریع امضا کن، راننده منتظر است","unterschreiben"]]],
"pruefen":["آسیب روشن","Der Schaden ist klar","Du machst ein Foto und schreibst den [[Schaden]] auf die [[Liste]]. Der Fahrer unterschreibt auch. Jetzt ist alles [[ehrlich]] und klar.","عکس می‌گیری و آسیب را روی فهرست می‌نویسی. راننده هم امضا می‌کند. حالا همه‌چیز صادقانه و روشن است.",
 [["Pakete scannen und Palette ins Regal bringen.","بسته‌ها را اسکن کن و پالت را به قفسه ببر","scannen"],["Palette einfach in die Ecke stellen.","پالت را فقط گوشه بگذار","ecke"]]],
"unterschreiben":["مشکل بعدی","Das nächste Problem","Du hast [[schnell]] unterschrieben. Später fragt der Schichtleiter: „Wer hat den [[beschädigt|beschädigten]] [[Karton]] angenommen?“ Du hast kein Foto und keine Notiz.","سریع امضا کردی. بعد سرشیفت می‌پرسد: «چه کسی کارتن آسیب‌دیده را تحویل گرفت؟» عکس و یادداشت نداری.",
 [["Ehrlich sagen, was passiert ist.","صادقانه بگو چه اتفاقی افتاد","scannen"]]],
"ecke":["پالت گمشده","Die verlorene Palette","Die [[Palette]] steht in der Ecke, ohne Scan. Beim [[Versand]] fehlt die Ware, und alle suchen lange. Der Kunde wartet.","پالت بدون اسکن گوشه ایستاده است. هنگام ارسال کالا کم است و همه مدت زیادی می‌گردند. مشتری منتظر است.",
 [["Jetzt scannen und richtig ins Regal bringen.","حالا اسکن کن و درست به قفسه ببر","scannen"]]],
"scannen":["کار درست","Die richtige Arbeit","Du scannst alle Pakete [[ruhig]] und bringst die [[Palette]] mit dem Hubwagen ins [[Regal]]. Der [[Versand]] um vierzehn Uhr ist bald [[fertig]].","همه بسته‌ها را آرام اسکن می‌کنی و پالت را با جک پالت به قفسه می‌بری. ارسال ساعت چهارده به‌زودی آماده است.",
 [["Liste unterschreiben und Bestand prüfen.","فهرست را امضا کن و موجودی را بررسی کن","good"],["Gehen, die Liste ist nicht wichtig.","برو، فهرست مهم نیست","ok"],["Sagen: „Morgen ist auch ein Tag.“","بگو: «فردا هم روز است»","learn"]]],
"good":["پایان خوب","Ein gutes Ende","Der [[Versand]] ist pünktlich [[fertig]], der [[Schaden]] ist auf der [[Liste]], und der Schichtleiter sagt: „Gute Arbeit!“","ارسال سر وقت آماده است، آسیب روی فهرست است و سرشیفت می‌گوید: «کار خوب!»",[],"good"],
"ok":["پایان آرام","Ein ruhiges Ende","Die Ware ist im [[Regal]], aber die [[Liste]] ist nicht unterschrieben. Der Schichtleiter muss dich noch einmal fragen.","کالا در قفسه است، ولی فهرست امضا نشده است. سرشیفت باید دوباره از تو بپرسد.",[],"ok"],
"learn":["پایان آموزشی","Ein lehrreiches Ende","Der [[Versand]] ist zu spät, der Kunde ist wütend. Du lernst: Im [[Lager]] helfen [[prüfen]], scannen und [[ehrlich]] aufschreiben mehr als [[schnell]] sein.","ارسال دیر شده، مشتری عصبانی است. یاد می‌گیری: در انبار بررسی کردن، اسکن و صادقانه نوشتن بیشتر از سریع بودن کمک می‌کند.",[],"learn"]},
"quiz":[
 ["Was ist mit einem Karton los?","یک کارتن چه مشکلی دارد؟",["Er ist beschädigt.","Er ist zu schön.","Er ist leer und neu."],0],
 ["Was machst du zuerst?","اول چه می‌کنی؟",["Foto machen und Schaden aufschreiben","Schnell unterschreiben","Weggehen"],0],
 ["Was hilft im Lager am meisten?","در انبار چه چیزی بیشتر کمک می‌کند؟",["Prüfen, scannen, ehrlich aufschreiben","Nur schnell sein","Laut rufen"],0]]}

# ---------- نردبان جمله: ۲ تا برای هر مسیر ----------
def ladder(id_, career, title, de, steps):
    return {"id":id_,"career":career,"title":title,"de":de,"steps":steps}
LADDERS_NEW = [
ladder("elektro-repair","elektro","تعمیر امن","Sicher reparieren",[
["A1","Ich repariere die Lampe.","چراغ را تعمیر می‌کنم.","<b dir=\"ltr\">reparieren</b> با آکوزاتیو می‌آید: <b dir=\"ltr\">die Lampe</b>.",[["reparieren","تعمیر کردن"],["die Lampe","چراغ"]]],
["A2","Ich repariere die Lampe, weil sie nicht mehr funktioniert.","چراغ را تعمیر می‌کنم، چون دیگر کار نمی‌کند.","با <b dir=\"ltr\">weil</b> فعل به آخر می‌رود: <b dir=\"ltr\">funktioniert</b>.",[["funktionieren","کار کردن"],["nicht mehr","دیگر نه"]]],
["B1","Bevor ich die Lampe repariere, schalte ich den Strom ab, damit nichts passiert.","قبل از تعمیر چراغ، برق را قطع می‌کنم تا اتفاقی نیفتد.","<b dir=\"ltr\">bevor</b> یعنی «قبل از اینکه»؛ <b dir=\"ltr\">damit</b> هدف را می‌گوید.",[["abschalten","قطع کردن"],["passieren","اتفاق افتادن"]]],
["B2","Eine sichere Reparatur setzt voraus, dass die Anlage spannungsfrei ist und alle Schritte dokumentiert werden.","تعمیر امن مستلزم این است که سیستم بدون ولتاژ باشد و همه قدم‌ها ثبت شوند.","<b dir=\"ltr\">spannungsfrei</b> یعنی «بدون ولتاژ»؛ <b dir=\"ltr\">dokumentiert werden</b> مجهول است.",[["spannungsfrei","بدون ولتاژ"],["der Schritt","قدم"]]],
["C1","Professionelle Elektrotechnik verbindet handwerkliches Können mit Verantwortung, weil ein einziger Fehler Menschen gefährden kann.","مهندسی برق حرفه‌ای مهارت دستی را با مسئولیت پیوند می‌دهد، چون یک خطای واحد می‌تواند انسان‌ها را به خطر بیندازد.","<b dir=\"ltr\">gefährden</b> یعنی «به خطر انداختن»؛ جمله C1 دلیل عمیق می‌آورد.",[["die Verantwortung","مسئولیت"],["gefährden","به خطر انداختن"]]]]),
ladder("elektro-solar","elektro","انرژی خورشیدی","Solarenergie",[
["A1","Die Solaranlage macht Strom.","سیستم خورشیدی برق تولید می‌کند.","<b dir=\"ltr\">die Solaranlage</b> مؤنث است؛ فعل <b dir=\"ltr\">macht</b>.",[["die Solaranlage","سیستم خورشیدی"],["der Strom","برق"]]],
["A2","Die Solaranlage macht Strom, wenn die Sonne scheint.","سیستم خورشیدی وقتی آفتاب می‌تابد برق تولید می‌کند.","با <b dir=\"ltr\">wenn</b> فعل به آخر می‌رود: <b dir=\"ltr\">scheint</b>.",[["die Sonne","خورشید"],["scheinen","تابیدن"]]],
["B1","Obwohl die Anlage teuer ist, spart die Familie jeden Monat Geld.","با اینکه سیستم گران است، خانواده هر ماه پول پس‌انداز می‌کند.","<b dir=\"ltr\">obwohl</b> یعنی «با اینکه»؛ <b dir=\"ltr\">sparen</b> یعنی «پس‌انداز کردن».",[["teuer","گران"],["sparen","پس‌انداز کردن"]]],
["B2","Wer eine Solaranlage installieren lässt, sollte zuerst Dach, Verbrauch und Kosten genau prüfen.","کسی که سیستم خورشیدی نصب می‌کند، باید اول سقف، مصرف و هزینه‌ها را دقیق بررسی کند.","<b dir=\"ltr\">installieren lassen</b> یعنی «نصب کردن توسط دیگری»؛ ساختار رسمی B2.",[["das Dach","سقف"],["die Kosten","هزینه‌ها"]]],
["C1","Die Energiewende gelingt nur, wenn Technik, Handwerk und Haushalte zusammenarbeiten und Speicher die Schwankungen ausgleichen.","گذار انرژی فقط وقتی موفق می‌شود که فناوری، صنعتگران و خانوارها با هم کار کنند و ذخیره‌سازها نوسان‌ها را جبران کنند.","<b dir=\"ltr\">die Energiewende</b> یعنی «گذار انرژی»؛ واژه کلیدی آلمان امروز.",[["die Energiewende","گذار انرژی"],["der Speicher","ذخیره‌ساز"]]]]),
ladder("logistik-delivery","logistik","تحویل کالا","Ware liefern",[
["A1","Ich liefere die Ware.","کالا را تحویل می‌دهم.","<b dir=\"ltr\">liefern</b> یعنی «تحویل دادن»؛ <b dir=\"ltr\">die Ware</b> مؤنث است.",[["liefern","تحویل دادن"],["die Ware","کالا"]]],
["A2","Ich liefere die Ware, weil der Kunde heute wartet.","کالا را تحویل می‌دهم، چون مشتری امروز منتظر است.","با <b dir=\"ltr\">weil</b> فعل <b dir=\"ltr\">wartet</b> به آخر رفته است.",[["der Kunde","مشتری"],["warten","منتظر ماندن"]]],
["B1","Bevor ich die Ware liefere, prüfe ich Adresse und Menge, damit nichts falsch läuft.","قبل از تحویل کالا، نشانی و تعداد را بررسی می‌کنم تا چیزی اشتباه نشود.","<b dir=\"ltr\">bevor</b> و <b dir=\"ltr\">damit</b> هر دو فعل را به آخر می‌برند.",[["die Adresse","نشانی"],["die Menge","تعداد"]]],
["B2","Eine pünktliche Lieferung setzt voraus, dass Lager, Fahrer und Kunde gut zusammenarbeiten.","تحویل به‌موقع مستلزم این است که انبار، راننده و مشتری خوب با هم کار کنند.","<b dir=\"ltr\">voraussetzen, dass …</b> یعنی «مستلزم این بودن که…».",[["pünktlich","سر وقت"],["zusammenarbeiten","با هم کار کردن"]]],
["C1","Moderne Logistik ist weit mehr als Transport: Sie verbindet Daten, Menschen und Zeitpläne zu einem System, das Fehler früh erkennt.","لجستیک مدرن خیلی بیشتر از حمل‌ونقل است: داده‌ها، انسان‌ها و برنامه‌های زمانی را به سیستمی پیوند می‌دهد که خطاها را زود تشخیص می‌دهد.","جمله موصولی <b dir=\"ltr\">das Fehler früh erkennt</b> در C1 اطلاعات را فشرده می‌کند.",[["der Zeitplan","برنامه زمانی"],["erkennen","تشخیص دادن"]]]]),
ladder("logistik-stock","logistik","موجودی انبار","Bestand im Lager",[
["A1","Der Bestand ist niedrig.","موجودی کم است.","<b dir=\"ltr\">der Bestand</b> مذکر است؛ <b dir=\"ltr\">niedrig</b> یعنی «کم/پایین».",[["der Bestand","موجودی"],["niedrig","کم"]]],
["A2","Der Bestand ist niedrig, deshalb bestellen wir neue Ware.","موجودی کم است، به همین دلیل کالای تازه سفارش می‌دهیم.","<b dir=\"ltr\">deshalb</b> یعنی «به همین دلیل» و فعل بلافاصله بعدش می‌آید.",[["deshalb","به همین دلیل"],["bestellen","سفارش دادن"]]],
["B1","Wenn der Bestand zu niedrig ist, informiert das System den Schichtleiter automatisch.","وقتی موجودی خیلی کم باشد، سیستم خودکار به سرشیفت خبر می‌دهد.","<b dir=\"ltr\">informieren</b> با آکوزاتیو می‌آید: <b dir=\"ltr\">den Schichtleiter</b>.",[["informieren","خبر دادن"],["automatisch","خودکار"]]],
["B2","Regelmäßige Inventuren sind unverzichtbar, weil Fehler im Bestand sonst zu Lieferproblemen führen.","انبارگردانی مرتب واجب است، چون وگرنه خطاهای موجودی به مشکل تحویل منجر می‌شوند.","<b dir=\"ltr\">führen zu</b> یعنی «منجر شدن به»؛ <b dir=\"ltr\">unverzichtbar</b> یعنی «واجب».",[["die Inventur","انبارگردانی"],["unverzichtbar","واجب"]]],
["C1","Ein gut geführtes Lager erkennt Engpässe, bevor sie entstehen, und hält so die gesamte Lieferkette stabil.","انبار خوب اداره‌شده گلوگاه‌ها را قبل از ایجادشان تشخیص می‌دهد و زنجیره تأمین را پایدار نگه می‌دارد.","<b dir=\"ltr\">die Lieferkette</b> یعنی «زنجیره تأمین»؛ واژه مرکزی لجستیک.",[["der Engpass","گلوگاه"],["die Lieferkette","زنجیره تأمین"]]]]),
]

NATIVE_NEW = {
"elektro":[
["Die Anlage wurde außer Betrieb genommen.","Wir haben die Anlage abgeschaltet.","«außer Betrieb nehmen» زبان گزارش رسمی است؛ در کارگاه ساده می‌گویند abgeschaltet."],
["Es besteht die Gefahr eines Stromschlags.","Vorsicht, hier kannst du einen Stromschlag bekommen!","هشدار کتابی بی‌شخص است؛ هشدار واقعی مستقیم و فوری گفته می‌شود."],
["Die Reparatur wird zeitnah durchgeführt.","Wir reparieren das schnell, versprochen.","«zeitnah durchgeführt» جمله نامه اداری است؛ به مشتری ساده و روشن قول می‌دهند."]],
"logistik":[
["Die Ware wird in Kürze versandt.","Wir schicken die Ware gleich los.","«versandt» شکل کتابی ارسال است؛ در انبار می‌گویند losschicken."],
["Es ist eine Verzögerung eingetreten.","Wir haben leider Verspätung.","جمله اداری بی‌شخص است؛ طبیعی با «leider» و مسئول مشخص گفته می‌شود."],
["Die Sendung wurde ordnungsgemäß zugestellt.","Das Paket ist gut beim Kunden angekommen.","«ordnungsgemäß zugestellt» زبان سند تحویل است؛ گفتاری ساده‌تر است."]],
}
COLLOC_NEW = {
"elektro":[
["den Strom abschalten","برق را قطع کردن","Zuerst schalte ich den Strom ab.","اول برق را قطع می‌کنم."],
["die Spannung messen","ولتاژ را اندازه گرفتن","Ich messe die Spannung mit dem Messgerät.","ولتاژ را با دستگاه اندازه می‌گیرم."],
["eine Sicherung austauschen","فیوز را عوض کردن","Wir tauschen die alte Sicherung aus.","فیوز قدیمی را عوض می‌کنیم."],
["einen Fehler finden","خرابی را پیدا کردن","Ich habe den Fehler in der Leitung gefunden.","خرابی را در سیم‌کشی پیدا کردم."]],
"logistik":[
["eine Bestellung packen","سفارش را بسته‌بندی کردن","Ich packe die Bestellung in einen Karton.","سفارش را در کارتن می‌گذارم."],
["den Barcode scannen","بارکد را اسکن کردن","Bitte scannen Sie den Barcode.","لطفاً بارکد را اسکن کنید."],
["eine Palette transportieren","پالت را جابه‌جا کردن","Er transportiert die Palette mit dem Hubwagen.","پالت را با جک پالت جابه‌جا می‌کند."],
["einen Schaden melden","آسیب را گزارش کردن","Melden Sie den Schaden sofort dem Schichtleiter.","آسیب را فوراً به سرشیفت گزارش کنید."]],
}

def js(obj):
    return json.dumps(obj, ensure_ascii=False)

def main():
    path = "index.html"
    s = io.open(path, encoding="utf-8").read()
    if '"elektro"' in s and "elektro-repair" in s:
        print("already applied"); return
    # 1) CAREER_TRACKS
    i = s.index("var CAREER_TRACKS = ")
    j = s.index(";\n", i)
    tracks = json.loads(s[i+len("var CAREER_TRACKS = "):j])
    assert not any(t[0] in ("elektro","logistik") for t in tracks)
    tracks.append(ELEKTRO_TRACK); tracks.append(LOGISTIK_TRACK)
    s = s[:i] + "var CAREER_TRACKS = " + js(tracks) + s[j:]
    # 2) صداهای دیالوگ
    a = 'holz:{ "مشتری":"female", "نجار":"male", "همکار":"female", "استادکار":"male", "کارآموز":"female" }'
    assert s.count(a) == 1
    s = s.replace(a, a + ',\n  elektro:{ "مشتری":"female", "برق‌کار":"male" },\n  logistik:{ "سرشیفت":"female", "کارگر انبار":"male" }')
    a = 'service:"male", holz:"male" }'
    assert s.count(a) == 1
    s = s.replace(a, 'service:"male", holz:"male", elektro:"male", logistik:"male" }')
    # 3) داستان‌ها + ORDER
    a = '\n};\nvar ORDER=["rail","pflege","it","design","bau","service","holz"];'
    assert s.count(a) == 1
    s = s.replace(a, ',\nelektro:' + js(ELEKTRO_STORY) + ',\nlogistik:' + js(LOGISTIK_STORY) +
                  '\n};\nvar ORDER=["rail","pflege","it","design","bau","service","holz","elektro","logistik"];')
    # 4) فهرست مسیرهای نردبان
    a = '["holz","چوب و نجاری"]]'
    assert s.count(a) == 1
    s = s.replace(a, '["holz","چوب و نجاری"],["elektro","برق و الکترونیک"],["logistik","انبار و لجستیک"]]')
    # 5) نردبان‌های تازه
    a = '\n];\nvar KEY="ladder-v1";'
    assert s.count(a) == 1
    s = s.replace(a, ',\n' + ',\n'.join(js(l) for l in LADDERS_NEW) + a)
    # 6) طبیعی/کتابی + ترکیب‌ها
    a = '"]]\n};\n/* هر ترکیب'
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, '"]],\nelektro:' + js(NATIVE_NEW["elektro"]) + ',\nlogistik:' + js(NATIVE_NEW["logistik"]) + '\n};\n/* هر ترکیب')
    a = '"]]\n};\nfunction nativeHtml'
    assert s.count(a) == 1, s.count(a)
    s = s.replace(a, '"]],\nelektro:' + js(COLLOC_NEW["elektro"]) + ',\nlogistik:' + js(COLLOC_NEW["logistik"]) + '\n};\nfunction nativeHtml')
    io.open(path, "w", encoding="utf-8").write(s)
    print("tracks:", len(tracks), "| elektro words", len(ELEKTRO_WORDS),
          "sent", len(ELEKTRO_SENT), "ex", len(ELEKTRO_TRACK[6]),
          "| logistik words", len(LOGISTIK_WORDS), "sent", len(LOGISTIK_SENT),
          "ex", len(LOGISTIK_TRACK[6]))

if __name__ == "__main__":
    main()
