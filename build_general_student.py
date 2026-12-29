#!/usr/bin/env python3
"""general-student-v1: مسیر عمومی + مسیر دانشجویی کنار ۹ شغل.

هر دو مسیر مثل بقیه CAREER_TRACKS کامل‌اند (واژه، جمله، نقش‌بازی، تمرین،
نقشه راه) تا کارت امروز، مأموریت، حلقه گفتاری، دیکشنری و نردبان بدون
حالت خاص کار کنند. انتخاب مسیر داخل پیشرفت ذخیره و با حساب همگام می‌شود.
Idempotent: اجرای دوم «already applied».
"""
import json
import pathlib

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
if "general-student-v1" in s:
    print("already applied")
    raise SystemExit(0)

GENERAL = [
    "general", "مسیر عمومی", "Alltag und Beruf",
    "آلمانی عمومی برای کار و زندگی روزمره، بدون واژه تخصصی یک شغل خاص: قرار و برنامه، خرید و پول، خانه و قرارداد، پزشک و داروخانه، همکار و رئیس و گفت‌وگوی هر روز. مسیر اصلی A1 تا B2 همان مسیر همه است؛ این لایه مثال‌ها را عمومی و روزمره نگه می‌دارد تا اگر شغلت در فهرست نیست، درس خواندنت گیر نکند.",
    ["der Alltag — زندگی روزمره", "die Arbeit — کار", "der Termin — قرار", "die Zeit — وقت و زمان",
     "der Weg — راه و مسیر", "die Stadt — شهر", "die Wohnung — خانه و آپارتمان", "der Vertrag — قرارداد",
     "die Rechnung — صورتحساب", "das Geld — پول", "die Bank — بانک", "der Ausweis — کارت شناسایی",
     "das Formular — فرم", "die Gesundheit — سلامتی", "der Arzt / die Ärztin — پزشک", "die Apotheke — داروخانه",
     "der Supermarkt — سوپرمارکت", "das Geschäft — مغازه", "der Preis — قیمت", "die Straße — خیابان",
     "der Bahnhof — ایستگاه قطار", "die Haltestelle — ایستگاه اتوبوس و تراموا", "das Ticket — بلیت",
     "die Sprache — زبان", "das Gespräch — گفت‌وگو", "die Frage — سؤال", "die Antwort — پاسخ",
     "der Kollege / die Kollegin — همکار", "der Chef / die Chefin — رئیس", "das Büro — دفتر کار",
     "die Pause — استراحت", "der Urlaub — مرخصی", "die Krankheit — بیماری", "der Notfall — وضعیت اضطراری",
     "die Hilfe — کمک", "das Problem — مشکل", "die Lösung — راه‌حل"],
    [["Guten Morgen! Wie geht es Ihnen heute?", "صبح بخیر! امروز چطورید؟"],
     ["Ich habe morgen einen Termin um neun Uhr.", "فردا ساعت نه قرار دارم."],
     ["Können wir den Termin auf Freitag verschieben?", "می‌توانیم قرار را به جمعه موکول کنیم؟"],
     ["Ich komme heute etwas später, weil der Bus Verspätung hat.", "امروز کمی دیرتر می‌رسم، چون اتوبوس تأخیر دارد."],
     ["Wo finde ich hier eine Apotheke?", "اینجا داروخانه کجا پیدا می‌کنم؟"],
     ["Ich brauche einen Termin beim Arzt.", "به یک قرار نزد پزشک نیاز دارم."],
     ["Wie viel kostet das zusammen?", "این‌ها با هم چقدر می‌شود؟"],
     ["Kann ich mit Karte bezahlen?", "می‌توانم با کارت پرداخت کنم؟"],
     ["Ich verstehe das Formular nicht ganz.", "فرم را کامل نمی‌فهمم."],
     ["Können Sie mir bitte kurz helfen?", "می‌توانید لطفاً کوتاه کمکم کنید؟"],
     ["Ich bin diese Woche krank und bleibe zu Hause.", "این هفته بیمارم و خانه می‌مانم."],
     ["Wann beginnt die Pause?", "استراحت کی شروع می‌شود؟"],
     ["Ich möchte im August Urlaub nehmen.", "می‌خواهم در ماه اوت مرخصی بگیرم."],
     ["Die Rechnung ist leider falsch.", "صورتحساب متأسفانه اشتباه است."],
     ["Wir besprechen das morgen im Büro.", "این را فردا در دفتر صحبت می‌کنیم."],
     ["Vielen Dank für Ihre Hilfe!", "از کمکتان خیلی ممنونم!"]],
    [["«قرار» به آلمانی؟", ["der Termin", "die Zeit", "der Weg"], 0, "der Termin یعنی قرار."],
     ["___ Wohnung (خانه)", ["der", "die", "das"], 1, "حرف تعریف درست die است: die Wohnung."],
     ["___ Formular (فرم)", ["der", "die", "das"], 2, "حرف تعریف درست das است: das Formular."],
     ["«می‌توانم با کارت پرداخت کنم؟»", ["Kann ich mit Karte bezahlen?", "Kann ich Karte mit bezahlen?", "Bezahlen ich kann mit Karte?"], 0, "در سؤال بله/نه فعل وجهی اول می‌آید و فعل اصلی آخر."],
     ["Ich komme später, ___ der Bus Verspätung hat.", ["weil", "aber", "oder"], 0, "weil دلیل می‌آورد و فعل را به آخر می‌برد."],
     ["«صورتحساب» به آلمانی؟", ["die Rechnung", "der Preis", "das Geld"], 0, "die Rechnung یعنی صورتحساب."],
     ["___ Ausweis (کارت شناسایی)", ["der", "die", "das"], 0, "حرف تعریف درست der است: der Ausweis."],
     ["«این هفته بیمارم»", ["Ich bin diese Woche krank.", "Ich krank diese Woche bin.", "Diese Woche ich krank."], 0, "فعل صرف‌شده در جایگاه دوم می‌ماند."],
     ["«استراحت» به آلمانی؟", ["die Pause", "der Urlaub", "die Arbeit"], 0, "die Pause یعنی استراحت کوتاه؛ der Urlaub مرخصی است."],
     ["Wir besprechen das morgen ___ Büro.", ["im", "am", "zum"], 0, "در دفتر: im Büro (in + dem)."],
     ["«کمک» به آلمانی؟", ["die Hilfe", "das Problem", "die Lösung"], 0, "die Hilfe یعنی کمک."],
     ["Können Sie mir bitte kurz ___?", ["helfen", "hilft", "geholfen"], 0, "بعد از können مصدر می‌آید: helfen."],
     ["«ایستگاه اتوبوس» به آلمانی؟", ["die Haltestelle", "der Bahnhof", "die Straße"], 0, "die Haltestelle ایستگاه اتوبوس و ترامواست؛ der Bahnhof ایستگاه قطار."],
     ["«از کمکتان ممنونم»", ["Vielen Dank für Ihre Hilfe!", "Danke für Hilfe Ihre vielen!", "Ihre Hilfe vielen Dank für!"], 0, "Vielen Dank für + آکوزاتیو."]],
    "<p><b>A1:</b> معرفی، خرید، قرار ساده و راه پرسیدن با جمله‌های مسیر عمومی و درس‌های پایه.</p>"
    "<p><b>A2:</b> پزشک و داروخانه، خانه و قرارداد، اداره و فرم، برنامه روزانه و گذشته ساده.</p>"
    "<p><b>B1:</b> گفت‌وگوی کاری روزمره، ایمیل رسمی، توضیح مشکل و راه‌حل، خبر و مکالمه دونفره.</p>"
    "<p><b>B2:</b> بحث و مذاکره، گزارش و ارائه، شبیه‌ساز telc و تثبیت با مرور. هر وقت شغلت مشخص شد، می‌توانی لایه شغلی را عوض کنی؛ پیشرفت مسیر اصلی سر جایش می‌ماند.</p>",
    [["تو", "Guten Morgen! Ich habe heute einen Termin um zehn Uhr.", "صبح بخیر! امروز ساعت ده قرار دارم."],
     ["پذیرش", "Guten Morgen! Haben Sie Ihren Ausweis dabei?", "صبح بخیر! کارت شناسایی‌تان همراهتان است؟"],
     ["تو", "Ja, hier ist mein Ausweis.", "بله، این کارت شناسایی من است."],
     ["پذیرش", "Danke. Bitte warten Sie kurz im Wartezimmer.", "ممنون. لطفاً کوتاه در اتاق انتظار بمانید."],
     ["تو", "Entschuldigung, ich verstehe das Formular nicht ganz.", "ببخشید، فرم را کامل نمی‌فهمم."],
     ["پذیرش", "Kein Problem. Ich erkläre es Ihnen.", "اشکالی ندارد. برایتان توضیح می‌دهم."],
     ["همکار", "Hast du morgen Zeit für ein kurzes Gespräch?", "فردا برای یک گفت‌وگوی کوتاه وقت داری؟"],
     ["تو", "Ja, am Nachmittag passt es mir gut.", "بله، بعدازظهر برایم خوب است."],
     ["همکار", "Dann treffen wir uns um drei im Büro.", "پس ساعت سه در دفتر همدیگر را می‌بینیم."],
     ["تو", "Gut. Ich bringe die Unterlagen mit.", "خوب است. مدارک را با خودم می‌آورم."],
     ["همکار", "Und wenn es ein Problem gibt, ruf mich einfach an.", "و اگر مشکلی پیش آمد، فقط به من زنگ بزن."],
     ["تو", "Mache ich. Vielen Dank!", "حتماً. خیلی ممنون!"]],
]

