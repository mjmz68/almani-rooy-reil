#!/usr/bin/env python3
# بسته صف ۶۴ تا ۶۸ (2026-12-31، اجازه صریح محمدجواد «اره» ساعت ۲۱:۴۴ تهران)
# همه محتوا اصل است؛ از کانال فقط موضوع گرفته شده، متن و فهرست کپی نشده.
import pathlib, json
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "batch4View" in s:
    raise SystemExit("already applied")

SECTIONS = [
{"id":"s64","title":"seit یا vor؟ مدت یا نقطه شروع","level":"B1",
"intro":"قانون ساده: seit یعنی از آن نقطه تا حالا ادامه دارد و با حال می‌آید؛ vor یعنی آن‌قدر پیش تمام شد و با گذشته می‌آید. هر دو با داتیو می‌آیند.",
"cards":[
["seit + Dativ","از … تا حالا","مدتِ در حال ادامه: seit zwei Jahren یعنی دو سال است که… فعل حال می‌ماند، نه گذشته.","Ich arbeite seit neun Jahren im Zug.","نه سال است که در قطار کار می‌کنم."],
["vor + Dativ","… پیش","نقطه تمام‌شده در گذشته: vor zwei Jahren یعنی دو سال پیش. فعل گذشته است.","Vor zwei Jahren habe ich die Prüfung gemacht.","دو سال پیش امتحان را دادم."],
["seit wann?","از کی؟","پرسش نقطه شروعِ ادامه‌دار. پاسخ: Seit 2020. یا Seit dem Winter.","Seit wann lernst du Deutsch? – Seit dem Sommer.","از کی آلمانی می‌خوانی؟ از تابستان."],
["vor wie langer Zeit?","چه مدت پیش؟","پرسش فاصله تا یک رویداد تمام‌شده. پاسخ: Vor drei Monaten.","Vor wie langer Zeit war der Kurs? – Vor drei Monaten.","دوره چه مدت پیش بود؟ سه ماه پیش."],
["seit gestern / vor gestern","از دیروز / پریروز","seit gestern یعنی از دیروز تا حالا؛ vorgestern یک واژه است و یعنی پریروز. این دو را قاطی نکن.","Seit gestern ist er krank. Vorgestern war er noch hier.","از دیروز مریض است. پریروز هنوز اینجا بود."],
["در سابقه کاری","جمله آماده مصاحبه","برای سابقه: seit + مدت + حال. برای یک رویداد: vor + مدت + گذشته.","Ich bin seit fünf Jahren in dieser Firma. Vor einem Jahr habe ich die Abteilung gewechselt.","پنج سال است در این شرکت‌ام. یک سال پیش بخشم را عوض کردم."]],
"quiz":[
["جای خالی: Ich lerne ___ einem Jahr Deutsch. (یک سال است که می‌خوانم)",["seit","vor","bis"],0,"ادامه تا حالا یعنی seit و فعل حال."],
["جای خالی: ___ drei Tagen ist der Zug abgefahren.",["Seit","Vor","Von"],1,"رویداد تمام‌شده در گذشته یعنی vor."],
["کدام جمله درست است؟",["Seit zwei Jahren habe ich hier gearbeitet und arbeite noch.","Vor zwei Jahren arbeite ich hier.","Seit zwei Jahren ich arbeite hier."],0,"seit با حال یا حال کاملِ ادامه‌دار می‌آید و فعل دومین جاست."]]},

{"id":"s65","title":"قانون محل کار: müssen، sollen، dürfen","level":"A1–A2",
"intro":"سه فعل، سه معنی جدا: müssen اجبار واقعی، sollen دستور یا خواست دیگری، dürfen اجازه. نفی‌شان هم فرق می‌کند و همین‌جا بیشتر اشتباه پیش می‌آید.",
"cards":[
["müssen","مجبور بودن","اجبار از شرایط یا قانون: باید حتماً انجام شود.","Wir müssen vor der Abfahrt alles prüfen.","باید پیش از حرکت همه‌چیز را بررسی کنیم."],
["sollen","قرار است، از تو خواسته‌اند","دستور یا توصیه دیگری: رئیس گفته، برنامه این است.","Du sollst den Bericht heute schreiben.","قرار است امروز گزارش را بنویسی."],
["dürfen","اجازه داشتن","اجازه رسمی یا قانونی. پرسش مؤدبانه: Darf ich …?","Darf ich hier parken?","اجازه دارم اینجا پارک کنم؟"],
["nicht müssen","لازم نیست","نفی müssen یعنی اجباری نیست، نه اینکه ممنوع باشد.","Du musst heute nicht kommen.","لازم نیست امروز بیایی."],
["nicht dürfen","ممنوع است","نفی dürfen یعنی اجازه نداری؛ این یکی ممنوعیت است.","Hier darf man nicht rauchen.","اینجا سیگار کشیدن ممنوع است."],
["در شیفت چطور بگویی؟","سه جمله آماده","اجبار: Ich muss … دستور: Ich soll … اجازه: Darf ich …?","Ich muss um sechs da sein. Ich soll die Liste prüfen. Darf ich kurz raus?","باید ساعت شش آنجا باشم. قرار است فهرست را بررسی کنم. اجازه دارم کمی بیرون بروم؟"]],
"quiz":[
["«اینجا ممنوع است» کدام است؟",["Man muss hier nicht rauchen.","Man darf hier nicht rauchen.","Man soll hier rauchen."],1,"nicht dürfen یعنی ممنوع."],
["رئیس گفته گزارش را امروز بنویسی:",["Du sollst den Bericht heute schreiben.","Du darfst den Bericht nie schreiben.","Du musst den Bericht nicht schreiben."],0,"دستور دیگری یعنی sollen."],
["«لازم نیست بیایی» کدام است؟",["Du darfst nicht kommen.","Du musst nicht kommen.","Du sollst nicht kommen."],1,"nicht müssen یعنی اجباری نیست."]]},

{"id":"s66","title":"عبارت رسمی تازه برای جلسه و ایمیل","level":"B2 تا B2–C1 پیش‌نمایش",
"intro":"سه عبارت رسمی پرکاربرد با مثال کاری اصل. هشدار موقعیت: این‌ها برای جلسه و ایمیل رسمی‌اند؛ در گفت‌وگوی دوستانه سنگین شنیده می‌شوند.",
"cards":[
["etwas auf den Punkt bringen","اصل مطلب را کوتاه و روشن گفتن","در جلسه وقتی بحث طولانی شده: بگذار اصلش را بگویم.","Lassen Sie mich das auf den Punkt bringen: Wir brauchen mehr Zeit.","بگذارید اصل مطلب را بگویم: وقت بیشتری لازم داریم."],
["nicht zuletzt","و نه کم‌اهمیت‌تر از بقیه","برای افزودن دلیل مهم آخر فهرست، در متن رسمی.","Der Erfolg kam nicht zuletzt durch gute Teamarbeit.","موفقیت، نه کم‌اهمیت‌تر از بقیه، از کار تیمی خوب آمد."],
["es läuft darauf hinaus, dass …","کار به اینجا می‌کشد که …","جمع‌بندی نتیجه یک روند؛ بعدش جمله با dass می‌آید.","Es läuft darauf hinaus, dass wir den Plan ändern müssen.","کار به اینجا می‌کشد که باید برنامه را عوض کنیم."],
["هشدار موقعیت","رسمی، نه دوستانه","با همکار نزدیک ساده‌تر بگو: Kurz gesagt … یعنی خلاصه‌اش. عبارت‌های این کارت را برای رئیس و ایمیل نگه دار.","Kurz gesagt: Wir brauchen mehr Zeit.","خلاصه‌اش: وقت بیشتری لازم داریم."],
["ترکیب در ایمیل","سه عبارت در یک متن کوتاه","آغاز با اصل مطلب، دلیل با nicht zuletzt، پایان با نتیجه.","Um es auf den Punkt zu bringen: Das Projekt läuft gut, nicht zuletzt dank des Teams. Es läuft darauf hinaus, dass wir früher fertig werden.","اصل مطلب: پروژه خوب پیش می‌رود، نه کم‌اهمیت‌تر به لطف تیم. کار به اینجا می‌کشد که زودتر تمام می‌شویم."]],
"quiz":[
["«اصل مطلب را بگو» در جلسه رسمی:",["Bringen Sie es auf den Punkt.","Reden Sie viel.","Sagen Sie alles zweimal."],0,"auf den Punkt bringen یعنی اصل مطلب را روشن گفتن."],
["nicht zuletzt یعنی چه؟",["در آخر و بی‌اهمیت","و نه کم‌اهمیت‌تر از بقیه","اصلاً نه"],1,"دلیل مهم آخر فهرست است."],
["جای خالی: Es läuft darauf hinaus, ___ wir mehr Zeit brauchen.",["dass","weil dass","ob"],0,"بعد از این عبارت جمله با dass می‌آید."]]},

{"id":"s67","title":"عبارت طبیعی محاوره‌ای جاافتاده","level":"A2–B1",
"intro":"هشت عبارت طبیعی که در اپ نبودند و در حرف روزمره آلمانی‌ها زیاد می‌شنوی. هر کدام با موقعیت و مثال اصل؛ لحنشان خودمانی است، در ایمیل رسمی نیاورشان.",
"cards":[
["Keine Ahnung.","نمی‌دانم، خبر ندارم","پاسخ خودمانی «نمی‌دانم». با رئیس بگو: Das weiß ich leider nicht.","Wann kommt der Bus? – Keine Ahnung.","اتوبوس کی می‌آید؟ نمی‌دانم."],
["Stimmt.","درست است، آهان همین‌طور است","تأیید کوتاه وقتی حرف طرف یادت می‌آید یا درست است.","Heute ist Feiertag. – Stimmt, die Läden sind zu.","امروز تعطیل است. درست است، مغازه‌ها بسته‌اند."],
["Mal sehen.","ببینیم چه می‌شود","وقتی هنوز تصمیم نگرفته‌ای یا نتیجه معلوم نیست.","Kommst du morgen mit? – Mal sehen.","فردا می‌آیی؟ ببینیم چه می‌شود."],
["Ach so!","آهان، فهمیدم","وقتی توضیحی تازه همه‌چیز را روشن می‌کند.","Der Zug ist heute später. – Ach so, deshalb ist es so voll.","قطار امروز دیرتر است. آهان، برای همین این‌قدر شلوغ است."],
["Na ja …","خب دیگر، چه بگویم","آغاز پاسخ مردد یا کمی منفی، بدون تندی.","Wie war der Film? – Na ja, nicht so gut.","فیلم چطور بود؟ خب دیگر، چندان خوب نبود."],
["Schon gut.","اشکالی ندارد، ولش کن","وقتی کسی عذرخواهی می‌کند و می‌خواهی تمامش کنی.","Entschuldigung für die Verspätung. – Schon gut.","ببخشید دیر شد. اشکالی ندارد."],
["Bis gleich!","تا چند دقیقه دیگر، فعلاً","خداحافظی وقتی خیلی زود دوباره هم را می‌بینید؛ با Bis bald فرق دارد که دیرتر است.","Ich hole nur Kaffee. Bis gleich!","فقط قهوه می‌گیرم. تا چند دقیقه دیگر!"],
["Das kommt darauf an.","بستگی دارد","پاسخ طبیعی وقتی جواب به شرایط بستگی دارد؛ بعدش oft با ob یا wie ادامه می‌دهی.","Ist es teuer? – Das kommt darauf an, was du brauchst.","گران است؟ بستگی دارد چه لازم داشته باشی."]],
"quiz":[
["همکارت عذرخواهی می‌کند و می‌خواهی بگویی اشکالی ندارد:",["Schon gut.","Keine Ahnung.","Na ja, nie."],0,"Schon gut یعنی اشکالی ندارد، تمامش کن."],
["«ببینیم چه می‌شود» کدام است؟",["Ach so!","Mal sehen.","Stimmt."],1,"Mal sehen یعنی هنوز معلوم نیست."],
["با رئیس برای «نمی‌دانم» کدام بهتر است؟",["Keine Ahnung.","Das weiß ich leider nicht.","Na ja."],1,"Keine Ahnung خودمانی است؛ در رسمی مؤدبانه بگو."]]},

{"id":"s68","title":"ممیزی پوشش: خواندن، پرستاری، A1 تا B1","level":"چک‌لیست خلأها",
"intro":"این بخش نتیجه ممیزی پوشش است، فقط از روی نام و سطح منابع، بدون دانلود و بدون کپی هیچ فایل تجاری. صادقانه می‌گوید اپ کجا قوی است و کجا خلأ دارد تا قدم بعدی روشن باشد.",
"cards":[
["خواندن: چه داریم؟","داستان شاخه‌ای، خواندن B1، دفترچه شیفت B2","اپ داستان شاخه‌ای هر مسیر، خواندن و نوشتن B1 و دفترچه خاطرات شغلی B2 دارد. خلأ: داستان کوتاه سطح‌پذیر روزانه A1 تا A2 کم است.","Jeden Tag eine kurze Geschichte lesen.","هر روز یک داستان کوتاه خواندن."],
["خواندن: خلأ بعدی","داستان روزانه A1 تا A2","قدم بعدی خواندن: متن‌های کوتاه اصل روزانه در سطح A1 و A2 با واژه کلیک‌پذیر و پرسش درک مطلب، تا عادت خواندن از همان اول ساخته شود.","Heute lese ich eine kurze Geschichte auf A2.","امروز یک داستان کوتاه در سطح A2 می‌خوانم."],
["پرستاری: چه داریم؟","مسیر عمیق با کارت تکنیک و تحویل شیفت","مسیر پرستاری کارت پنج‌مرحله‌ای، دیکشنری تخصصی، دیالوگ بیمار و تمرین تحویل شیفت دارد. خلأ: مکالمه بیمارستانی روزمره با بیمار و خانواده پهن‌تر شود.","Ich erkläre dem Patienten den nächsten Schritt.","قدم بعدی را برای بیمار توضیح می‌دهم."],
["پرستاری: خلأ بعدی","مکالمه بیمار و خانواده","قدم بعدی پرستاری: صحنه‌های اصل پذیرش، درد، دارو، ترخیص و صحبت با خانواده، فقط آموزش زبان و بدون دستور اجرای بالینی.","Haben Sie Schmerzen? Wo genau?","درد دارید؟ دقیقاً کجا؟"],
["مسیر A1 تا B1: چه داریم؟","مسیر هشت‌واحدی و گرامر کامل","مسیر اصلی A1 تا B2 هشت واحد و نقطه بازرسی دارد و گرامر A1 تا B2 نقشه کامل است. خلأ: ترتیب موضوعی A1.1 تا B1 با درس‌های کوتاه روزانه یکدست‌تر شود.","Ich lerne jeden Tag eine kleine Lektion.","هر روز یک درس کوچک می‌خوانم."],
["قانون این ممیزی","بدون کپی فایل تجاری","از منابع تجاری فقط نام و سطح و حوزه موضوعی دیده شد؛ هیچ متن، تمرین یا فایلی دانلود یا کپی نشد. هر محتوای تازه اصل همین اپ نوشته می‌شود.","Originale Inhalte, keine Kopien.","محتوای اصل، بدون کپی."]],
"quiz":[
["خلأ اصلی خواندن چیست؟",["داستان روزانه A1 تا A2","هیچ خلأیی نیست","فقط B2 کم است"],0,"داستان کوتاه روزانه سطح پایین خلأ خواندن است."],
["قدم بعدی پرستاری چیست؟",["دستور اجرای بالینی","مکالمه بیمار و خانواده","حذف مسیر"],1,"فقط آموزش زبان مکالمه، نه اجرای بالینی."],
["در این ممیزی چه چیزی کپی شد؟",["متن کتاب‌ها","هیچ‌چیز؛ فقط نام و سطح دیده شد","تمرین‌ها"],1,"هیچ فایل تجاری دانلود یا کپی نشد."]]}
]

