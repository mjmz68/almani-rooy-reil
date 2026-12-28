#!/usr/bin/env python3
"""خبر امروز v2 — نردبان منابع واقعی + ۶ خبر اصل تازه.

از سایت‌های مفید کاربر فقط قالب/حوزه موضوعی گرفته شده:
DW (خبر آهسته/سطح‌بندی‌شده)، nachrichtenleicht (زبان ساده)،
SWR 1000 Antworten (پرسش علمی روزمره)، Planet Wissen/deutschland.de (فرهنگ و جامعه)،
fluter (کار و زندگی جوان‌ها). هیچ متنی کپی نشده؛ همه خبرهای داخل اپ اصل و تمرینی‌اند.
لینک‌های بیرونی همان نشانی‌هایی‌اند که کاربر فرستاد. Idempotent.
"""
import pathlib

root = pathlib.Path(__file__).parent
p = root / "index.html"
s = p.read_text(encoding="utf-8")
assert "newsView" in s
if "news-sources-v2" in s:
    print("already built")
    raise SystemExit

CSS = r"""
/* news-sources-v2-css */
.news-src{margin:22px 0 8px}
.news-src h3{margin:0 0 4px}
.news-src .src-sub{color:var(--muted);line-height:1.9;margin:0 0 12px}
.src-group{margin:14px 0}
.src-group>h4{margin:0 0 8px;font-size:.98rem}
.src-grid{display:grid;gap:10px}
.src-card{display:block;text-decoration:none;color:inherit;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:13px 15px;line-height:1.85}
.src-card:active{transform:scale(.99)}
.src-card b[dir="ltr"]{unicode-bidi:embed}
.src-lv{display:inline-block;background:var(--surface2);border:1px solid var(--line);border-radius:999px;padding:0 10px;font-size:.78rem;color:var(--muted);margin-inline-start:6px;vertical-align:2px}
.src-card .mini{display:block;color:var(--muted)}
.vocab-wrap{position:relative}
.vocab-wrap .vocab-chip{width:100%;height:100%}
.vocab-save{position:absolute;inset-inline-end:8px;top:8px;border:1px solid var(--line);background:var(--surface);color:inherit;border-radius:999px;min-width:34px;min-height:34px;font:inherit;font-weight:800;cursor:pointer}
.vocab-save.saved{background:#0b2a3f;color:#fbbf24;border-color:#0b2a3f}
@media(min-width:560px){.src-grid{grid-template-columns:1fr 1fr}}
/* /news-sources-v2-css */
"""
s = s.replace("</style>", CSS + "</style>", 1)

