#!/usr/bin/env python3
"""نردبان جمله شغلی A1 تا C1 — قالب «یک جمله، پنج سطح».

فقط قالب از پست کانال گرفته شده؛ هر ۱۴ نردبان (۲ تا برای هر یک از
هفت مسیر شغلی) و هر ۷۰ جمله اصل و مخصوص همین اپ نوشته شده‌اند.
C1 پیش‌نمایش است، نه درس کامل؛ اپ همچنان A1 تا B2 معرفی می‌شود.
به‌علاوه برای هر مسیر: ۳ جفت «طبیعی در برابر کتابی» با آزمون و
۴ ترکیب فعلی شغلی با مثال و ذخیره در جعبه مرور. Idempotent.
"""
import pathlib

root = pathlib.Path(__file__).parent
p = root / "index.html"
s = p.read_text(encoding="utf-8")
if "ladder-v1" in s:
    print("already built")
    raise SystemExit

CSS = r"""
/* ladder-v1-css */
.ladder-chips{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
.ladder-chip{border:1px solid var(--line);background:var(--surface);color:inherit;border-radius:999px;padding:8px 14px;font:inherit;font-weight:700;cursor:pointer}
.ladder-chip[aria-pressed="true"]{background:#0b2a3f;color:#fbbf24;border-color:#0b2a3f}
.ladder-tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}
.ladder-prog{height:10px;background:var(--surface2);border:1px solid var(--line);border-radius:999px;overflow:hidden;margin:8px 0 14px}
.ladder-prog i{display:block;height:100%;background:#d97706;border-radius:999px;transition:width .3s}
.ladder-steps{display:grid;gap:12px}
.ladder-step{position:relative;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:15px 16px 13px;line-height:1.9}
.ladder-step.done{border-color:#15803d}
.ladder-lv{display:inline-block;border-radius:999px;padding:1px 12px;font-weight:900;font-size:.85rem;color:#fff;vertical-align:2px}
.lv-A1{background:#16a34a}.lv-A2{background:#ca8a04}.lv-B1{background:#ea580c}.lv-B2{background:#2563eb}.lv-C1{background:#7c3aed}
.ladder-de{font-size:calc(1.08rem * var(--lesson-fs,1));font-weight:700;line-height:1.75;margin:8px 0 2px;text-align:left}
.ladder-fa{color:var(--muted);margin:2px 0}
.ladder-note{background:var(--surface2);border:1px solid var(--line);border-radius:12px;padding:8px 12px;margin:8px 0;font-size:.95rem}
.ladder-note{direction:rtl;text-align:right}
.ladder-note b[dir="ltr"]{unicode-bidi:isolate;direction:ltr;display:inline-block}
.ladder-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.ladder-vocab{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.ladder-word{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);background:var(--surface2);border-radius:999px;padding:4px 6px 4px 12px;font-size:.92rem}
.ladder-word b[dir="ltr"]{unicode-bidi:embed}
.ladder-save{border:1px solid var(--line);background:var(--surface);color:inherit;border-radius:999px;min-width:30px;min-height:30px;font:inherit;font-weight:800;cursor:pointer}
.ladder-save.saved{background:#0b2a3f;color:#fbbf24;border-color:#0b2a3f}
.ladder-quiz{margin-top:20px}
.ladder-q{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin:10px 0;line-height:1.9}
.ladder-opt{display:block;width:100%;text-align:left;border:1px solid var(--line);background:var(--surface2);color:inherit;border-radius:12px;padding:10px 14px;margin:8px 0;font:inherit;cursor:pointer;line-height:1.7}
.ladder-opt.right{border-color:#15803d;background:rgba(21,128,61,.12)}
.ladder-opt.wrong{border-color:#dc2626;background:rgba(220,38,38,.1)}
.ladder-fb{font-weight:800;margin-top:6px}

/* ladder-extra-v1-css */
.ladder-sec{margin-top:22px}
.ladder-pair{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin:10px 0;line-height:1.9}
.ladder-tag{display:inline-block;border-radius:999px;padding:0 10px;font-size:.8rem;font-weight:900;vertical-align:2px}
.tag-book{background:#e0e7ff;color:#3730a3}.tag-native{background:#dcfce7;color:#166534}
.ladder-pair .ladder-de{margin:4px 0}
.ladder-colloc{display:grid;gap:10px}
.ladder-col{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:13px 16px;line-height:1.9}
.ladder-col .col-head{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between}
.ladder-col .col-de{font-weight:900;font-size:calc(1.02rem * var(--lesson-fs,1))}
/* /ladder-v1-css */
"""
assert "</style>" in s
s = s.replace("</style>", CSS + "</style>", 1)

HTML = r'''
<!-- ladder-v1-html -->
<div id="ladderView" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="ladderBack" type="button">→ برگشت به تمرین‌ها</button>
<div class="lesson-head"><h2>نردبان جمله شغلی</h2><div class="de" dir="ltr">Ein Satz von A1 bis C1</div>
<p>یک جمله از شغل خودت، در پنج سطح: از جمله ساده A1 تا جمله پیچیده C1. هر پله یک چیز تازه اضافه می‌کند؛ نکته‌اش زیر جمله آمده. بلند بخوان، گوش کن و وقتی تمرینش کردی تیک بزن. پله C1 فقط پیش‌نمایش است تا ببینی راه به کجا می‌رسد؛ درس کامل اپ تا B2 است.</p></div>
<section class="p0-card" aria-label="نردبان جمله شغلی"><div id="ladderBody"></div></section>
</div></div>
<!-- /ladder-v1-html -->
'''
anchor = '<div id="practiceView" class="hidden">'
assert anchor in s
s = s.replace(anchor, HTML + anchor, 1)

# showOnly: نمای تازه را بشناسد
old_views = '"newsView","p0SpeakingView","missionView","storyView"]'
assert old_views in s
s = s.replace(old_views, '"newsView","p0SpeakingView","missionView","storyView","ladderView"]', 1)
old_nav = 'missionView:"navPractice",storyView:"navPractice"}'
assert old_nav in s
s = s.replace(old_nav, 'missionView:"navPractice",storyView:"navPractice",ladderView:"navPractice"}', 1)