STUDENT = [
    "student", "مسیر دانشجویی", "Studium in Deutschland",
    "آلمانی دانشگاه در آلمان: ثبت‌نام و پذیرش، رشته و درس و استاد، خوابگاه و سلف، کتابخانه، ارائه و تحقیق، امتحان و نمره و مدرک. بیشتر دانشگاه‌های دولتی آلمان شهریه ندارند، ولی هر ترم «حق ترم» (Semesterbeitrag) گرفته می‌شود؛ مقدار و مهلتش را همیشه از سایت همان دانشگاه بررسی کن. این آموزش زبان است، نه مشاوره پذیرش و ویزا.",
    ["die Universität — دانشگاه", "der Student / die Studentin — دانشجو", "das Studium — تحصیل دانشگاهی",
     "der Studiengang — رشته تحصیلی", "die Vorlesung — کلاس درس استاد", "das Seminar — سمینار و کلاس کوچک",
     "die Prüfung — امتحان", "die Klausur — امتحان کتبی", "die Note — نمره", "der Professor / die Professorin — استاد دانشگاه",
     "die Bibliothek — کتابخانه", "das Wohnheim — خوابگاه دانشجویی", "die Mensa — سلف دانشگاه",
     "der Semesterbeitrag — حق ترم", "die Einschreibung — ثبت‌نام دانشگاه", "die Immatrikulation — ثبت‌نام رسمی دانشجو",
     "der Studierendenausweis — کارت دانشجویی", "das Referat — ارائه کلاسی", "die Hausarbeit — تحقیق و تکلیف نوشتاری",
     "die Anmeldung — ثبت‌نام و نام‌نویسی", "das Stipendium — بورسیه", "der Abschluss — مدرک پایان تحصیل",
     "das Zeugnis — کارنامه و گواهی نمره", "die Bewerbung — درخواست پذیرش و کار", "die Zulassung — پذیرش",
     "das Praktikum — کارآموزی", "die Sprechstunde — ساعت مشاوره استاد", "der Stundenplan — برنامه کلاس‌ها",
     "das Semester — ترم", "der Kommilitone / die Kommilitonin — هم‌کلاسی دانشگاهی", "das Studentenwerk — سازمان خدمات دانشجویی",
     "die Krankenversicherung — بیمه درمانی", "das Visum — ویزا", "die Aufenthaltserlaubnis — اجازه اقامت",
     "der Nebenjob — کار پاره‌وقت دانشجویی", "die Frist — مهلت", "das Fach — درس و رشته تخصصی",
     "die Übung — کلاس تمرین", "der Hörsaal — تالار سخنرانی", "die Bachelorarbeit — پایان‌نامه کارشناسی"],
    [["Ich studiere Informatik an der Universität.", "در دانشگاه علوم کامپیوتر می‌خوانم."],
     ["Die Einschreibung beginnt nächste Woche.", "ثبت‌نام دانشگاه هفته آینده شروع می‌شود."],
     ["Wo muss ich mich für die Prüfung anmelden?", "برای امتحان کجا باید ثبت‌نام کنم؟"],
     ["Die Vorlesung ist montags um zehn Uhr im Hörsaal.", "کلاس دوشنبه‌ها ساعت ده در تالار سخنرانی است."],
     ["Ich wohne in einem Wohnheim in der Nähe der Universität.", "در خوابگاهی نزدیک دانشگاه زندگی می‌کنم."],
     ["Gibt es noch ein freies Zimmer im Wohnheim?", "هنوز اتاق خالی در خوابگاه هست؟"],
     ["Entschuldigung, ich habe eine Frage zur Hausarbeit.", "ببخشید، درباره تحقیق سؤالی دارم."],
     ["Wann ist Ihre Sprechstunde, Frau Professorin?", "ساعت مشاوره‌تان کی است، خانم استاد؟"],
     ["Mein Referat ist nächste Woche am Dienstag.", "ارائه‌ام هفته آینده سه‌شنبه است."],
     ["Ich bereite mich gerade auf die Klausur vor.", "الان دارم برای امتحان کتبی آماده می‌شوم."],
     ["Die Bibliothek ist bis Mitternacht geöffnet.", "کتابخانه تا نیمه‌شب باز است."],
     ["Ich muss den Semesterbeitrag bis Freitag überweisen.", "باید حق ترم را تا جمعه واریز کنم."],
     ["Haben Sie meine Bewerbung schon erhalten?", "درخواستم را دریافت کرده‌اید؟"],
     ["Ich suche einen Nebenjob für das Wochenende.", "دنبال یک کار پاره‌وقت برای آخر هفته‌ام."],
     ["Welche Fächer hast du dieses Semester?", "این ترم چه درس‌هایی داری؟"],
     ["Nach dem Abschluss möchte ich in Deutschland arbeiten.", "بعد از مدرک می‌خواهم در آلمان کار کنم."]],
    [["«خوابگاه دانشجویی» به آلمانی؟", ["das Wohnheim", "die Mensa", "der Hörsaal"], 0, "das Wohnheim یعنی خوابگاه دانشجویی."],
     ["___ Prüfung (امتحان)", ["der", "die", "das"], 1, "حرف تعریف درست die است: die Prüfung."],
     ["___ Stipendium (بورسیه)", ["der", "die", "das"], 2, "حرف تعریف درست das است: das Stipendium."],
     ["«برای امتحان کجا ثبت‌نام کنم؟»", ["Wo muss ich mich für die Prüfung anmelden?", "Wo ich muss mich anmelden für Prüfung?", "Anmelden wo muss ich Prüfung?"], 0, "فعل جداشدنی anmelden: بخش جدا آخر جمله می‌رود."],
     ["Ich bereite mich ___ die Klausur vor.", ["auf", "für", "an"], 0, "sich vorbereiten auf + آکوزاتیو: آماده‌شدن برای."],
     ["«ارائه کلاسی» به آلمانی؟", ["das Referat", "die Hausarbeit", "die Vorlesung"], 0, "das Referat یعنی ارائه کلاسی."],
     ["___ Semesterbeitrag (حق ترم)", ["der", "die", "das"], 0, "حرف تعریف درست der است: der Semesterbeitrag."],
     ["«کتابخانه تا نیمه‌شب باز است»", ["Die Bibliothek ist bis Mitternacht geöffnet.", "Die Bibliothek geöffnet ist bis Mitternacht.", "Bis Mitternacht die Bibliothek geöffnet."], 0, "فعل صرف‌شده جایگاه دوم: ist."],
     ["«ساعت مشاوره استاد» به آلمانی؟", ["die Sprechstunde", "der Stundenplan", "die Frist"], 0, "die Sprechstunde ساعت مشاوره استاد است."],
     ["Die Vorlesung ist montags ___ zehn Uhr.", ["um", "am", "im"], 0, "ساعت با um می‌آید: um zehn Uhr."],
     ["«پذیرش دانشگاه» به آلمانی؟", ["die Zulassung", "die Anmeldung", "der Abschluss"], 0, "die Zulassung یعنی پذیرش؛ die Anmeldung ثبت‌نام است."],
     ["Ich wohne in ___ Wohnheim.", ["einem", "einen", "ein"], 0, "in + داتیو برای مکان: in einem Wohnheim."],
     ["«کار پاره‌وقت دانشجویی» به آلمانی؟", ["der Nebenjob", "das Praktikum", "die Übung"], 0, "der Nebenjob کار پاره‌وقت است؛ das Praktikum کارآموزی."],
     ["«بعد از مدرک می‌خواهم کار کنم»", ["Nach dem Abschluss möchte ich arbeiten.", "Nach Abschluss dem ich möchte arbeiten.", "Ich möchte nach dem Abschluss arbeiten gehen gestern."], 0, "بعد از عبارت زمانی، فعل دوم می‌آید: möchte ich."]],
    "<p><b>A1:</b> معرفی رشته و دانشگاه، برنامه کلاس، خوابگاه و سلف با جمله‌های ساده.</p>"
    "<p><b>A2:</b> ثبت‌نام و فرم، پرسیدن از استاد و هم‌کلاسی، کتابخانه و قرار و مهلت‌ها.</p>"
    "<p><b>B1:</b> ارائه و تحقیق، ایمیل رسمی به استاد، توضیح موضوع و نظر، خبر و مکالمه.</p>"
    "<p><b>B2:</b> بحث علمی، گزارش و ارائه تخصصی، شبیه‌ساز telc و آماده‌شدن برای درس‌های دانشگاه. مهلت پذیرش، حق ترم و قانون اقامت را همیشه از دانشگاه و اداره مربوط بررسی کن.</p>",
    [["تو", "Guten Tag! Ich möchte mich für das Studium einschreiben.", "روز بخیر! می‌خواهم برای تحصیل ثبت‌نام کنم."],
     ["دفتر ثبت‌نام", "Guten Tag! Haben Sie die Zulassung und Ihren Ausweis dabei?", "روز بخیر! برگه پذیرش و کارت شناسایی‌تان همراهتان است؟"],
     ["تو", "Ja, hier sind die Unterlagen.", "بله، مدارک اینجاست."],
     ["دفتر ثبت‌نام", "Gut. Bitte füllen Sie dieses Formular aus.", "خوب است. لطفاً این فرم را پر کنید."],
     ["تو", "Entschuldigung, Frau Professorin, darf ich kurz etwas fragen?", "ببخشید خانم استاد، می‌توانم کوتاه چیزی بپرسم؟"],
     ["استاد", "Natürlich. Worum geht es?", "حتماً. موضوع چیست؟"],
     ["تو", "Ich verstehe die Aufgabe für die Hausarbeit nicht ganz.", "تکلیف تحقیق را کامل نمی‌فهمم."],
     ["استاد", "Kommen Sie morgen in meine Sprechstunde, dann besprechen wir das.", "فردا به ساعت مشاوره‌ام بیایید، آن‌وقت صحبت می‌کنیم."],
     ["هم‌کلاسی", "Wohnst du auch im Wohnheim?", "تو هم در خوابگاه زندگی می‌کنی؟"],
     ["تو", "Ja, im zweiten Stock. Und du?", "بله، طبقه دوم. تو چطور؟"],
     ["هم‌کلاسی", "Ich auch. Lernst du morgen mit mir für die Klausur?", "من هم. فردا با من برای امتحان درس می‌خوانی؟"],
     ["تو", "Gern. Treffen wir uns um vier in der Bibliothek?", "با کمال میل. ساعت چهار در کتابخانه همدیگر را ببینیم؟"]],
]

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, f"anchor count {s.count(old)} != {count}: {old[:80]}"
    s = s.replace(old, new)