html_block = """
<!-- queue-64-68-v1-html -->
<div id="batch4View" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="batch4Back" type="button">→ برگشت به تمرین‌ها</button>
<div class="lesson-head"><h2>بسته چهارم: از seit تا عبارت طبیعی</h2><div class="de" dir="ltr">Zeit · Modalverben · Redemittel · Audit</div>
<p>پنج بخش تازه یکجا: تفاوت seit و vor، قانون محل کار با müssen و sollen و dürfen، عبارت رسمی جلسه و ایمیل، عبارت طبیعی محاوره‌ای جاافتاده و چک‌لیست ممیزی پوشش خواندن و پرستاری و مسیر A1 تا B1. همه متن‌ها و تمرین‌ها اصل همین اپ‌اند.</p></div>
<section class="p0-card" aria-label="بسته چهارم"><div id="batch4Body"></div></section>
</div></div>
<!-- /queue-64-68-v1-html -->
"""

js = """
<script>
/* ===== بسته صف ۶۴ تا ۶۸ (2026-12-31، اجازه صریح محمدجواد) =====
   همه محتوا اصل است؛ از کانال فقط موضوع گرفته شده. */
(function(){
"use strict";
var body=document.getElementById("batch4Body"); if(!body)return;
function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function fa(n){return typeof window.faNum==="function"?window.faNum(n):String(n);}
function mix(x){return typeof window.mixText==="function"?window.mixText(x):esc(x);}
function speakB(t,slow){if(!("speechSynthesis" in window))return;speechSynthesis.cancel();
 var u=new SpeechSynthesisUtterance(t);u.lang="de-DE";u.rate=slow?0.6:0.92;
 if(typeof pickGermanVoices==="function"){var p=pickGermanVoices();
  if(p&&(p.female||p.male))u.voice=p.female||p.male;}
 speechSynthesis.speak(u);}
function saved(de){return !!(window.state&&window.state.srs&&window.state.srs["batch4:"+de]);}
function saveW(de,faText){if(!(window.state&&window.state.srs))return;
 var id="batch4:"+de,r=window.state.srs[id]||{level:0,wrong:0};
 r.level=0;r.due=Date.now();r.story={de:de,fa:faText};window.state.srs[id]=r;
 if(typeof saveProgress==="function")saveProgress();
 if(typeof renderSrsStatus==="function")renderSrsStatus();}
var SECTIONS=__DATA__;
function renderHome(){
 body.innerHTML="<p class='mini'>"+fa(SECTIONS.length)+" بخش تازه؛ هر بخش کارت، شنیدن عادی و آهسته، ذخیره در جعبه مرور و تمرین فوری دارد.</p>"+
 "<div class='hub-list'>"+SECTIONS.map(function(s,i){
  return "<button class='hub-item' data-b4sec='"+i+"'><b>"+esc(s.title)+"</b><span>"+esc(s.level)+" · "+fa(s.cards.length)+" کارت · "+fa(s.quiz.length)+" تمرین</span></button>";}).join("")+"</div>";
 body.querySelectorAll("[data-b4sec]").forEach(function(b){b.onclick=function(){renderSection(SECTIONS[+b.getAttribute("data-b4sec")]);};});
}
function renderSection(sec){
 body.innerHTML="<button class='back-btn' id='batch4Home'>→ همه بخش‌ها</button>"+
 "<h3>"+esc(sec.title)+" <small>"+esc(sec.level)+"</small></h3><p>"+esc(sec.intro)+"</p>"+
 sec.cards.map(function(c,i){return "<div class='phrase-card' style='padding:14px;margin:10px 0'>"+
  "<div dir='ltr' style='text-align:left;font-weight:900;font-size:1.05rem'>"+esc(c[0])+"</div>"+
  "<div>"+esc(c[1])+"</div>"+(c[2]?"<p class='mini' style='white-space:pre-line'>"+esc(c[2])+"</p>":"")+
  (c[3]?"<div dir='ltr' style='text-align:left'>"+esc(c[3])+"</div><div class='mini'>"+esc(c[4]||"")+"</div>":"")+
  "<div class='row'><button class='chip' data-b4speak='"+i+"'>🔊 گوش کن</button>"+
  "<button class='chip' data-b4slow='"+i+"'>🐢 آهسته</button>"+
  "<button class='chip' data-b4save='"+i+"'>"+(saved(c[0])?"✓ در مرور":"＋ ذخیره در مرور")+"</button></div></div>";}).join("")+
 "<h4>تمرین فوری</h4>"+sec.quiz.map(function(q,qi){
  return "<div class='phrase-card qz-card'><div class='qz-q'><span class='qz-num'>"+fa(qi+1)+"</span><b class='qz-qtext'>"+mix(q[0])+"</b></div><div class='qz-opts'>"+
  q[1].map(function(opt,oi){return "<button type='button' class='qz-opt' dir='auto' data-b4q='"+qi+"' data-b4o='"+oi+"'>"+mix(opt)+"</button>";}).join("")+
  "</div><p class='mini qz-feed' id='b4Feed"+qi+"'></p></div>";}).join("");
 document.getElementById("batch4Home").onclick=function(){renderHome();window.scrollTo({top:0,behavior:"instant"});};
 body.querySelectorAll("[data-b4speak]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-b4speak")];speakB(c[3]||c[0],false);};});
 body.querySelectorAll("[data-b4slow]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-b4slow")];speakB(c[3]||c[0],true);};});
 body.querySelectorAll("[data-b4save]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-b4save")];saveW(c[0],c[1]);b.textContent="✓ در مرور";};});
 body.querySelectorAll("[data-b4q]").forEach(function(b){b.onclick=function(){
  var qi=+b.getAttribute("data-b4q"),oi=+b.getAttribute("data-b4o"),q=sec.quiz[qi];
  var feed=document.getElementById("b4Feed"+qi);
  if(oi===q[2]){feed.textContent="✓ درست است. "+q[3];
   if(window.state){window.state.xp=(window.state.xp||0)+2;if(typeof saveProgress==="function")saveProgress();}}
  else feed.textContent="✗ نه؛ دوباره فکر کن. "+q[3];};});
 window.scrollTo({top:0,behavior:"instant"});
}
function openBatch4(){if(typeof showOnly==="function")showOnly("batch4View");renderHome();window.scrollTo({top:0,behavior:"instant"});}
window.openBatch4=openBatch4;
var back=document.getElementById("batch4Back");
if(back)back.onclick=function(){showOnly("practiceView");};
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!document.getElementById("batch4Hub")){
 var b=document.createElement("button");b.className="hub-item";b.id="batch4Hub";b.type="button";
 b.innerHTML="<b>بسته چهارم: از seit تا عبارت طبیعی</b><span>پنج بخش تازه: seit و vor، قانون محل کار، عبارت رسمی و طبیعی و ممیزی پوشش</span>";
 b.onclick=openBatch4;hub.insertBefore(b,hub.firstChild);
}
})();
</script>
"""
js = js.replace("__DATA__", json.dumps(SECTIONS, ensure_ascii=False))