JS = r'''
<script>
/* ladder-v1: نردبان جمله شغلی A1 تا C1 — ۱۴ نردبان اصل، ۲ تا برای هر مسیر.
   فقط قالب «یک جمله در پنج سطح» گرفته شده؛ هیچ جمله‌ای از کانال کپی نشده است. */
(function(){
"use strict";
var CAREERS=[["rail","راه‌آهن"],["pflege","پرستاری و پزشکی"],["it","فناوری اطلاعات"],
 ["design","طراحی طلا و جواهر"],["bau","معماری و عمران"],["service","خدمات و فروش"],["holz","چوب و نجاری"]];
/* هر پله: [سطح، آلمانی، فارسی، نکته، [[واژه، معنی],...]] */
var LADDERS=[
{id:"rail-help",career:"rail",title:"کمک به مسافر",de:"Fahrgästen helfen",steps:[
["A1","Ich helfe den Fahrgästen im Zug.","در قطار به مسافران کمک می‌کنم.","فعل <b dir=\"ltr\">helfen</b> با داتیو می‌آید: <b dir=\"ltr\">den Fahrgästen</b>.",[["der Fahrgast","مسافر"],["helfen","کمک کردن"]]],
["A2","Ich helfe den Fahrgästen, weil viele ihren Platz nicht finden.","به مسافران کمک می‌کنم، چون خیلی‌ها صندلی‌شان را پیدا نمی‌کنند.","با <b dir=\"ltr\">weil</b> فعل جمله دوم به آخر می‌رود: <b dir=\"ltr\">finden</b>.",[["der Platz","صندلی/جا"],["finden","پیدا کردن"]]],
["B1","Obwohl der Zug voll ist, bleibe ich ruhig und helfe den Fahrgästen, damit sie ihren Platz schnell finden.","با اینکه قطار پر است، آرام می‌مانم و به مسافران کمک می‌کنم تا صندلی‌شان را سریع پیدا کنند.","<b dir=\"ltr\">obwohl</b> یعنی «با اینکه» و <b dir=\"ltr\">damit</b> یعنی «تا اینکه»؛ هر دو فعل را به آخر می‌برند.",[["ruhig bleiben","آرام ماندن"],["voll","پر"]]],
["B2","Auch wenn der Zug stark ausgelastet ist, ist es meine Aufgabe, den Fahrgästen ruhig zu helfen und mögliche Konflikte früh zu vermeiden.","حتی اگر قطار خیلی پر باشد، وظیفه‌ام این است که با آرامش به مسافران کمک کنم و از درگیری‌های احتمالی زود جلوگیری کنم.","ساختار رسمی B2: <b dir=\"ltr\">es ist meine Aufgabe, … zu</b> یعنی «وظیفه‌ام این است که…».",[["die Aufgabe","وظیفه"],["vermeiden","جلوگیری کردن"]]],
["C1","Entscheidend ist nicht nur, dass Fahrgäste ihren Platz finden, sondern auch, dass sie sich während der gesamten Fahrt sicher und gut betreut fühlen.","مهم فقط این نیست که مسافران صندلی‌شان را پیدا کنند، بلکه این هم هست که در تمام سفر احساس امنیت و رسیدگی خوب داشته باشند.","<b dir=\"ltr\">nicht nur …, sondern auch …</b> یعنی «نه‌تنها… بلکه…»؛ جمله C1 دو بخش را با هم مقایسه می‌کند.",[["entscheidend","تعیین‌کننده/مهم"],["betreut","رسیدگی‌شده"]]]]},
{id:"rail-depart",career:"rail",title:"حرکت به‌موقع",de:"Pünktliche Abfahrt",steps:[
["A1","Der Zug fährt pünktlich ab.","قطار سر وقت حرکت می‌کند.","<b dir=\"ltr\">abfahren</b> جداشدنی است: <b dir=\"ltr\">fährt … ab</b>.",[["pünktlich","سر وقت"],["abfahren","حرکت کردن"]]],
["A2","Der Zug fährt pünktlich ab, wenn alle Türen geschlossen sind.","قطار سر وقت حرکت می‌کند، وقتی همهٔ درها بسته‌اند.","با <b dir=\"ltr\">wenn</b> فعل به آخر می‌رود: <b dir=\"ltr\">sind</b>.",[["die Tür","در"],["geschlossen","بسته"]]],
["B1","Bevor der Zug abfährt, prüfe ich die Türen, damit niemand gefährdet wird.","قبل از حرکت قطار، درها را بررسی می‌کنم تا کسی در خطر نباشد.","<b dir=\"ltr\">bevor</b> یعنی «قبل از اینکه»؛ <b dir=\"ltr\">gefährdet wird</b> مجهول است.",[["prüfen","بررسی کردن"],["gefährdet","در خطر"]]],
["B2","Eine pünktliche Abfahrt setzt voraus, dass alle Sicherheitsprüfungen abgeschlossen sind und keine Tür blockiert ist.","حرکت به‌موقع مستلزم این است که همهٔ بررسی‌های ایمنی تمام شده باشد و هیچ دری گیر نکرده باشد.","<b dir=\"ltr\">voraussetzen, dass …</b> یعنی «مستلزم این بودن که…»؛ زبان رسمی B2.",[["die Abfahrt","حرکت/عزیمت"],["die Sicherheitsprüfung","بررسی ایمنی"]]],
["C1","Pünktlichkeit entsteht nicht allein durch einen guten Fahrplan, sondern vor allem dadurch, dass Sicherheit, Kommunikation und Abläufe reibungslos ineinandergreifen.","وقت‌شناسی فقط با یک برنامهٔ خوب ساخته نمی‌شود، بلکه بیشتر از این راه که ایمنی، ارتباط و روندها بدون اصطکاک در هم چفت شوند.","<b dir=\"ltr\">dadurch, dass …</b> یعنی «از این راه که…»؛ اسم‌سازی <b dir=\"ltr\">Pünktlichkeit</b> از صفت ساخته شده.",[["der Fahrplan","برنامه حرکت"],["reibungslos","بدون اصطکاک"]]]]},
{id:"pflege-care",career:"pflege",title:"مراقبت از بیمار",de:"Patienten pflegen",steps:[
["A1","Ich pflege kranke Menschen im Krankenhaus.","در بیمارستان از آدم‌های بیمار مراقبت می‌کنم.","<b dir=\"ltr\">pflegen</b> با آکوزاتیو می‌آید: <b dir=\"ltr\">kranke Menschen</b>.",[["pflegen","مراقبت کردن"],["das Krankenhaus","بیمارستان"]]],
["A2","Ich pflege kranke Menschen, weil sie Hilfe im Alltag brauchen.","از بیماران مراقبت می‌کنم، چون در زندگی روزمره به کمک نیاز دارند.","<b dir=\"ltr\">brauchen</b> یعنی «نیاز داشتن» و فعل <b dir=\"ltr\">weil</b> به آخر می‌رود.",[["der Alltag","زندگی روزمره"],["brauchen","نیاز داشتن"]]],
["B1","Obwohl die Arbeit anstrengend ist, nehme ich mir Zeit für jeden Patienten, damit er sich sicher fühlt.","با اینکه کار خسته‌کننده است، برای هر بیمار وقت می‌گذارم تا احساس امنیت کند.","<b dir=\"ltr\">sich Zeit nehmen für</b> یعنی «برای کسی وقت گذاشتن».",[["anstrengend","خسته‌کننده"],["sich sicher fühlen","احساس امنیت کردن"]]],
["B2","Gute Pflege bedeutet, medizinische Aufgaben zuverlässig zu erledigen und gleichzeitig auf die Bedürfnisse der Patienten einzugehen.","مراقبت خوب یعنی کارهای پزشکی را قابل‌اعتماد انجام دادن و هم‌زمان به نیازهای بیماران توجه کردن.","<b dir=\"ltr\">bedeutet, … zu</b> و <b dir=\"ltr\">eingehen auf</b> یعنی «توجه کردن به».",[["zuverlässig","قابل اعتماد"],["das Bedürfnis","نیاز"]]],
["C1","Professionelle Pflege verbindet fachliche Kompetenz mit Empathie, weil Heilung nicht nur vom Körper, sondern auch vom Vertrauen des Patienten abhängt.","مراقبت حرفه‌ای تخصص را با همدلی پیوند می‌دهد، چون بهبودی نه‌تنها به بدن، بلکه به اعتماد بیمار هم بستگی دارد.","<b dir=\"ltr\">abhängen von</b> یعنی «بستگی داشتن به»؛ در C1 دلیل عمیق‌تر می‌شود.",[["die Empathie","همدلی"],["das Vertrauen","اعتماد"]]]]},
{id:"pflege-blood",career:"pflege",title:"فشار خون",de:"Blutdruck messen",steps:[
["A1","Ich messe den Blutdruck.","فشار خون را اندازه می‌گیرم.","<b dir=\"ltr\">der Blutdruck</b> در آکوزاتیو می‌شود <b dir=\"ltr\">den Blutdruck</b>.",[["der Blutdruck","فشار خون"],["messen","اندازه گرفتن"]]],
["A2","Ich messe den Blutdruck, bevor der Arzt kommt.","قبل از آمدن پزشک، فشار خون را اندازه می‌گیرم.","<b dir=\"ltr\">bevor</b> یعنی «قبل از اینکه» و فعل را به آخر می‌برد.",[["der Arzt","پزشک"],["bevor","قبل از اینکه"]]],
["B1","Wenn der Blutdruck zu hoch ist, informiere ich sofort die Ärztin, damit sie den Patienten untersuchen kann.","اگر فشار خون خیلی بالا باشد، فوراً به پزشک خبر می‌دهم تا بتواند بیمار را معاینه کند.","<b dir=\"ltr\">damit … kann</b>: فعل وجهی در جمله هدف به آخر می‌رود.",[["untersuchen","معاینه کردن"],["sofort","فوراً"]]],
["B2","Auffällige Werte müssen dokumentiert und zeitnah weitergegeben werden, damit keine wichtige Information verloren geht.","مقادیر غیرعادی باید ثبت و به‌موقع منتقل شوند تا هیچ اطلاعات مهمی گم نشود.","مجهول با فعل وجهی: <b dir=\"ltr\">müssen … dokumentiert werden</b>.",[["der Wert","مقدار/عدد"],["dokumentieren","ثبت کردن"]]],
["C1","Eine sorgfältige Dokumentation ist unverzichtbar, weil sie die Grundlage dafür bildet, Veränderungen früh zu erkennen und angemessen darauf zu reagieren.","ثبت دقیق واجب است، چون پایه‌ای است برای اینکه تغییرات زود شناخته شوند و واکنش مناسب نشان داده شود.","<b dir=\"ltr\">die Grundlage dafür bilden, … zu</b> ساختار رسمی C1 است.",[["sorgfältig","دقیق/با دقت"],["unverzichtbar","واجب/ناگزیر"]]]]},
{id:"it-problem",career:"it",title:"حل مشکل کامپیوتر",de:"Probleme lösen",steps:[
["A1","Ich löse Probleme am Computer.","مشکل‌های کامپیوتر را حل می‌کنم.","<b dir=\"ltr\">lösen</b> یعنی «حل کردن»؛ جمع <b dir=\"ltr\">Probleme</b> بدون آرتیکل آمده.",[["lösen","حل کردن"],["das Problem","مشکل"]]],
["A2","Ich löse Probleme am Computer, weil unsere Kunden schnell Hilfe brauchen.","مشکل‌های کامپیوتر را حل می‌کنم، چون مشتری‌هایمان سریع به کمک نیاز دارند.","با <b dir=\"ltr\">weil</b> فعل <b dir=\"ltr\">brauchen</b> به آخر رفته است.",[["der Kunde","مشتری"],["die Hilfe","کمک"]]],
["B1","Wenn ein Programm nicht funktioniert, prüfe ich zuerst die Fehlermeldung, damit ich die Ursache schneller finde.","وقتی برنامه‌ای کار نمی‌کند، اول پیام خطا را بررسی می‌کنم تا علت را سریع‌تر پیدا کنم.","<b dir=\"ltr\">zuerst</b> یعنی «اول»؛ <b dir=\"ltr\">damit</b> هدف را می‌گوید.",[["die Fehlermeldung","پیام خطا"],["die Ursache","علت"]]],
["B2","Statt sofort alles neu zu installieren, analysiere ich den Fehler systematisch und dokumentiere jeden Schritt.","به‌جای اینکه فوراً همه‌چیز را از نو نصب کنم، خطا را نظام‌مند تحلیل و هر قدم را ثبت می‌کنم.","<b dir=\"ltr\">statt … zu</b> یعنی «به‌جای اینکه…».",[["systematisch","نظام‌مند"],["der Schritt","قدم/مرحله"]]],
["C1","Nachhaltige Lösungen entstehen, wenn man nicht nur Symptome beseitigt, sondern die eigentliche Ursache versteht und künftige Fehler von vornherein verhindert.","راه‌حل‌های پایدار وقتی ساخته می‌شوند که آدم نه‌تنها نشانه‌ها را حذف کند، بلکه علت اصلی را بفهمد و خطاهای آینده را از همان اول جلوگیری کند.","<b dir=\"ltr\">von vornherein</b> یعنی «از همان اول»؛ جمله C1 نگاه بلندمدت دارد.",[["nachhaltig","پایدار"],["verhindern","جلوگیری کردن"]]]]},
{id:"it-backup",career:"it",title:"پشتیبان داده‌ها",de:"Daten sichern",steps:[
["A1","Ich sichere die Daten.","داده‌ها را ذخیره/پشتیبان می‌گیرم.","<b dir=\"ltr\">sichern</b> یعنی «امن نگه داشتن، پشتیبان گرفتن».",[["die Daten","داده‌ها"],["sichern","پشتیبان گرفتن"]]],
["A2","Ich sichere die Daten jeden Abend, damit nichts verloren geht.","هر شب از داده‌ها پشتیبان می‌گیرم تا چیزی گم نشود.","<b dir=\"ltr\">jeden Abend</b> یعنی «هر شب»؛ <b dir=\"ltr\">verloren gehen</b> یعنی «گم شدن».",[["jeden Abend","هر شب"],["verloren gehen","گم شدن"]]],
["B1","Obwohl das Backup automatisch läuft, kontrolliere ich regelmäßig, ob alle Dateien vollständig gespeichert wurden.","با اینکه پشتیبان‌گیری خودکار انجام می‌شود، مرتب بررسی می‌کنم که آیا همهٔ فایل‌ها کامل ذخیره شده‌اند یا نه.","<b dir=\"ltr\">ob</b> یعنی «آیا» در جمله وابسته؛ <b dir=\"ltr\">gespeichert wurden</b> مجهول گذشته است.",[["regelmäßig","مرتب"],["die Datei","فایل"]]],
["B2","Regelmäßige Backups sind unverzichtbar, weil ein technischer Defekt sonst zu erheblichen Datenverlusten führen könnte.","پشتیبان‌گیری مرتب واجب است، چون وگرنه یک خرابی فنی می‌تواند به از دست رفتن زیاد داده‌ها منجر شود.","<b dir=\"ltr\">könnte</b> یعنی «می‌تواند» به شکل احتمالی؛ <b dir=\"ltr\">führen zu</b> یعنی «منجر شدن به».",[["der Defekt","خرابی"],["der Datenverlust","از دست رفتن داده"]]],
["C1","Eine durchdachte Sicherungsstrategie schützt nicht nur vor Datenverlust, sondern stellt auch sicher, dass ein Unternehmen nach einem Zwischenfall schnell wieder arbeitsfähig ist.","یک راهبرد سنجیدهٔ پشتیبان‌گیری نه‌تنها از از دست رفتن داده محافظت می‌کند، بلکه تضمین می‌کند شرکت بعد از یک حادثه سریع دوباره بتواند کار کند.","<b dir=\"ltr\">sicherstellen, dass …</b> یعنی «تضمین کردن که…».",[["durchdacht","سنجیده"],["der Zwischenfall","حادثه/رویداد"]]]]},
{id:"design-ring",career:"design",title:"طراحی انگشتر",de:"Einen Ring entwerfen",steps:[
["A1","Ich entwerfe einen Ring aus Gold.","یک انگشتر از طلا طراحی می‌کنم.","<b dir=\"ltr\">aus Gold</b> یعنی «از طلا»؛ <b dir=\"ltr\">einen Ring</b> آکوزاتیو است.",[["entwerfen","طراحی کردن"],["das Gold","طلا"]]],
["A2","Ich entwerfe einen Ring, der genau zum Stil der Kundin passt.","انگشتری طراحی می‌کنم که دقیقاً با سبک مشتری جور باشد.","جمله موصولی با <b dir=\"ltr\">der</b> چون <b dir=\"ltr\">Ring</b> مذکر است.",[["der Stil","سبک"],["passen zu","جور بودن با"]]],
["B1","Bevor ich mit der Arbeit beginne, bespreche ich mit der Kundin, welche Form und welcher Stein ihr gefallen.","قبل از شروع کار، با مشتری صحبت می‌کنم که چه فرمی و چه سنگی را دوست دارد.","سؤال غیرمستقیم: <b dir=\"ltr\">welche Form … ihr gefallen</b>، فعل به آخر می‌رود.",[["besprechen","صحبت/مشورت کردن"],["der Stein","سنگ"]]],
["B2","Ein gelungener Entwurf verbindet die Wünsche der Kundin mit handwerklicher Präzision und einem zeitlosen Design.","یک طرح موفق، خواسته‌های مشتری را با دقت صنایع‌دستی و طراحی ماندگار پیوند می‌دهد.","<b dir=\"ltr\">verbinden mit</b> یعنی «پیوند دادن با»؛ <b dir=\"ltr\">zeitlos</b> یعنی «ماندگار/بی‌زمان».",[["der Entwurf","طرح"],["die Präzision","دقت"]]],
["C1","Schmuck ist dann besonders wertvoll, wenn er nicht nur schön aussieht, sondern auch eine persönliche Geschichte erzählt, die über Jahre hinweg bedeutsam bleibt.","جواهر وقتی به‌ویژه ارزشمند است که نه‌تنها زیبا دیده شود، بلکه داستان شخصی‌ای هم تعریف کند که سال‌ها معنادار بماند.","دو جمله وابسته پشت هم: <b dir=\"ltr\">wenn …</b> و جمله موصولی <b dir=\"ltr\">die … bleibt</b>.",[["wertvoll","ارزشمند"],["bedeutsam","معنادار"]]]]},
{id:"design-size",career:"design",title:"اندازه انگشتر",de:"Die Ringgröße",steps:[
["A1","Der Ring ist zu eng.","انگشتر خیلی تنگ است.","<b dir=\"ltr\">zu eng</b> یعنی «بیش از حد تنگ».",[["eng","تنگ"],["der Ring","انگشتر"]]],
["A2","Der Ring ist zu eng, deshalb mache ich ihn etwas weiter.","انگشتر خیلی تنگ است، برای همین کمی گشادترش می‌کنم.","<b dir=\"ltr\">deshalb</b> یعنی «برای همین» و بعدش فعل دوم جمله می‌آید: <b dir=\"ltr\">mache ich</b>.",[["deshalb","برای همین"],["weiter","گشادتر"]]],
["B1","Wenn der Ring zu eng ist, erweitere ich ihn vorsichtig, damit der Stein nicht beschädigt wird.","اگر انگشتر خیلی تنگ باشد، با احتیاط گشادش می‌کنم تا سنگ آسیب نبیند.","<b dir=\"ltr\">beschädigt wird</b> مجهول است: «آسیب دیده شود».",[["vorsichtig","با احتیاط"],["beschädigen","آسیب زدن"]]],
["B2","Die Größe muss sorgfältig angepasst werden, weil selbst kleine Veränderungen die Stabilität des Rings beeinflussen können.","اندازه باید با دقت تنظیم شود، چون حتی تغییرات کوچک می‌توانند پایداری انگشتر را تحت تأثیر قرار دهند.","مجهول با وجهی <b dir=\"ltr\">muss … angepasst werden</b> و گنیتیو <b dir=\"ltr\">des Rings</b>.",[["anpassen","تنظیم کردن"],["die Stabilität","پایداری"]]],
["C1","Präzision ist in diesem Handwerk entscheidend, da bereits Abweichungen von wenigen Zehntelmillimetern darüber entscheiden können, ob ein Stück bequem sitzt oder nicht.","دقت در این حرفه تعیین‌کننده است، چون حتی انحراف چند دهم میلی‌متر می‌تواند تعیین کند که یک قطعه راحت بنشیند یا نه.","<b dir=\"ltr\">da</b> در زبان رسمی یعنی «چون»؛ <b dir=\"ltr\">darüber entscheiden, ob …</b> یعنی «تعیین کردن که آیا…».",[["das Handwerk","حرفه دستی"],["die Abweichung","انحراف"]]]]},
{id:"bau-house",career:"bau",title:"طراحی خانه",de:"Ein Haus planen",steps:[
["A1","Ich plane ein Haus für eine Familie.","برای یک خانواده خانه‌ای طراحی می‌کنم.","<b dir=\"ltr\">für</b> با آکوزاتیو می‌آید: <b dir=\"ltr\">für eine Familie</b>.",[["planen","برنامه‌ریزی/طراحی کردن"],["die Familie","خانواده"]]],
["A2","Ich plane ein Haus, das viel Licht und einen kleinen Garten hat.","خانه‌ای طراحی می‌کنم که نور زیاد و باغ کوچکی دارد.","جمله موصولی با <b dir=\"ltr\">das</b> چون <b dir=\"ltr\">Haus</b> خنثی است.",[["das Licht","نور"],["der Garten","باغ"]]],
["B1","Obwohl das Grundstück klein ist, plane ich helle Räume, damit sich die Familie wohlfühlt.","با اینکه زمین کوچک است، فضاهای روشن طراحی می‌کنم تا خانواده احساس راحتی کند.","<b dir=\"ltr\">sich wohlfühlen</b> یعنی «احساس راحتی کردن».",[["das Grundstück","زمین/قطعه"],["hell","روشن"]]],
["B2","Bei der Planung müssen sowohl die Kosten als auch die gesetzlichen Vorschriften berücksichtigt werden.","در طراحی باید هم هزینه‌ها و هم مقررات قانونی در نظر گرفته شوند.","<b dir=\"ltr\">sowohl … als auch …</b> یعنی «هم… و هم…»؛ جمله مجهول است.",[["die Kosten","هزینه‌ها"],["die Vorschrift","مقررات"]]],
["C1","Gute Architektur entsteht, wenn Funktionalität, Nachhaltigkeit und Ästhetik nicht gegeneinander ausgespielt werden, sondern sich gegenseitig ergänzen.","معماری خوب وقتی ساخته می‌شود که کارکرد، پایداری و زیبایی روبه‌روی هم گذاشته نشوند، بلکه همدیگر را کامل کنند.","<b dir=\"ltr\">sich gegenseitig ergänzen</b> یعنی «همدیگر را کامل کردن».",[["die Nachhaltigkeit","پایداری"],["die Ästhetik","زیبایی‌شناسی"]]]]},
{id:"bau-safety",career:"bau",title:"ایمنی کارگاه",de:"Sicherheit auf der Baustelle",steps:[
["A1","Die Baustelle muss sicher sein.","کارگاه باید امن باشد.","<b dir=\"ltr\">muss … sein</b>: فعل وجهی و مصدر در آخر.",[["die Baustelle","کارگاه ساختمانی"],["sicher","امن"]]],
["A2","Alle Arbeiter tragen einen Helm, weil auf der Baustelle Gefahren entstehen können.","همهٔ کارگرها کلاه ایمنی می‌پوشند، چون در کارگاه خطر می‌تواند پیش بیاید.","در جمله <b dir=\"ltr\">weil</b> فعل وجهی <b dir=\"ltr\">können</b> به آخر می‌رود.",[["der Helm","کلاه ایمنی"],["die Gefahr","خطر"]]],
["B1","Bevor die Arbeit beginnt, prüfe ich, ob alle Gerüste stabil und die Wege frei sind.","قبل از شروع کار بررسی می‌کنم که آیا همهٔ داربست‌ها پایدار و مسیرها آزادند یا نه.","<b dir=\"ltr\">ob</b> سؤال غیرمستقیم «آیا» است.",[["das Gerüst","داربست"],["stabil","پایدار"]]],
["B2","Sicherheitsmängel müssen sofort behoben werden, damit niemand verletzt wird und die Arbeit nicht unterbrochen werden muss.","نقص‌های ایمنی باید فوراً برطرف شوند تا کسی آسیب نبیند و کار مجبور به توقف نشود.","دو مجهول در یک جمله: <b dir=\"ltr\">behoben werden</b> و <b dir=\"ltr\">verletzt wird</b>.",[["der Mangel","نقص"],["beheben","برطرف کردن"]]],
["C1","Eine konsequente Sicherheitskultur zeigt sich nicht in Vorschriften allein, sondern darin, dass jeder im Team Verantwortung übernimmt und Risiken offen anspricht.","فرهنگ ایمنی جدی فقط در مقررات دیده نمی‌شود، بلکه در این است که هر کس در تیم مسئولیت بپذیرد و خطرها را آشکارا مطرح کند.","<b dir=\"ltr\">sich zeigen in … darin, dass …</b> ساختار رسمی C1 است.",[["die Verantwortung","مسئولیت"],["das Risiko","ریسک/خطر"]]]]},
{id:"service-advice",career:"service",title:"مشاوره به مشتری",de:"Kunden beraten",steps:[
["A1","Ich berate die Kunden im Geschäft.","در فروشگاه به مشتری‌ها مشاوره می‌دهم.","<b dir=\"ltr\">beraten</b> یعنی «مشاوره دادن».",[["beraten","مشاوره دادن"],["das Geschäft","فروشگاه"]]],
["A2","Ich berate die Kunden freundlich, damit sie das passende Produkt finden.","با مهربانی به مشتری‌ها مشاوره می‌دهم تا محصول مناسب را پیدا کنند.","<b dir=\"ltr\">passend</b> یعنی «مناسب».",[["freundlich","مهربان"],["das Produkt","محصول"]]],
["B1","Obwohl viele Kunden es eilig haben, nehme ich mir Zeit und erkläre ihnen die Unterschiede.","با اینکه خیلی از مشتری‌ها عجله دارند، وقت می‌گذارم و تفاوت‌ها را برایشان توضیح می‌دهم.","<b dir=\"ltr\">es eilig haben</b> یعنی «عجله داشتن»؛ <b dir=\"ltr\">ihnen</b> داتیو جمع است.",[["eilig","با عجله"],["der Unterschied","تفاوت"]]],
["B2","Gute Beratung bedeutet, die Bedürfnisse der Kunden zu verstehen, statt ihnen einfach das teuerste Produkt zu verkaufen.","مشاوره خوب یعنی نیازهای مشتری‌ها را فهمیدن، به‌جای اینکه ساده گران‌ترین محصول را به آن‌ها بفروشی.","<b dir=\"ltr\">statt … zu</b> یعنی «به‌جای اینکه…»؛ <b dir=\"ltr\">das teuerste</b> برترین صفت است.",[["die Beratung","مشاوره"],["teuer","گران"]]],
["C1","Kunden kommen nicht nur wegen eines Produkts zurück, sondern weil sie sich ernst genommen und kompetent beraten fühlen.","مشتری‌ها نه‌تنها به خاطر یک محصول برمی‌گردند، بلکه چون احساس می‌کنند جدی گرفته شده‌اند و مشاورهٔ شایسته گرفته‌اند.","<b dir=\"ltr\">wegen</b> با گنیتیو: <b dir=\"ltr\">wegen eines Produkts</b>.",[["ernst nehmen","جدی گرفتن"],["kompetent","شایسته/متخصص"]]]]},
{id:"service-bill",career:"service",title:"صورتحساب اشتباه",de:"Die falsche Rechnung",steps:[
["A1","Die Rechnung ist falsch.","صورتحساب اشتباه است.","<b dir=\"ltr\">falsch</b> یعنی «اشتباه».",[["die Rechnung","صورتحساب"],["falsch","اشتباه"]]],
["A2","Entschuldigung, die Rechnung ist falsch; ich prüfe sie sofort.","ببخشید، صورتحساب اشتباه است؛ فوراً بررسی‌اش می‌کنم.","<b dir=\"ltr\">sie</b> به <b dir=\"ltr\">die Rechnung</b> برمی‌گردد.",[["die Entschuldigung","عذرخواهی"],["sofort","فوراً"]]],
["B1","Wenn ein Fehler auf der Rechnung ist, korrigiere ich ihn sofort und entschuldige mich beim Gast.","اگر روی صورتحساب اشتباهی باشد، فوراً اصلاحش می‌کنم و از مهمان عذرخواهی می‌کنم.","<b dir=\"ltr\">sich entschuldigen bei</b> یعنی «از کسی عذرخواهی کردن».",[["der Fehler","اشتباه"],["der Gast","مهمان"]]],
["B2","Fehler sollten offen angesprochen und zügig korrigiert werden, damit das Vertrauen der Gäste erhalten bleibt.","اشتباه‌ها باید آشکارا مطرح و سریع اصلاح شوند تا اعتماد مهمان‌ها حفظ شود.","<b dir=\"ltr\">sollten … korrigiert werden</b> مجهول با وجهی است.",[["offen","آشکارا/صادقانه"],["erhalten bleiben","حفظ شدن"]]],
["C1","Entscheidend ist nicht, ob ein Fehler passiert, sondern wie professionell und ehrlich man damit umgeht.","مهم این نیست که اشتباهی پیش بیاید یا نه، بلکه این است که آدم چقدر حرفه‌ای و صادقانه با آن برخورد کند.","<b dir=\"ltr\">umgehen mit</b> یعنی «برخورد کردن با»؛ <b dir=\"ltr\">damit</b> یعنی «با آن».",[["ehrlich","صادقانه"],["umgehen mit","برخورد کردن با"]]]]},
{id:"holz-table",career:"holz",title:"ساختن میز",de:"Einen Tisch bauen",steps:[
["A1","Ich baue einen Tisch aus Eichenholz.","میزی از چوب بلوط می‌سازم.","<b dir=\"ltr\">aus</b> با داتیو می‌آید: <b dir=\"ltr\">aus Eichenholz</b>.",[["bauen","ساختن"],["das Eichenholz","چوب بلوط"]]],
["A2","Ich baue einen Tisch, der stabil und leicht zu pflegen ist.","میزی می‌سازم که پایدار و نگهداری‌اش آسان باشد.","<b dir=\"ltr\">leicht zu pflegen</b> یعنی «نگهداری آسان».",[["stabil","پایدار"],["pflegen","نگهداری کردن"]]],
["B1","Bevor ich das Holz schneide, messe ich alles genau, damit später nichts wackelt.","قبل از بریدن چوب، همه‌چیز را دقیق اندازه می‌گیرم تا بعداً چیزی لق نزند.","<b dir=\"ltr\">wackeln</b> یعنی «لق زدن».",[["schneiden","بریدن"],["genau","دقیق"]]],
["B2","Die Oberfläche muss sorgfältig geschliffen und geölt werden, damit das Holz geschützt bleibt und seine Maserung sichtbar wird.","سطح باید با دقت سنباده و روغن‌کاری شود تا چوب محافظت‌شده بماند و رگه‌هایش دیده شود.","دو مجهول: <b dir=\"ltr\">geschliffen und geölt werden</b>.",[["die Oberfläche","سطح"],["schleifen","سنباده زدن"]]],
["C1","Ein handgefertigtes Möbelstück überzeugt nicht allein durch sein Aussehen, sondern durch die Sorgfalt, mit der jedes Detail gearbeitet wurde.","یک قطعه مبلمان دست‌ساز نه‌تنها با ظاهرش، بلکه با دقتی که هر جزئیاتش ساخته شده، قانع‌کننده است.","جمله موصولی با حرف اضافه: <b dir=\"ltr\">mit der … gearbeitet wurde</b>.",[["handgefertigt","دست‌ساز"],["die Sorgfalt","دقت/وسواس"]]]]},
{id:"holz-dry",career:"holz",title:"چوب خشک",de:"Trockenes Holz",steps:[
["A1","Das Holz ist noch feucht.","چوب هنوز خیس/مرطوب است.","<b dir=\"ltr\">noch</b> یعنی «هنوز».",[["feucht","مرطوب"],["das Holz","چوب"]]],
["A2","Das Holz muss trocknen, bevor ich es verarbeite.","چوب باید خشک شود، قبل از اینکه رویش کار کنم.","<b dir=\"ltr\">verarbeiten</b> یعنی «پردازش/کار کردن روی ماده».",[["trocknen","خشک شدن"],["verarbeiten","کار کردن روی"]]],
["B1","Wenn das Holz zu feucht ist, kann es sich später verziehen und Risse bekommen.","اگر چوب خیلی مرطوب باشد، بعداً می‌تواند تاب بردارد و ترک بخورد.","<b dir=\"ltr\">sich verziehen</b> یعنی «تاب برداشتن».",[["sich verziehen","تاب برداشتن"],["der Riss","ترک"]]],
["B2","Die Holzfeuchtigkeit sollte vor der Verarbeitung gemessen werden, weil sie die Stabilität des fertigen Möbels beeinflusst.","رطوبت چوب باید قبل از کار اندازه گرفته شود، چون بر پایداری مبلمان آماده اثر می‌گذارد.","<b dir=\"ltr\">beeinflussen</b> یعنی «اثر گذاشتن بر».",[["die Feuchtigkeit","رطوبت"],["beeinflussen","اثر گذاشتن"]]],
["C1","Wer die Eigenschaften des Materials versteht, kann nicht nur Fehler vermeiden, sondern auch die natürliche Schönheit des Holzes gezielt zur Geltung bringen.","کسی که ویژگی‌های ماده را بفهمد، نه‌تنها می‌تواند از اشتباه جلوگیری کند، بلکه زیبایی طبیعی چوب را هم هدفمند به نمایش بگذارد.","<b dir=\"ltr\">zur Geltung bringen</b> یعنی «به نمایش گذاشتن، برجسته کردن».",[["die Eigenschaft","ویژگی"],["gezielt","هدفمند"]]]]}
];
var KEY="ladder-v1";
function load(){try{return JSON.parse(localStorage.getItem(KEY)||"null")||{career:"rail",ladder:"rail-help",done:{},quiz:{},nativeQuiz:{},showFa:true};}catch(e){return{career:"rail",ladder:"rail-help",done:{},quiz:{},nativeQuiz:{},showFa:true};}}
var st=load();
function save(){try{localStorage.setItem(KEY,JSON.stringify(st));}catch(e){}}
function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function faNum(n){return typeof window.faNum==="function"?window.faNum(n):String(n);}
function current(){var l=LADDERS.filter(function(x){return x.id===st.ladder;})[0];
 if(!l||l.career!==st.career){l=LADDERS.filter(function(x){return x.career===st.career;})[0];st.ladder=l.id;}
 return l;}
function wordSaved(de){return !!(window.state&&window.state.srs&&window.state.srs["ladder:"+de]);}
function saveWord(de,fa){
 if(!(window.state&&window.state.srs))return;
 var id="ladder:"+de,r=window.state.srs[id]||{level:0,wrong:0};
 r.level=0;r.due=Date.now();r.story={de:de,fa:fa};window.state.srs[id]=r;
 if(typeof saveProgress==="function")saveProgress();
 if(typeof renderSrsStatus==="function")renderSrsStatus();
}
function speakLadder(text,slow){
 if(!("speechSynthesis" in window))return;
 window.speechSynthesis.cancel();
 var u=new SpeechSynthesisUtterance(text);u.lang="de-DE";u.rate=slow?0.6:0.87;u.pitch=1;
 if(typeof pickGermanVoices==="function"){var p=pickGermanVoices();if(p&&(p.female||p.male))u.voice=p.female||p.male;}
 window.speechSynthesis.speak(u);
}

/* ladder-extra-v1: طبیعی در برابر کتابی + ترکیب‌های فعلی هر مسیر.
   هر دو نسخه درست‌اند؛ تفاوت در موقعیت است: کتابی برای نوشتار و آزمون،
   طبیعی برای گفت‌وگوی روزمرهٔ محل کار. همهٔ جمله‌ها اصل‌اند. */
/* هر جفت: [کتابی، طبیعی، توضیح فارسی] */
var NATIVE={
rail:[
["Die Fahrgäste werden gebeten, ihre Fahrkarten bereitzuhalten.","Halten Sie bitte Ihre Fahrkarten bereit.","نسخهٔ کتابی مجهول و رسمی است؛ داخل قطار، جملهٔ مستقیم و مؤدبانه طبیعی‌تر شنیده می‌شود."],
["Aufgrund einer technischen Störung kommt es zu einer Verspätung.","Wegen eines technischen Problems haben wir leider Verspätung.","کتابی با اسم‌سازی شروع می‌شود؛ در گفتار، دلیل را ساده و کوتاه می‌گویند."],
["Der Zug erreicht den Bahnhof mit einer Verspätung von zehn Minuten.","Wir kommen zehn Minuten später an.","در اطلاع‌رسانی رسمی نسخهٔ اول می‌آید؛ مسافرها در حرف زدن نسخهٔ دوم را می‌گویند."]],
pflege:[
["Die Medikamentengabe erfolgt zweimal täglich.","Sie bekommen das Medikament zweimal am Tag.","کتابی برای پرونده و گزارش است؛ روبه‌روی بیمار، جملهٔ ساده و مستقیم طبیعی است."],
["Der Patient klagt über Schmerzen im Rücken.","Der Patient hat Rückenschmerzen.","فعل کتابی «klagen über» در گزارش پزشکی می‌آید؛ در گفتار همان «Schmerzen haben» کافی است."],
["Es ist erforderlich, den Blutdruck regelmäßig zu kontrollieren.","Wir müssen Ihren Blutdruck regelmäßig messen.","ساختار بی‌شخص کتابی است؛ با بیمار، «wir müssen» صمیمی‌تر و روشن‌تر است."]],
it:[
["Die Ursache des Fehlers konnte bislang nicht ermittelt werden.","Wir wissen noch nicht, woran es liegt.","کتابی مجهول و سنگین است؛ در تیم، نسخهٔ کوتاه طبیعی است."],
["Es wird empfohlen, das Programm neu zu starten.","Starten Sie das Programm am besten einmal neu.","«am besten» در گفتار یعنی «بهترین کار این است که…»."],
["Die Daten wurden erfolgreich gespeichert.","Alles ist gespeichert.","گزارش رسمی نسخهٔ اول را می‌نویسد؛ در گفتار، نتیجهٔ کوتاه کافی است."]],
design:[
["Der Entwurf wurde nach den Wünschen der Kundin angefertigt.","Ich habe den Entwurf genau nach Ihren Wünschen gemacht.","کتابی مجهول است؛ روبه‌روی مشتری، «ich habe … gemacht» طبیعی و گرم است."],
["Die Anfertigung des Rings nimmt etwa zwei Wochen in Anspruch.","Für den Ring brauche ich ungefähr zwei Wochen.","«in Anspruch nehmen» ترکیب کتابی است؛ در مغازه همان «brauchen» گفته می‌شود."],
["Es besteht die Möglichkeit, die Größe anzupassen.","Wir können die Größe noch ändern.","کتابی امکان را با اسم می‌گوید؛ طبیعی با فعل وجهی «können»."]],
bau:[
["Die Fertigstellung des Gebäudes ist für Mai vorgesehen.","Das Gebäude soll im Mai fertig sein.","«vorgesehen» زبان برنامه و قرارداد است؛ در جلسه نسخهٔ دوم طبیعی است."],
["Sämtliche Arbeiten wurden ordnungsgemäß ausgeführt.","Alles wurde sauber und richtig gemacht.","«sämtliche» و «ordnungsgemäß» واژه‌های اداری‌اند؛ در کارگاه ساده‌تر حرف می‌زنند."],
["Vor Beginn der Arbeiten ist eine Prüfung erforderlich.","Vor dem Start müssen wir alles prüfen.","کتابی بی‌شخص است؛ طبیعی مسئول را مشخص می‌کند: «wir»."]],
service:[
["Wir bedauern die entstandenen Unannehmlichkeiten.","Es tut mir wirklich leid, dass das passiert ist.","نسخهٔ اول جملهٔ آمادهٔ نامه و ایمیل است؛ روبه‌روی مشتری، عذرخواهی شخصی طبیعی‌تر است."],
["Die Ware kann innerhalb von 14 Tagen zurückgegeben werden.","Sie können die Ware 14 Tage lang zurückgeben.","تابلوی فروشگاه مجهول می‌نویسد؛ فروشنده به مشتری مستقیم می‌گوید."],
["Es ist mir ein Anliegen, Ihnen zu helfen.","Ich helfe Ihnen gern.","کتابی خیلی رسمی است؛ «gern» همان معنا را گرم و ساده می‌رساند."]],
holz:[
["Die Oberfläche wurde mit Öl behandelt.","Ich habe die Oberfläche geölt.","گزارش کار مجهول می‌نویسد؛ در کارگاه فعل سادهٔ «ölen» گفته می‌شود."],
["Das Möbelstück wurde in Handarbeit gefertigt.","Das Möbel ist handgemacht.","«gefertigt» واژهٔ کتابی ساختن است؛ «handgemacht» در گفتار روزمره است."],
["Es empfiehlt sich, das Holz trocken zu lagern.","Lagern Sie das Holz am besten trocken.","توصیهٔ کتابی بی‌شخص است؛ طبیعی با «am besten» و جملهٔ امری مؤدبانه."]]
};
/* هر ترکیب: [ترکیب فعلی، معنی فارسی، مثال آلمانی، ترجمهٔ مثال] */
var COLLOCATIONS={
rail:[
["eine Durchsage machen","اعلام کردن (با بلندگو)","Der Zugführer macht eine Durchsage.","رئیس قطار اعلام می‌کند."],
["die Fahrkarte kontrollieren","بلیت را بررسی کردن","Ich kontrolliere jetzt die Fahrkarten.","حالا بلیت‌ها را بررسی می‌کنم."],
["Verspätung haben","تأخیر داشتن","Unser Zug hat zehn Minuten Verspätung.","قطار ما ده دقیقه تأخیر دارد."],
["Platz nehmen","نشستن (مؤدبانه)","Nehmen Sie bitte Platz.","لطفاً بفرمایید بنشینید."]],
pflege:[
["den Blutdruck messen","فشار خون گرفتن","Ich messe jetzt Ihren Blutdruck.","حالا فشار خونتان را می‌گیرم."],
["einen Verband wechseln","پانسمان را عوض کردن","Wir wechseln den Verband jeden Morgen.","هر صبح پانسمان را عوض می‌کنیم."],
["Schmerzen haben","درد داشتن","Haben Sie noch Schmerzen?","هنوز درد دارید؟"],
["Medikamente verabreichen","دارو دادن (رسمی)","Die Pflegerin verabreicht die Medikamente.","پرستار داروها را می‌دهد."]],
it:[
["einen Fehler beheben","خطا را برطرف کردن","Wir haben den Fehler schnell behoben.","خطا را سریع برطرف کردیم."],
["Daten sichern","از داده‌ها پشتیبان گرفتن","Sichern Sie Ihre Daten regelmäßig.","مرتب از داده‌هایتان پشتیبان بگیرید."],
["ein Programm installieren","برنامه نصب کردن","Ich installiere das Programm neu.","برنامه را از نو نصب می‌کنم."],
["ein Passwort zurücksetzen","رمز عبور را بازنشانی کردن","Sie können Ihr Passwort hier zurücksetzen.","اینجا می‌توانید رمزتان را بازنشانی کنید."]],
design:[
["einen Entwurf anfertigen","طرح آماده کردن","Ich fertige zuerst einen Entwurf an.","اول یک طرح آماده می‌کنم."],
["einen Stein einsetzen","سنگ نشاندن","Der Goldschmied setzt den Stein ein.","زرگر سنگ را می‌نشاند."],
["die Größe anpassen","اندازه را تنظیم کردن","Wir passen die Größe genau an.","اندازه را دقیق تنظیم می‌کنیم."],
["einen Ring polieren","انگشتر را برق انداختن","Am Ende poliere ich den Ring.","در پایان انگشتر را برق می‌اندازم."]],
bau:[
["ein Gerüst aufstellen","داربست برپا کردن","Die Arbeiter stellen das Gerüst auf.","کارگرها داربست را برپا می‌کنند."],
["eine Baustelle einrichten","کارگاه را آماده/تجهیز کردن","Zuerst richten wir die Baustelle ein.","اول کارگاه را تجهیز می‌کنیم."],
["Beton gießen","بتن ریختن","Morgen gießen wir den Beton.","فردا بتن می‌ریزیم."],
["eine Frist einhalten","مهلت را رعایت کردن","Wir müssen die Frist unbedingt einhalten.","حتماً باید مهلت را رعایت کنیم."]],
service:[
["einen Kunden beraten","به مشتری مشاوره دادن","Ich berate den Kunden ausführlich.","به مشتری مفصل مشاوره می‌دهم."],
["eine Bestellung aufnehmen","سفارش گرفتن","Darf ich Ihre Bestellung aufnehmen?","می‌توانم سفارشتان را بگیرم؟"],
["eine Rechnung ausstellen","صورتحساب صادر کردن","Ich stelle Ihnen die Rechnung aus.","صورتحسابتان را صادر می‌کنم."],
["sich für etwas entschuldigen","برای چیزی عذرخواهی کردن","Ich entschuldige mich für den Fehler.","برای اشتباه عذرخواهی می‌کنم."]],
holz:[
["Maß nehmen","اندازه گرفتن","Zuerst nehme ich genau Maß.","اول دقیق اندازه می‌گیرم."],
["eine Oberfläche schleifen","سطح را سنباده زدن","Ich schleife die Oberfläche glatt.","سطح را صاف سنباده می‌زنم."],
["einen Tisch zusammenbauen","میز را سر هم کردن","Wir bauen den Tisch zusammen.","میز را سر هم می‌کنیم."],
["Holz trocken lagern","چوب را خشک نگهداری کردن","Lagern Sie das Holz trocken und flach.","چوب را خشک و تخت نگهداری کنید."]]
};
function nativeHtml(career){
 var pairs=NATIVE[career]||[];
 var h="<div class=\"ladder-sec\"><h3>طبیعی یا کتابی؟</h3>"
  +"<p class=\"mini\">هر دو نسخه درست‌اند. کتابی برای نوشتار، گزارش و آزمون است؛ طبیعی همان چیزی است که در محل کار واقعاً گفته می‌شود. اول حدس بزن کدام طبیعی است، بعد جفت‌ها را ببین.</p>";
 pairs.forEach(function(pr,i){
   var answered=st.nativeQuiz[career+"-"+i];
   var opts=i%2===0?[pr[1],pr[0]]:[pr[0],pr[1]];
   var rightIdx=opts.indexOf(pr[1]);
   h+="<div class=\"ladder-q\"><b>سؤال "+faNum(i+1)+":</b> کدام نسخه در گفت‌وگوی روزمرهٔ محل کار طبیعی‌تر است؟";
   opts.forEach(function(o,oi){
     var cls="ladder-opt";
     if(answered!=null){if(oi===rightIdx)cls+=" right";else if(oi===answered)cls+=" wrong";}
     h+="<button type=\"button\" class=\""+cls+"\" dir=\"ltr\" data-native-quiz=\""+i+"\" data-opt=\""+oi+"\">"+esc(o)+"</button>";
   });
   if(answered!=null)h+="<div class=\"ladder-fb\">"+(answered===rightIdx?"درست است؛ این همان جملهٔ گفتاری است.":"نه؛ نسخهٔ طبیعی با سبز مشخص شده.")+"</div>";
   h+="</div>";
 });
 pairs.forEach(function(pr){
   h+="<article class=\"ladder-pair\">"
     +"<span class=\"ladder-tag tag-book\">کتابی/رسمی</span><p class=\"ladder-de\" dir=\"ltr\">"+esc(pr[0])+"</p>"
     +"<span class=\"ladder-tag tag-native\">طبیعی/گفتاری</span><p class=\"ladder-de\" dir=\"ltr\">"+esc(pr[1])+"</p>"
     +"<div class=\"ladder-actions\"><button type=\"button\" class=\"ctl\" data-say-text=\""+esc(pr[1])+"\">🔊 نسخهٔ طبیعی را بشنو</button></div>"
     +"<p class=\"ladder-fa\">"+esc(pr[2])+"</p></article>";
 });
 return h+"</div>";
}
function collocHtml(career){
 var items=COLLOCATIONS[career]||[];
 var h="<div class=\"ladder-sec\"><h3>ترکیب‌های فعلی این شغل</h3>"
  +"<p class=\"mini\">فعل و اسم را با هم یاد بگیر، نه جدا جدا؛ در آلمانی هر اسم فعل خودش را می‌خواهد. با + ذخیره‌اش کن تا وارد جعبهٔ مرور شود.</p><div class=\"ladder-colloc\">";
 items.forEach(function(c){
   var sv=wordSaved(c[0]);
   h+="<article class=\"ladder-col\"><div class=\"col-head\"><span class=\"col-de\" dir=\"ltr\">"+esc(c[0])+"</span>"
     +"<button type=\"button\" class=\"ladder-save"+(sv?" saved":"")+"\" data-save-word=\""+esc(c[0])+"|"+esc(c[1])+"\" aria-label=\"ذخیره در جعبه مرور\">"+(sv?"✓":"+")+"</button></div>"
     +"<p class=\"ladder-fa\">"+esc(c[1])+"</p>"
     +"<p class=\"ladder-de\" dir=\"ltr\">"+esc(c[2])+"</p>"
     +"<p class=\"ladder-fa\">"+esc(c[3])+"</p>"
     +"<div class=\"ladder-actions\"><button type=\"button\" class=\"ctl\" data-say-text=\""+esc(c[2])+"\">🔊 مثال را بشنو</button></div></article>";
 });
 return h+"</div></div>";
}
function quizHtml(l){
 var qs=[1,2,3].map(function(stepIdx,qi){
   var step=l.steps[stepIdx];
   var opts=[stepIdx,(stepIdx+1)%5,(stepIdx+3)%5];
   /* چرخش قطعی گزینه‌ها تا جواب همیشه اول نباشد */
   var rot=qi%3;opts=opts.slice(rot).concat(opts.slice(0,rot));
   var answered=st.quiz[l.id+"-"+qi];
   var h="<div class=\"ladder-q\"><b>سؤال "+faNum(qi+1)+":</b> کدام جمله سطح <b dir=\"ltr\">"+step[0]+"</b> این نردبان است؟";
   opts.forEach(function(oi){
     var cls="ladder-opt";
     if(answered!=null){if(oi===stepIdx)cls+=" right";else if(oi===answered)cls+=" wrong";}
     h+="<button type=\"button\" class=\""+cls+"\" dir=\"ltr\" data-quiz=\""+qi+"\" data-opt=\""+oi+"\">"+esc(l.steps[oi][1])+"</button>";
   });
   if(answered!=null)h+="<div class=\"ladder-fb\">"+(answered===stepIdx?"درست است. آفرین!":"نه؛ جمله درست با سبز مشخص شده. یک بار دیگر پله‌ها را بلند بخوان.")+"</div>";
   return h+"</div>";
 }).join("");
 var doneCount=[0,1,2].filter(function(qi){return st.quiz[l.id+"-"+qi]===[1,2,3][qi];}).length;
 return "<div class=\"ladder-quiz\"><h3>آزمون نردبان</h3><p class=\"mini\">سه سؤال از همین نردبان؛ درست‌ها: "+faNum(doneCount)+" از "+faNum(3)+".</p>"+qs+"</div>";
}
function render(){
 var body=document.getElementById("ladderBody");if(!body)return;
 var l=current();
 var doneCount=l.steps.filter(function(step,i){return st.done[l.id+"-"+i];}).length;
 var h="";
 h+="<div class=\"ladder-chips\" role=\"group\" aria-label=\"انتخاب مسیر شغلی\">"+CAREERS.map(function(c){
   return "<button type=\"button\" class=\"ladder-chip\" data-career=\""+c[0]+"\" aria-pressed=\""+(st.career===c[0])+"\">"+esc(c[1])+"</button>";}).join("")+"</div>";
 h+="<div class=\"ladder-chips\" role=\"group\" aria-label=\"انتخاب نردبان\">"+LADDERS.filter(function(x){return x.career===st.career;}).map(function(x){
   return "<button type=\"button\" class=\"ladder-chip\" data-ladder=\""+x.id+"\" aria-pressed=\""+(l.id===x.id)+"\">"+esc(x.title)+"</button>";}).join("")+"</div>";
 h+="<h3 style=\"margin:6px 0 2px\">"+esc(l.title)+" <span class=\"mini\" dir=\"ltr\">· "+esc(l.de)+"</span></h3>";
 h+="<div class=\"ladder-tools\"><span class=\"mini\">پله‌های تمرین‌شده: "+faNum(doneCount)+" از "+faNum(5)+"</span>"
   +"<button type=\"button\" class=\"ctl\" id=\"ladderToggleFa\">"+(st.showFa?"ترجمه را پنهان کن (چالش)":"ترجمه را نشان بده")+"</button></div>";
 h+="<div class=\"ladder-prog\" aria-hidden=\"true\"><i style=\"width:"+(doneCount*20)+"%\"></i></div>";
 h+="<div class=\"ladder-steps\">"+l.steps.map(function(step,i){
   var done=!!st.done[l.id+"-"+i];
   var x="<article class=\"ladder-step"+(done?" done":"")+"\">";
   x+="<span class=\"ladder-lv lv-"+step[0]+"\" dir=\"ltr\">"+step[0]+"</span>"+(i===4?" <span class=\"mini\">پیش‌نمایش</span>":"");
   x+="<p class=\"ladder-de\" dir=\"ltr\">"+esc(step[1])+"</p>";
   if(st.showFa)x+="<p class=\"ladder-fa\">"+esc(step[2])+"</p>";
   x+="<div class=\"ladder-note\">"+step[3].replace(/<\/b>\./g,"</b>")+"</div>";
   x+="<div class=\"ladder-actions\">"
     +"<button type=\"button\" class=\"ctl\" data-listen=\""+i+"\">🔊 گوش کن</button>"
     +"<button type=\"button\" class=\"ctl\" data-listen-slow=\""+i+"\">🐢 آهسته</button>"
     +"<button type=\"button\" class=\"ctl\" data-done=\""+i+"\" aria-pressed=\""+done+"\">"+(done?"✓ تمرین کردم":"تمرین کردم")+"</button></div>";
   x+="<div class=\"ladder-vocab\">"+step[4].map(function(v){
     var sv=wordSaved(v[0]);
     return "<span class=\"ladder-word\"><b dir=\"ltr\">"+esc(v[0])+"</b> "+esc(v[1])
       +"<button type=\"button\" class=\"ladder-save"+(sv?" saved":"")+"\" data-save-word=\""+esc(v[0])+"|"+esc(v[1])+"\" aria-label=\"ذخیره در جعبه مرور\">"+(sv?"✓":"+")+"</button></span>";}).join("")+"</div>";
   return x+"</article>";
 }).join("")+"</div>";
 h+=quizHtml(l);
 h+=nativeHtml(st.career);
 h+=collocHtml(st.career);
 h+="<p class=\"mini\">واژه‌ای که با + ذخیره کنی وارد جعبهٔ مرور اصلی می‌شود و با فاصلهٔ ۱/۳/۷/۲۱ روز برمی‌گردد.</p>";
 body.innerHTML=h;
 body.querySelectorAll("[data-career]").forEach(function(b){b.onclick=function(){st.career=b.getAttribute("data-career");save();render();};});
 body.querySelectorAll("[data-ladder]").forEach(function(b){b.onclick=function(){st.ladder=b.getAttribute("data-ladder");save();render();};});
 var t=document.getElementById("ladderToggleFa");if(t)t.onclick=function(){st.showFa=!st.showFa;save();render();};
 body.querySelectorAll("[data-listen]").forEach(function(b){b.onclick=function(){speakLadder(l.steps[+b.getAttribute("data-listen")][1],false);};});
 body.querySelectorAll("[data-listen-slow]").forEach(function(b){b.onclick=function(){speakLadder(l.steps[+b.getAttribute("data-listen-slow")][1],true);};});
 body.querySelectorAll("[data-done]").forEach(function(b){b.onclick=function(){
   var k=l.id+"-"+b.getAttribute("data-done");
   if(st.done[k])delete st.done[k];else st.done[k]=true;
   save();render();};});
 body.querySelectorAll("[data-save-word]").forEach(function(b){b.onclick=function(){
   var parts=b.getAttribute("data-save-word").split("|");saveWord(parts[0],parts[1]||"");
   b.textContent="✓";b.classList.add("saved");};});
 body.querySelectorAll("[data-quiz]").forEach(function(b){b.onclick=function(){
   st.quiz[l.id+"-"+b.getAttribute("data-quiz")]=+b.getAttribute("data-opt");save();render();};});
 body.querySelectorAll("[data-say-text]").forEach(function(b){b.onclick=function(){speakLadder(b.getAttribute("data-say-text"),false);};});
 body.querySelectorAll("[data-native-quiz]").forEach(function(b){b.onclick=function(){
   if(!st.nativeQuiz)st.nativeQuiz={};
   st.nativeQuiz[st.career+"-"+b.getAttribute("data-native-quiz")]=+b.getAttribute("data-opt");save();render();};});

}
function openLadder(){if(typeof showOnly==="function")showOnly("ladderView");render();window.scrollTo({top:0,behavior:"instant"});}
window.openLadder=openLadder;
var back=document.getElementById("ladderBack");
if(back)back.onclick=function(){showOnly("practiceView");};
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!document.getElementById("ladderHub")){
 var b=document.createElement("button");b.className="hub-item";b.id="ladderHub";b.type="button";
 b.innerHTML="<b>نردبان جمله شغلی</b><span>یک جمله از شغلت از A1 تا C1؛ هر پله یک قدم جلوتر</span>";
 b.onclick=openLadder;
 var story=document.getElementById("storyHub");
 if(story&&story.nextSibling)hub.insertBefore(b,story.nextSibling);else hub.insertBefore(b,hub.firstChild);
}
})();
</script>
'''
assert "</body>" in s
s = s.replace("</body>", JS + "\n</body>", 1)

p.write_text(s, encoding="utf-8")
print("ladder-v1 built:", len(s))