# --- دو مسیر تازه به CAREER_TRACKS ---
lines = s.split("\n")
for i, l in enumerate(lines):
    if l.startswith("var CAREER_TRACKS = "):
        lines.insert(i + 1, "/* general-student-v1 */ CAREER_TRACKS.push("
                             + json.dumps(GENERAL, ensure_ascii=False) + ","
                             + json.dumps(STUDENT, ensure_ascii=False) + ");")
        break
else:
    raise SystemExit("CAREER_TRACKS not found")
s = "\n".join(lines)

# --- متن‌های شمارش مسیرها ---
rep('<span class="hero-level">نه مسیر شغلی برابر</span>',
    '<span class="hero-level">نه شغل، مسیر عمومی و دانشجویی</span>')
rep('آلمانیِ شغلت را قدم‌به‌قدم یاد بگیر', 'آلمانیِ مسیرت را قدم‌به‌قدم یاد بگیر')
rep('نه مسیر برابر و عمیق: هر مسیر دست‌کم ۳۰ واژه، ۱۴ جمله کاری، نقش‌بازی و ۱۲ تمرین دارد؛ طراحی طلا و جواهر ۴۰ واژه، ۱۸ جمله و ۱۸ تمرین.',
    'نه مسیر شغلی برابر و عمیق، به‌علاوه مسیر عمومی و مسیر دانشجویی: هر مسیر دست‌کم ۳۰ واژه، ۱۴ جمله، نقش‌بازی و ۱۲ تمرین دارد؛ طراحی طلا و جواهر ۴۰ واژه، ۱۸ جمله و ۱۸ تمرین.')