# ---- نردبان منابع زیر فهرست/جزئیات خبر ----
SOURCES = r'''
<section class="news-src" aria-label="منابع واقعی آلمانی">
<h3>منابع واقعی برای ادامه</h3>
<p class="src-sub">خبرهای داخل اپ اصل و تمرینی‌اند. این لینک‌ها برای خواندن و شنیدن واقعی بیرون اپ‌اند؛ از هر سطح یکی را انتخاب کن و هفته‌ای سه بار، فقط پنج دقیقه. لازم نیست همه را بفهمی.</p>
<div class="src-group"><h4>شروع آسان — الان، پایان A1 و شروع A2</h4><div class="src-grid">
<a class="src-card" href="https://www.dw.com/de/deutsch-lernen/s-2055" target="_blank" rel="noopener noreferrer"><b dir="ltr">DW Deutsch lernen</b><span class="src-lv">A2 تا B2</span><span class="mini">خبر ویدیویی «Kurz und leicht» سطح A2 با زیرنویس و واژه‌نامه؛ «Top-Thema» سطح B1 با صوت و تمرین. بهترین شروع.</span></a>
<a class="src-card" href="https://www.nachrichtenleicht.de/" target="_blank" rel="noopener noreferrer"><b dir="ltr">nachrichtenleicht</b><span class="src-lv">زبان ساده</span><span class="mini">خبر واقعی دویچلندفونک با جمله‌های کوتاه و توضیح واژه‌های سخت؛ متن و صوت. برای وقتی A2 را تمام کردی.</span></a>
</div></div>
<div class="src-group"><h4>ادامه — B1</h4><div class="src-grid">
<a class="src-card" href="https://www.deutschland.de/de" target="_blank" rel="noopener noreferrer"><b dir="ltr">deutschland.de</b><span class="src-lv">B1+</span><span class="mini">زندگی، کار و فرهنگ در آلمان با زبان نسبتاً ساده و موضوع‌های روزمره.</span></a>
<a class="src-card" href="https://www.planet-wissen.de/index.html" target="_blank" rel="noopener noreferrer"><b dir="ltr">Planet Wissen</b><span class="src-lv">B1+</span><span class="mini">علم و طبیعت و تاریخ برای عموم؛ متن‌های کوتاهِ موضوعی، خوب برای واژه‌های تازه.</span></a>
</div></div>
<div class="src-group"><h4>چالش — B2</h4><div class="src-grid">
<a class="src-card" href="https://www.swr.de/wissen/1000-antworten/index.html" target="_blank" rel="noopener noreferrer"><b dir="ltr">SWR 1000 Antworten</b><span class="src-lv">B2</span><span class="mini">هر بار یک پرسش علمی روزمره در چند دقیقه؛ صوت کوتاه و متن هم دارد.</span></a>
<a class="src-card" href="https://www.deutschlandfunk.de/" target="_blank" rel="noopener noreferrer"><b dir="ltr">Deutschlandfunk</b><span class="src-lv">B2+</span><span class="mini">رادیوی خبری و فرهنگی؛ شنیدن جدی برای وقتی خبر ساده برایت کم شد.</span></a>
<a class="src-card" href="https://www.fluter.de/" target="_blank" rel="noopener noreferrer"><b dir="ltr">fluter</b><span class="src-lv">B2</span><span class="mini">مجله جوان‌ها درباره کار، جامعه و زندگی؛ زبان زنده و امروزی.</span></a>
<a class="src-card" href="https://studyflix.de/" target="_blank" rel="noopener noreferrer"><b dir="ltr">Studyflix</b><span class="src-lv">B2</span><span class="mini">ویدیوهای کوتاه آموزشی درباره شغل و تحصیل؛ برای واژه‌های کاری.</span></a>
</div></div>
<div class="src-group"><h4>بعداً — C1</h4><div class="src-grid">
<a class="src-card" href="https://www.zeit.de/index" target="_blank" rel="noopener noreferrer"><b dir="ltr">Die Zeit</b><span class="src-lv">C1</span><span class="mini">روزنامه جدی آلمان؛ بخشی از مطلب‌ها اشتراکی است. برای بعد از B2.</span></a>
<a class="src-card" href="https://www.spiegel.de/" target="_blank" rel="noopener noreferrer"><b dir="ltr">Der Spiegel</b><span class="src-lv">C1</span><span class="mini">مجله خبری معروف؛ زبان روزنامه‌ای سنگین و بخشی اشتراکی. عجله‌ای نیست.</span></a>
</div></div>
<p class="src-sub">روش ساده: اول خبر امروز اپ را در سطح خودت بخوان، واژه‌های تازه را با دکمه + به جعبه مرور بفرست، بعد پنج دقیقه از منبع هم‌سطحت بخوان یا گوش کن.</p>
</section>
'''
anchor = '<div id="newsList" class="news-list"></div><div id="newsDetail"></div>'
assert anchor in s
s = s.replace(anchor, anchor + SOURCES, 1)

# ---- دکمه شنیدن آهسته + ذخیره واژه خبر در جعبه مرور اصلی ----
old_btn = """id='newsListen' type='button'>🔊 گوش کن</button> <button class='ctl' id='newsRead'"""
assert old_btn in s
s = s.replace(old_btn,
  """id='newsListen' type='button'>🔊 گوش کن</button> <button class='ctl' id='newsListenSlow' type='button'>🐢 آهسته گوش کن</button> <button class='ctl' id='newsRead'""", 1)