anchor = "<!-- /queue-49-63-v1-html -->"
assert anchor in s, "anchor missing"
s = s.replace(anchor, anchor + html_block, 1)
assert "</body>" in s
s = s.replace("</body>", js + "\n</body>", 1)

old_views = '"batch2View","batch3View","roadmapView"'
assert old_views in s
s = s.replace(old_views, '"batch2View","batch3View","batch4View","roadmapView"', 1)
old_nav = 'batch2View:"navPractice",batch3View:"navPractice",roadmapView'
assert old_nav in s
s = s.replace(old_nav, 'batch2View:"navPractice",batch3View:"navPractice",batch4View:"navPractice",roadmapView', 1)

old_change = '<li><span class="af-dot"></span><span><b>بسته سوم</b> در تمرین‌ها: واژه‌های مجاز هشت شغل از منابع آزاد، جمله‌های شروع کار و شغل با جمله موصولی.</span></li>'
new_change = '<li><span class="af-dot"></span><span><b>بسته چهارم</b> در تمرین‌ها: seit و vor، قانون محل کار، عبارت رسمی و طبیعی و ممیزی پوشش.</span></li>\n    ' + old_change
assert old_change in s
s = s.replace(old_change, new_change, 1)
last = '\n    <li><span class="af-dot"></span><span><b>حساب و اشتراک یکی شدند</b> و زیر دکمه آدمک رفتند؛ صفحه اول خلوت‌تر شد.</span></li>'
s = s.replace(last, "", 1)

p.write_text(s, encoding="utf-8")
print("sections", len(SECTIONS), "cards", sum(len(x["cards"]) for x in SECTIONS), "quiz", sum(len(x["quiz"]) for x in SECTIONS), "bytes", len(s.encode()))