rep('نه مسیر شغلی برابر با واژه، جمله کاری، نقش‌بازی، تمرین و نقشه راه A1 تا B2. سطح زبان و معادل‌سازی به شغل و ایالت بستگی دارد.',
    'نه مسیر شغلی برابر، به‌علاوه مسیر عمومی برای کار و زندگی روزمره و مسیر دانشجویی برای دانشگاه؛ هر کدام با واژه، جمله، نقش‌بازی، تمرین و نقشه راه A1 تا B2. سطح زبان و معادل‌سازی به شغل و ایالت بستگی دارد.')
rep('<button class="ctl" id="careerOpen" type="button">همهٔ مسیرهای شغلی</button>',
    '<button class="ctl" id="careerOpen" type="button">همهٔ مسیرها</button>')

# --- انتخاب مسیر در شروع سه‌سؤالی: عمومی و دانشجویی اول، با توضیح فارسی ---
rep('{key:"jobId",q:"برای چه شغلی آلمانی یاد می‌گیری؟",opts:CAREER_TRACKS.map(function(m){return [m[0],m[1],m[2]];})}',
    '{key:"jobId",q:"برای چه مسیری آلمانی یاد می‌گیری؟",opts:["general","student"].concat(CAREER_TRACKS.map(function(m){return m[0];}).filter(function(id){return id!=="general"&&id!=="student";})).map(function(id){var m=CAREER_TRACKS.filter(function(x){return x[0]===id;})[0];return [m[0],m[1],m[0]==="general"?"آلمانی عمومی برای کار و زندگی روزمره، بدون واژه تخصصی یک شغل خاص":m[0]==="student"?"دانشگاه، خوابگاه، استاد و امتحان در آلمان":m[2]];})}')