old_vocab = """n.vocab.map(function(v){return "<button class='vocab-chip' data-say='"+esc(v[0])+"'><b>"+esc(v[0])+"</b><br>"+esc(v[1])+"</button>";}).join("")"""
assert old_vocab in s
new_vocab = """n.vocab.map(function(v){var sv=window.newsWordSaved&&newsWordSaved(v[0]);return "<div class='vocab-wrap'><button class='vocab-chip' data-say='"+esc(v[0])+"'><b>"+esc(v[0])+"</b><br>"+esc(v[1])+"</button><button class='vocab-save"+(sv?" saved":"")+"' data-news-save='"+esc(v[0])+"|"+esc(v[1])+"' type='button' aria-label='ذخیره در جعبه مرور'>"+(sv?"✓":"+")+"</button></div>";}).join("")"""
s = s.replace(old_vocab, new_vocab, 1)

old_listen = """$("newsListen").onclick=function(){speak(n[level]);};"""
assert old_listen in s
s = s.replace(old_listen, old_listen + """
    var slowBtn=$("newsListenSlow"); if(slowBtn)slowBtn.onclick=function(){if(window.speakNewsSlow)speakNewsSlow(n[level]);};
    $("newsDetail").querySelectorAll("[data-news-save]").forEach(function(b){b.onclick=function(){var parts=b.getAttribute("data-news-save").split("|");if(window.saveNewsWord)saveNewsWord(parts[0],parts[1]||"");b.textContent="✓";b.classList.add("saved");};});""", 1)