rep('else{write(PROFILE_KEY,draft);write(PLAN_KEY,{date:todayKey(),done:[false,false,false]});renderPlan();}',
    'else{write(PROFILE_KEY,draft);write(PLAN_KEY,{date:todayKey(),done:[false,false,false]});if(typeof saveProgress==="function")saveProgress();renderPlan();if(window.__roadmap&&window.__roadmap.renderToday)window.__roadmap.renderToday();}')
rep('renderPlan();\n})();\n\n/* ===== خبر امروز آلمانی',
    'window.__renderTodayPlan=renderPlan;renderPlan();\n})();\n\n/* ===== خبر امروز آلمانی')

# --- کارت امروز: عنوان درست برای دو مسیر تازه ---
rep('var t=[{title:"مسیر شغلی: "+job[1],desc:"واژه‌ها و جمله‌های کاری این مسیر را ادامه بده؛ بعد تمرین‌هایش را بزن.",min:mins[0],label:"شروع مسیر شغلی",go:function(){renderCareers();showOnly("careerView");openCareer(ji);}}];',
    'var t=[{title:(job[0]==="general"?"مسیر عمومی: آلمانی روزمره و کار":job[0]==="student"?"مسیر دانشجویی: واژه و گفت‌وگوی دانشگاه":"مسیر شغلی: "+job[1]),desc:job[0]==="general"?"واژه‌ها و جمله‌های روزمره را ادامه بده؛ بعد تمرین‌هایش را بزن. مسیر اصلی A1 تا B2 همان قدم بعدی توست.":job[0]==="student"?"واژه‌های دانشگاهی و گفت‌وگوهای ثبت‌نام، استاد و خوابگاه را ادامه بده؛ بعد تمرین‌هایش را بزن.":"واژه‌ها و جمله‌های کاری این مسیر را ادامه بده؛ بعد تمرین‌هایش را بزن.",min:mins[0],label:job[0]==="general"?"شروع مسیر عمومی":job[0]==="student"?"شروع مسیر دانشجویی":"شروع مسیر شغلی",go:function(){renderCareers();showOnly("careerView");openCareer(ji);}}];')

# --- نقشه مسیر: متن لایه برای دو مسیر تازه ---
rep('if(head&&job)head.textContent="یک مسیر واحد؛ مثال‌های شغلی تو از «"+job+"» می‌آیند و مسیر دومی در کار نیست. هر واحد با آزمونک عبور ۷۰٪ تمام می‌شود؛ قفل ملایم است و آزمون پرش برای وقتی است که از قبل بلدی.";',
    'if(head&&job)head.textContent=(job==="مسیر عمومی"?"یک مسیر واحد A1 تا B2؛ مثال‌های تو عمومی و روزمره‌اند و مسیر دومی در کار نیست.":job==="مسیر دانشجویی"?"یک مسیر واحد A1 تا B2؛ مثال‌های تو از دانشگاه و زندگی دانشجویی می‌آیند و مسیر دومی در کار نیست.":"یک مسیر واحد؛ مثال‌های شغلی تو از «"+job+"» می‌آیند و مسیر دومی در کار نیست.")+" هر واحد با آزمونک عبور ۷۰٪ تمام می‌شود؛ قفل ملایم است و آزمون پرش برای وقتی است که از قبل بلدی.";')

# --- حلقه گفتاری و دیکشنری: برچسب خنثی ---
rep('$("p0SpeakMeta").textContent="مسیر شغلی: "+(t?t[1]:"عمومی")',
    '$("p0SpeakMeta").textContent="مسیر تو: "+(t?t[1]:"مسیر عمومی")')
rep('"<h3>دیکشنری تخصصی مشاغل</h3><p class=\'mini\'>"+fa(items.length)+" واژه از همه مسیرهای شغلی اپ؛ جست‌وجو به آلمانی یا فارسی، فیلتر بر اساس شغل، شنیدن و ذخیره در جعبه مرور.</p>"',
    '"<h3>دیکشنری واژه‌های مسیرها</h3><p class=\'mini\'>"+fa(items.length)+" واژه از همه مسیرهای اپ؛ جست‌وجو به آلمانی یا فارسی، فیلتر بر اساس مسیر، شنیدن و ذخیره در جعبه مرور.</p>"')
rep("<option value='all'>همه شغل‌ها</option>", "<option value='all'>همه مسیرها</option>")

# --- ذخیره انتخاب مسیر داخل پیشرفت و همگام‌سازی حساب ---
rep('    })(d.roadmap)\n  };',
    '    })(d.roadmap),\n'
    '    profile:(function(p){\n'
    '      var ids=["pflege","it","design","bau","rail","service","holz","elektro","logistik","general","student"];\n'
    '      if(p && typeof p==="object" && !Array.isArray(p) && ids.indexOf(p.jobId)>=0)\n'
    '        return {jobId:p.jobId, level:["A1","A2","B1","B2"].indexOf(p.level)>=0?p.level:"A1",\n'
    '                minutes:[10,20,30,45].indexOf(+p.minutes)>=0?+p.minutes:20};\n'
    '      return undefined;\n'
    '    })(d.profile)\n'
    '  };')
rep('  roadmap: (savedProgress.roadmap && typeof savedProgress.roadmap === "object" && !Array.isArray(savedProgress.roadmap)) ? savedProgress.roadmap : {units:{},minutes:20}\n};',
    '  roadmap: (savedProgress.roadmap && typeof savedProgress.roadmap === "object" && !Array.isArray(savedProgress.roadmap)) ? savedProgress.roadmap : {units:{},minutes:20}\n};\n'
    '/* general-student-v1: انتخاب مسیر از پیشرفت برگردد (دستگاه تازه یا بازیابی پشتیبان) */\n'
    'try{ if(savedProgress.profile && !localStorage.getItem("almani-today-profile-v1"))\n'
    '  localStorage.setItem("almani-today-profile-v1", JSON.stringify(savedProgress.profile)); }catch(e){}')
rep('      roadmap: state.roadmap,',
    '      roadmap: state.roadmap,\n'
    '      profile: (function(){try{var p=JSON.parse(localStorage.getItem("almani-today-profile-v1")||"null");'
    'return p&&p.jobId?{jobId:p.jobId,level:p.level,minutes:+p.minutes||20}:undefined;}catch(e){return undefined;}})(),')
rep('    localStorage.setItem(STORAGE_KEY, JSON.stringify(clean));\n    location.reload();',
    '    localStorage.setItem(STORAGE_KEY, JSON.stringify(clean));\n'
    '    if(clean.profile) localStorage.setItem("almani-today-profile-v1", JSON.stringify(clean.profile));\n'
    '    location.reload();')
rep('  saveProgress(); updateProgress();\n}\nfunction pushProgress(){',
    '  if(clean.profile){try{localStorage.setItem("almani-today-profile-v1",JSON.stringify(clean.profile));}catch(e){}}\n'
    '  saveProgress(); updateProgress();\n'
    '  if(window.__renderTodayPlan)window.__renderTodayPlan();\n'
    '  if(window.__roadmap&&window.__roadmap.renderToday)window.__roadmap.renderToday();\n'
    '}\nfunction pushProgress(){')