JS = r"""
<script>
/* news-sources-v2 — ۶ خبر اصل تازه + ذخیره واژه خبر + شنیدن آهسته.
   قالب‌ها: پرسش علمی روزمره (SWR)، جامعه و محیط‌زیست (DW Top-Thema)،
   کار و زندگی (fluter)، فرهنگ (Planet Wissen)، زبان روزمره (DW Alltagsdeutsch).
   هیچ متنی از این سایت‌ها کپی نشده است. */
(function(){
"use strict";
window.newsWordSaved=function(de){
  return !!(window.state&&window.state.srs&&window.state.srs["news:"+de]);
};
window.saveNewsWord=function(de,faText){
  if(!(window.state&&window.state.srs))return;
  var id="news:"+de, r=window.state.srs[id]||{level:0,wrong:0};
  r.level=0; r.due=Date.now(); r.story={de:de,fa:faText};
  window.state.srs[id]=r;
  if(typeof saveProgress==="function")saveProgress();
  if(typeof renderSrsStatus==="function")renderSrsStatus();
};
window.speakNewsSlow=function(text){
  if(!("speechSynthesis" in window))return;
  window.speechSynthesis.cancel();
  var u=new SpeechSynthesisUtterance(text); u.lang="de-DE"; u.rate=0.62; u.pitch=1;
  if(typeof pickGermanVoices==="function"){var p=pickGermanVoices(); if(p&&(p.female||p.male))u.voice=p.female||p.male;}
  window.speechSynthesis.speak(u);
};
if(!window.NEWS)return;
var NEW_ITEMS=[
{id:"himmel",cat:"علم روزمره",fa:"چرا آسمان آبی است؟",de:"Warum ist der Himmel blau?",
 a1:"Der Himmel ist am Tag blau. Das Licht von der Sonne ist weiß. In der Luft sind viele kleine Teile. Sie verteilen das blaue Licht. Darum sehen wir den Himmel blau. Am Abend ist der Himmel oft orange.",
 a2:"Das Licht der Sonne sieht weiß aus, aber es hat viele Farben. In der Luft sind sehr kleine Teilchen. Sie verteilen das blaue Licht stärker als die anderen Farben. Darum sehen wir am Tag einen blauen Himmel. Am Abend ist der Weg des Lichts länger, und der Himmel wird orange oder rot.",
 b1:"Obwohl Sonnenlicht weiß wirkt, enthält es alle Farben des Regenbogens. Die Luftmoleküle streuen kurzwelliges blaues Licht viel stärker als langwelliges rotes. Deshalb kommt das Blau aus allen Richtungen in unsere Augen. Bei Sonnenuntergang legt das Licht einen längeren Weg durch die Luft zurück, das Blau wird herausgestreut und Orange und Rot bleiben übrig.",
 vocab:[["der Himmel","آسمان"],["das Sonnenlicht","نور خورشید"],["die Luft","هوا"],["die Farbe","رنگ"],["verteilen","پخش کردن"],["der Sonnenuntergang","غروب خورشید"]],
 q:[["Welche Farbe verteilen die kleinen Teilchen am stärksten?",["Rot","Blau","Grün"],1,"نور آبی بیشتر از بقیه پخش می‌شود."],
    ["Wann ist der Himmel oft orange?",["Am Abend","Am Mittag","In der Nacht"],0,"هنگام غروب آسمان نارنجی می‌شود."],
    ["Wie sieht Sonnenlicht aus?",["Es ist nur blau.","Es wirkt weiß, hat aber viele Farben.","Es hat keine Farbe."],1,"سفید به نظر می‌رسد ولی رنگ‌های زیادی دارد."]]},
{id:"pfand",cat:"محیط‌زیست",fa:"بطری‌ها پول برمی‌گردانند",de:"Flaschen bringen Geld zurück",
 a1:"In Deutschland gibt es Pfand. Für eine Flasche bezahlt man extra Geld. Man bringt die leere Flasche zurück in den Supermarkt. Dann bekommt man das Geld wieder. So bleibt weniger Müll in der Natur.",
 a2:"Wer in Deutschland eine Flasche kauft, bezahlt meistens 25 Cent Pfand extra. Die leere Flasche bringt man zum Supermarkt zurück. Dort steht ein Automat, der die Flasche annimmt und einen Bon ausdruckt. Mit dem Bon bekommt man sein Geld an der Kasse zurück. So werden die meisten Flaschen wiederverwendet oder recycelt.",
 b1:"Das Pfandsystem soll dafür sorgen, dass Flaschen nicht im Müll oder in der Natur landen. Beim Kauf zahlt man einen kleinen Betrag extra und erhält ihn bei der Rückgabe zurück. Automaten in Supermärkten erkennen die Flaschen und drucken einen Bon. Das System funktioniert gut: Die Rückgabequote ist hoch, und aus alten Flaschen entstehen neue. Trotzdem diskutieren Experten, ob Mehrwegflaschen aus Glas noch besser für die Umwelt sind.",
 vocab:[["das Pfand","مبلغ گرو بطری"],["die Flasche","بطری"],["leer","خالی"],["der Automat","دستگاه خودکار"],["der Müll","زباله"],["zurückbringen","برگرداندن"]],
 q:[["Was bezahlt man beim Kauf extra?",["Pfand","Einen Bon","Einen Automat"],0,"هنگام خرید مبلغ گرو پرداخت می‌شود."],
    ["Wo gibt man die leere Flasche zurück?",["Im Supermarkt","Im Zug","In der Schule"],0,"بطری خالی به سوپرمارکت برگردانده می‌شود."],
    ["Warum gibt es das Pfandsystem?",["Damit Flaschen nicht im Müll landen","Damit Flaschen teurer werden","Damit man mehr trinkt"],0,"تا بطری‌ها در زباله و طبیعت نیفتند."]]},
{id:"homeoffice",cat:"کار و دیجیتال",fa:"کار از خانه، ولی نه همیشه",de:"Arbeiten von zu Hause",
 a1:"Viele Menschen arbeiten heute zu Hause. Sie sitzen am Computer und sprechen mit dem Team. Das ist bequem, aber man bewegt sich wenig. Pausen sind wichtig. An manchen Tagen gehen sie ins Büro.",
 a2:"Immer mehr Firmen erlauben Homeoffice an einigen Tagen in der Woche. Die Mitarbeiter sparen den Weg zur Arbeit und können ruhiger arbeiten. Besprechungen finden per Video statt. Aber zu Hause bewegt man sich oft zu wenig, und der Rücken tut weh. Deshalb sind Pausen, ein guter Stuhl und Bewegung wichtig. Viele Teams treffen sich ein- oder zweimal pro Woche im Büro.",
 b1:"Homeoffice hat die Arbeitswelt verändert: Viele Beschäftigte schätzen die gesparte Fahrzeit und die Ruhe zu Hause, vermissen aber den direkten Austausch mit Kollegen. Unternehmen suchen deshalb nach einem Mittelweg mit festen Bürotagen für Besprechungen und gemeinsame Arbeit. Gleichzeitig achten Ärzte auf die Gesundheit: Wer stundenlang am Bildschirm sitzt, braucht Pausen, Bewegung und einen ergonomischen Arbeitsplatz, damit Rücken und Augen gesund bleiben.",
 vocab:[["das Homeoffice","کار از خانه"],["die Besprechung","جلسه"],["das Team","تیم"],["der Bildschirm","صفحه‌نمایش"],["die Pause","استراحت"],["der Rücken","پشت/کمر"]],
 q:[["Was sparen Mitarbeiter im Homeoffice?",["Den Weg zur Arbeit","Das Essen","Den Computer"],0,"مسیر رفت‌وآمد را صرفه‌جویی می‌کنند."],
    ["Was ist zu Hause oft ein Problem?",["Zu viel Bewegung","Zu wenig Bewegung","Zu viele Kollegen"],1,"در خانه معمولاً حرکت کم است."],
    ["Warum treffen sich Teams im Büro?",["Für Austausch und gemeinsame Arbeit","Zum Schlafen","Für den Urlaub"],0,"برای گفت‌وگو و کار مشترک دور هم جمع می‌شوند."]]},
{id:"museum",cat:"فرهنگ",fa:"یک شب در موزه",de:"Eine Nacht im Museum",
 a1:"Heute Nacht ist das Museum offen. Viele Familien kommen. Kinder sehen alte Bilder und Tiere. Es gibt Musik und kurze Führungen. Der Eintritt ist für Kinder kostenlos.",
 a2:"Einmal im Jahr bleiben viele Museen bis in die Nacht offen. Besucher können Ausstellungen sehen, Musik hören und an kurzen Führungen teilnehmen. Besonders Familien kommen gern, weil Kinder viel entdecken können und der Eintritt oft günstig ist. Mit einem Ticket kann man in dieser Nacht mehrere Museen in der Stadt besuchen.",
 b1:"Die lange Nacht der Museen zieht jedes Jahr viele Besucher an, die sonst selten ins Museum gehen. Führungen, Musik und Mitmachaktionen machen Geschichte und Kunst lebendig. Museen hoffen, dass neue Gäste später wiederkommen und sich für Ausstellungen interessieren. Für Städte ist die Veranstaltung auch Werbung: Sie zeigt, wie vielfältig das kulturelle Angebot ist. Kritiker merken an, dass es in beliebten Häusern sehr voll werden kann.",
 vocab:[["das Museum","موزه"],["die Ausstellung","نمایشگاه"],["die Führung","تور راهنما"],["der Eintritt","ورودیه"],["der Besucher","بازدیدکننده"],["entdecken","کشف کردن"]],
 q:[["Wann bleiben die Museen offen?",["Bis in die Nacht","Nur am Morgen","Gar nicht"],0,"موزه‌ها تا شب باز می‌مانند."],
    ["Wer kommt besonders gern?",["Familien mit Kindern","Nur Sportler","Niemand"],0,"خانواده‌ها با بچه‌ها زیاد می‌آیند."],
    ["Was hoffen die Museen?",["Dass Gäste später wiederkommen","Dass es leer bleibt","Dass Kinder zu Hause bleiben"],0,"امیدوارند مهمان‌ها بعداً دوباره بیایند."]]},
{id:"wald",cat:"طبیعت",fa:"جنگل به آب نیاز دارد",de:"Der Wald braucht Wasser",
 a1:"Im Sommer ist es oft heiß und trocken. Die Bäume im Wald brauchen Wasser. Im Schatten ist es kühler. Man darf im Wald kein Feuer machen. So schützen wir den Wald.",
 a2:"Wenn es im Sommer lange nicht regnet, wird der Boden im Wald trocken. Die Bäume bekommen zu wenig Wasser und werden schwach. Dann können Käfer und Feuer den Bäumen schaden. Besucher dürfen kein Feuer machen und müssen ihren Müll mitnehmen. Förster pflanzen neue Bäume, die Hitze besser vertragen.",
 b1:"Heiße, trockene Sommer setzen vielen Wäldern zu: Geschwächte Bäume sind anfälliger für Schädlinge, und die Waldbrandgefahr steigt. Förster mischen deshalb Baumarten, die mit weniger Wasser auskommen, und lassen Totholz liegen, weil es Feuchtigkeit speichert und Tieren hilft. Besucher können beitragen, indem sie kein Feuer machen, auf den Wegen bleiben und keinen Müll zurücklassen. Ein gesunder Wald kühlt die Luft und speichert Wasser für die ganze Region.",
 vocab:[["der Wald","جنگل"],["trocken","خشک"],["der Baum","درخت"],["der Schatten","سایه"],["die Gefahr","خطر"],["schützen","محافظت کردن"]],
 q:[["Was brauchen die Bäume im Sommer?",["Wasser","Feuer","Müll"],0,"درخت‌ها در تابستان به آب نیاز دارند."],
    ["Was dürfen Besucher im Wald nicht machen?",["Spazieren gehen","Feuer machen","Im Schatten sitzen"],1,"نباید در جنگل آتش روشن کنند."],
    ["Warum pflanzen Förster neue Baumarten?",["Sie vertragen Hitze besser","Sie sind bunter","Sie wachsen in Häusern"],0,"گونه‌های تازه گرما را بهتر تحمل می‌کنند."]]},
{id:"wort",cat:"زبان روزمره",fa:"یک واژه، چند تکه",de:"Ein Wort, viele Teile",
 a1:"Deutsche Wörter sind oft lang. Aber sie haben Teile. Handschuh ist Hand plus Schuh. Kühlschrank ist kühl plus Schrank. Wer die Teile kennt, versteht das Wort leichter.",
 a2:"Viele deutsche Wörter bestehen aus zwei oder drei Teilen. Ein Handschuh ist ein Schuh für die Hand, und ein Kühlschrank ist ein Schrank, der kühl ist. Der letzte Teil ist am wichtigsten: Er bestimmt den Artikel. Darum heißt es der Handschuh und der Kühlschrank, weil es der Schuh und der Schrank heißt. Wer Wörter in Teile zerlegt, lernt sie leichter.",
 b1:"Zusammengesetzte Wörter wirken auf Lernende oft abschreckend, sind aber eigentlich eine Hilfe: Sie beschreiben genau, was gemeint ist. Der Kopf des Wortes steht am Ende und bestimmt Artikel und Plural, während die Teile davor die Bedeutung genauer machen. Wer beim Lesen lange Wörter in ihre Bestandteile zerlegt, versteht neue Begriffe oft ohne Wörterbuch. Diese Strategie hilft besonders bei Fachwörtern im Beruf.",
 vocab:[["das Wort","واژه"],["der Teil","بخش/تکه"],["der Handschuh","دستکش"],["der Kühlschrank","یخچال"],["der Artikel","حرف تعریف"],["bestehen aus","تشکیل شدن از"]],
 q:[["Woraus besteht das Wort Handschuh?",["Hand und Schuh","Hand und Tisch","Schuh und Tür"],0,"از Hand و Schuh ساخته شده است."],
    ["Welcher Teil bestimmt den Artikel?",["Der erste Teil","Der letzte Teil","Kein Teil"],1,"بخش آخر حرف تعریف را تعیین می‌کند."],
    ["Warum helfen Wortteile beim Lernen?",["Man versteht neue Wörter leichter","Wörter werden kürzer","Man braucht kein Deutsch"],0,"واژه‌های تازه را آسان‌تر می‌فهمیم."]]}
];
/* خبر تکراری کتابخانه (دوبار آمده بود) با خبر تازه جایگزین می‌شود؛ پیشرفت خبر اول دست نمی‌خورد */
var seen={}, dupIdx=-1;
NEWS.forEach(function(n,i){ if(seen[n.id]) dupIdx=i; seen[n.id]=true; });
var fresh=NEW_ITEMS.filter(function(n){ return !NEWS.some(function(x){return x.id===n.id;}); });
if(dupIdx>=0 && fresh.length){ NEWS[dupIdx]=fresh.shift(); }
fresh.forEach(function(n){ NEWS.push(n); });
/* زیرعنوان خانه با چرخه تازه هماهنگ می‌شود */
try{
  var d=new Date(), day=Math.floor((d-new Date(d.getFullYear(),0,0))/864e5);
  var t=NEWS[day%NEWS.length], sub=document.getElementById("newsHomeSub");
  if(sub&&t)sub.textContent="خبر امروز: «"+t.fa+"» — در سه سطح A1، A2 و B1، با صدا، واژه و سؤال.";
}catch(e){}
})();
</script>
"""
s = s.replace("</body>", JS + "\n</body>", 1)
p.write_text(s, encoding="utf-8")
print("ok", len(s))