# شبکه واژه‌ها: ستون‌ها از عرض صفحه بیرون نزنند (واژه بلند آلمانی)
rep('.cw-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 0}',
    '.cw-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px;margin:14px 0}.cw-card{min-width:0;overflow-wrap:break-word}.cw-card-btns button{min-width:0;overflow:hidden;font-size:.8rem;padding-inline:2px}.cw-card-btns svg{display:none}')

# --- نردبان جمله برای دو مسیر تازه ---
LADDERS = [
    {"id": "general-termin", "career": "general", "title": "قرار و برنامه روزانه", "de": "Termin und Tagesplan", "steps": [
        ["A1", "Ich habe heute einen Termin.", "امروز یک قرار دارم.", "فعل <b dir=\"ltr\">haben</b> با <b dir=\"ltr\">ich</b> می‌شود <b dir=\"ltr\">habe</b> و قرار آکوزاتیو است: <b dir=\"ltr\">einen Termin</b>.", [["der Termin", "قرار"], ["heute", "امروز"]]],
        ["A2", "Ich habe morgen einen Termin, weil ich zum Arzt muss.", "فردا قرار دارم، چون باید نزد پزشک بروم.", "با <b dir=\"ltr\">weil</b> فعل وجهی به آخر می‌رود: <b dir=\"ltr\">muss</b>.", [["der Arzt", "پزشک"], ["müssen", "باید"]]],
        ["B1", "Obwohl ich viel Arbeit habe, nehme ich mir Zeit für den Termin.", "با اینکه کار زیادی دارم، برای قرار وقت می‌گذارم.", "<b dir=\"ltr\">obwohl</b> یعنی «با اینکه» و فعل را به آخر می‌برد.", [["die Arbeit", "کار"], ["sich Zeit nehmen", "وقت گذاشتن"]]],
        ["B2", "Damit der Tag gut läuft, plane ich meine Termine am Abend vorher.", "برای اینکه روز خوب پیش برود، قرارهایم را شب قبل برنامه‌ریزی می‌کنم.", "<b dir=\"ltr\">damit</b> هدف را نشان می‌دهد: «برای اینکه».", [["planen", "برنامه‌ریزی کردن"], ["der Abend", "شب و عصر"]]],
        ["C1", "Eine verlässliche Tagesplanung schafft Raum für Unvorhergesehenes.", "برنامه‌ریزی قابل اعتماد روزانه برای اتفاق‌های پیش‌بینی‌نشده جا باز می‌کند.", "پیش‌نمایش C1: اسم‌سازی و واژه‌های رسمی‌تر.", [["verlässlich", "قابل اعتماد"], ["der Raum", "جا و فضا"]]]]},
    {"id": "student-einschreibung", "career": "student", "title": "ثبت‌نام در دانشگاه", "de": "Einschreibung an der Universität", "steps": [
        ["A1", "Ich studiere an der Universität.", "در دانشگاه درس می‌خوانم.", "فعل <b dir=\"ltr\">studieren</b> با <b dir=\"ltr\">ich</b> می‌شود <b dir=\"ltr\">studiere</b>.", [["die Universität", "دانشگاه"], ["studieren", "تحصیل کردن"]]],
        ["A2", "Ich muss mich nächste Woche für die Prüfung anmelden.", "هفته آینده باید برای امتحان ثبت‌نام کنم.", "فعل جداشدنی <b dir=\"ltr\">sich anmelden</b>؛ بخش <b dir=\"ltr\">an</b> آخر جمله می‌رود.", [["die Prüfung", "امتحان"], ["sich anmelden", "ثبت‌نام کردن"]]],
        ["B1", "Obwohl die Frist bald endet, habe ich alle Unterlagen schon abgegeben.", "با اینکه مهلت به‌زودی تمام می‌شود، همه مدارک را تحویل داده‌ام.", "<b dir=\"ltr\">obwohl</b> فعل را به آخر می‌برد و گذشته کامل با <b dir=\"ltr\">habe … abgegeben</b> ساخته می‌شود.", [["die Frist", "مهلت"], ["die Unterlagen", "مدارک"]]],
        ["B2", "Damit die Einschreibung reibungslos läuft, prüfe ich die Unterlagen vorher genau.", "برای اینکه ثبت‌نام بدون مشکل پیش برود، مدارک را قبلش دقیق بررسی می‌کنم.", "<b dir=\"ltr\">damit</b> هدف را نشان می‌دهد و <b dir=\"ltr\">reibungslos</b> یعنی «بدون گیر».", [["die Einschreibung", "ثبت‌نام دانشگاه"], ["prüfen", "بررسی کردن"]]],
        ["C1", "Eine fristgerechte Einschreibung ist Voraussetzung für die Teilnahme an den Lehrveranstaltungen.", "ثبت‌نام به‌موقع پیش‌شرط شرکت در کلاس‌های درس است.", "پیش‌نمایش C1: زبان رسمی دانشگاه و اسم‌سازی.", [["die Voraussetzung", "پیش‌شرط"], ["die Teilnahme", "شرکت"]]]]},
]
NATIVE = {
    "general": [
        ["Ich bitte um Ihre Unterstützung in dieser Angelegenheit.", "Können Sie mir da kurz helfen?", "می‌توانید در این مورد کوتاه کمکم کنید؟"],
        ["Der Termin findet am morgigen Tage statt.", "Der Termin ist morgen.", "قرار فرداست."],
        ["Ich befinde mich derzeit in einer schwierigen Situation.", "Mir geht es gerade nicht so gut.", "الان حال و روزم خیلی خوب نیست."]],
    "student": [
        ["Ich ersuche um eine Auskunft bezüglich der Prüfung.", "Ich habe eine Frage zur Prüfung.", "درباره امتحان سؤالی دارم."],
        ["Die Lehrveranstaltung beginnt um zehn Uhr.", "Die Vorlesung fängt um zehn an.", "کلاس ساعت ده شروع می‌شود."],
        ["Ich habe die Unterlagen vollständig eingereicht.", "Ich habe alles abgegeben.", "همه مدارک را تحویل داده‌ام."]],
}
COLLOC = {
    "general": [
        ["einen Termin vereinbaren", "قرار گذاشتن", "Wir vereinbaren einen Termin für Freitag.", "برای جمعه قرار می‌گذاریم."],
        ["eine Rechnung bezahlen", "صورتحساب را پرداخت کردن", "Ich bezahle die Rechnung mit Karte.", "صورتحساب را با کارت پرداخت می‌کنم."],
        ["ein Formular ausfüllen", "فرم را پر کردن", "Bitte füllen Sie das Formular aus.", "لطفاً فرم را پر کنید."],
        ["um Hilfe bitten", "کمک خواستن", "Ich bitte meinen Kollegen um Hilfe.", "از همکارم کمک می‌خواهم."]],
    "student": [
        ["sich für eine Prüfung anmelden", "برای امتحان ثبت‌نام کردن", "Ich melde mich für die Klausur an.", "برای امتحان کتبی ثبت‌نام می‌کنم."],
        ["ein Referat halten", "ارائه دادن", "Nächste Woche halte ich mein Referat.", "هفته آینده ارائه‌ام را می‌دهم."],
        ["eine Hausarbeit schreiben", "تحقیق نوشتن", "Sie schreibt eine Hausarbeit über das Thema.", "او درباره آن موضوع تحقیق می‌نویسد."],
        ["den Semesterbeitrag überweisen", "حق ترم را واریز کردن", "Ich überweise den Semesterbeitrag heute.", "حق ترم را امروز واریز می‌کنم."]],
}
IDIOMS = {
    "general": [
        ["alles in Ordnung", "همه‌چیز روبه‌راه است", "Keine Sorge, alles ist in Ordnung.", "نگران نباش، همه‌چیز روبه‌راه است.", "در گفت‌وگوی روزمره و کاری هر دو مناسب است."],
        ["kein Problem", "اشکالی ندارد", "Kein Problem, ich helfe dir gern.", "اشکالی ندارد، با کمال میل کمکت می‌کنم.", "دوستانه است؛ در نامه رسمی از آن استفاده نکن."],
        ["Schritt für Schritt", "قدم‌به‌قدم", "Wir lernen Schritt für Schritt.", "قدم‌به‌قدم یاد می‌گیریم.", "در گفتار و نوشتار هر دو کاربرد دارد."]],
    "student": [
        ["die Daumen drücken", "برای کسی آرزوی موفقیت کردن", "Ich drücke dir für die Prüfung die Daumen!", "برای امتحانت آرزوی موفقیت می‌کنم!", "محاوره‌ای و دوستانه؛ در ایمیل رسمی به استاد نه."],
        ["auf dem letzten Drücker", "در آخرین لحظه", "Er lernt immer auf dem letzten Drücker.", "او همیشه در آخرین لحظه درس می‌خواند.", "محاوره‌ای؛ برای گزارش رسمی مناسب نیست."],
        ["den Faden verlieren", "رشته کلام را گم کردن", "Beim Referat habe ich kurz den Faden verloren.", "وسط ارائه کوتاه رشته کلام را گم کردم.", "در گفت‌وگو و ارائه کاربرد دارد."]],
}
ladder_js = ("/* general-student-v1 ladder */\n"
             "CAREERS.push([\"general\",\"مسیر عمومی\"],[\"student\",\"مسیر دانشجویی\"]);\n"
             "LADDERS.push(" + ",".join(json.dumps(x, ensure_ascii=False) for x in LADDERS) + ");\n"
             "NATIVE.general=" + json.dumps(NATIVE["general"], ensure_ascii=False) + ";\n"
             "NATIVE.student=" + json.dumps(NATIVE["student"], ensure_ascii=False) + ";\n"
             "COLLOCATIONS.general=" + json.dumps(COLLOC["general"], ensure_ascii=False) + ";\n"
             "COLLOCATIONS.student=" + json.dumps(COLLOC["student"], ensure_ascii=False) + ";\n"
             "IDIOMS.general=" + json.dumps(IDIOMS["general"], ensure_ascii=False) + ";\n"
             "IDIOMS.student=" + json.dumps(IDIOMS["student"], ensure_ascii=False) + ";\n")
rep("function idiomHtml(career){", ladder_js + "function idiomHtml(career){")

P.write_text(s, encoding="utf-8")
print("applied: general", len(GENERAL[4]), "words | student", len(STUDENT[4]), "words")
