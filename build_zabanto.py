import pathlib
root = pathlib.Path.home() / "workspace/tools/almani-rooy-reil"
p = root / "index.html"
s = p.read_text()
assert "zabanto-v1" not in s

html = '''
<!-- zabanto-v1-html -->
<div id="smartView" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="smartBack" type="button">→ برگشت به تمرین‌ها</button>
<div class="lesson-head"><h2>مسیر هوشمند من</h2><div class="de" dir="ltr">Einstufung · Tagesplan · Shadowing · Podcast</div>
<p>تعیین سطح کوتاه، برنامه روزانه بر اساس نتیجه، چالش پنج‌دقیقه‌ای، سایه‌خوانی جمله‌به‌جمله، پادکست هم‌سطح با متن و دوئل دوستانه با کد. همه متن‌ها و سؤال‌ها اصل همین اپ‌اند.</p></div>
<section class="p0-card" aria-label="مسیر هوشمند"><div id="smartBody"></div></section>
</div></div>
<!-- /zabanto-v1-html -->
'''
s = s.replace('<div id="practiceView"', html + '<div id="practiceView"', 1)
s = s.replace('"batchView"]', '"batchView","smartView"]', 1)
s = s.replace('batchView:"navPractice"', 'batchView:"navPractice",smartView:"navPractice"', 1)

js = r'''
<script>
/* zabanto-v1: مکانیک‌های برگرفته از بررسی «زبان تو» با محتوای کاملاً اصل:
   تعیین سطح + برنامه روزانه، چالش ۵ دقیقه‌ای، shadowing، پادکست هم‌سطح، لیگ شخصی و دوئل با کد.
   لیگ آنلاین واقعی نیازمند حساب کاربری و سرور است؛ اینجا صادقانه «لیگ شخصی» است و رقیب ساختگی ندارد. */
(function(){
"use strict";
var body=document.getElementById("smartBody"); if(!body)return;
var KEY="smart-path-v1";
function load(){try{return JSON.parse(localStorage.getItem(KEY)||"{}");}catch(e){return{};}}
function store(o){try{localStorage.setItem(KEY,JSON.stringify(o));}catch(e){}}
var st=load(); st.shadowDone=st.shadowDone||{};
function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function fa(n){return typeof window.faNum==="function"?window.faNum(n):String(n);}
function today(){var d=new Date();return d.getFullYear()+"-"+(d.getMonth()+1)+"-"+d.getDate();}
function seedOf(str){var h=2166136261;for(var i=0;i<str.length;i++){h^=str.charCodeAt(i);h=Math.imul(h,16777619);}return h>>>0;}
function rng(seed){var a=seed>>>0;return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function seededPick(arr,n,seedStr){var r=rng(seedOf(seedStr)),a=arr.slice();
 for(var i=a.length-1;i>0;i--){var j=Math.floor(r()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a.slice(0,n);}
function speak(t,slow,female){if(!("speechSynthesis" in window))return;speechSynthesis.cancel();
 var u=new SpeechSynthesisUtterance(t);u.lang="de-DE";u.rate=slow?0.6:0.92;
 if(typeof pickGermanVoices==="function"){var p=pickGermanVoices();
  if(p){var v=female?(p.female||p.male):(p.male||p.female);if(v)u.voice=v;
   if(p.female&&p.male&&p.female===p.male)u.pitch=female?1.18:0.72;}}
 speechSynthesis.speak(u);}
function speakLines(lines){if(!("speechSynthesis" in window))return;speechSynthesis.cancel();
 lines.forEach(function(l){var u=new SpeechSynthesisUtterance(l[1]);u.lang="de-DE";u.rate=0.9;
  var female=(l[0]==="F");
  if(typeof pickGermanVoices==="function"){var p=pickGermanVoices();
   if(p){var v=female?(p.female||p.male):(p.male||p.female);if(v)u.voice=v;
    if(p.female&&p.male&&p.female===p.male)u.pitch=female?1.18:0.72;}}
  speechSynthesis.speak(u);});}
function saveWord(de,faText){if(!(window.state&&window.state.srs))return;
 var id="smart:"+de,r=window.state.srs[id]||{level:0,wrong:0};
 r.level=0;r.due=Date.now();r.story={de:de,fa:faText};window.state.srs[id]=r;
 if(typeof saveProgress==="function")saveProgress();
 if(typeof renderSrsStatus==="function")renderSrsStatus();}
function xp(key,pts){if(typeof awardXp==="function")awardXp(key,pts);}
function homeBtn(){return "<button class='back-btn' id='smartHome'>→ همه بخش‌های مسیر هوشمند</button>";}
function bindHome(){var b=document.getElementById("smartHome");if(b)b.onclick=function(){stopTimer();renderHome();window.scrollTo({top:0,behavior:"instant"});};}
var timer=null;
function stopTimer(){if(timer){clearInterval(timer);timer=null;}
 if("speechSynthesis" in window)speechSynthesis.cancel();}

/* ---------- تعیین سطح: ۲۰ سؤال اصل، A1 تا B2 ---------- */
var PLACE=[
["A1","واژه","«ایستگاه قطار» به آلمانی؟",["der Bahnhof","die Küche","das Fenster","der Garten"],0,"der Bahnhof یعنی ایستگاه قطار."],
["A1","گرامر","Ich ___ aus dem Iran.",["ist","bin","sind","seid"],1,"با ich فعل bin می‌آید."],
["A1","واژه","عدد «پانزده»؟",["fünfzig","fünf","fünfzehn","fünfhundert"],2,"fünfzehn = ۱۵ و fünfzig = ۵۰."],
["A1","گرامر","___ heißt du?",["Wo","Was","Wer","Wie"],3,"برای پرسیدن نام: Wie heißt du?"],
["A1","خواندن","«Der Zug kommt um neun Uhr an.» یعنی؟",["قطار ساعت نه حرکت می‌کند","قطار ساعت نه می‌رسد","قطار نه واگن دارد","قطار دیر کرده است"],1,"ankommen یعنی رسیدن."],
["A2","گرامر","Gestern ___ ich lange gearbeitet.",["habe","bin","war","werde"],0,"گذشته کامل arbeiten با haben ساخته می‌شود."],
["A2","واژه","«قرار ملاقات» در محل کار؟",["der Urlaub","der Termin","die Pause","der Lohn"],1,"der Termin یعنی قرار/وقت ملاقات."],
["A2","گرامر","Ich fahre mit dem Zug, ___ es schneller ist.",["aber","denn","weil","oder"],2,"weil دلیل می‌آورد و فعل را به آخر می‌برد."],
["A2","شنیدن/خواندن","«Die Besprechung fällt heute aus.» یعنی؟",["جلسه امروز برگزار نمی‌شود","جلسه امروز طولانی است","جلسه به فردا افتاد","جلسه شروع شد"],0,"ausfallen یعنی برگزار نشدن."],
["A2","گرامر","Kannst du mir bitte ___?",["helfen","hilfst","geholfen","Hilfe"],0,"بعد از können مصدر helfen می‌آید."],
["B1","گرامر","Wenn ich Zeit ___, würde ich mehr üben.",["habe","hätte","hatte","haben"],1,"جمله شرطی غیرواقعی با hätte ساخته می‌شود."],
["B1","واژه","«مسئولیت»؟",["die Verantwortung","die Verspätung","die Verbindung","die Versicherung"],0,"die Verantwortung یعنی مسئولیت."],
["B1","گرامر","Das Formular muss bis Freitag ___ werden.",["ausfüllen","ausgefüllt","ausfüllte","auszufüllen"],1,"مجهول با muss + اسم مفعول + werden."],
["B1","خواندن","«Obwohl der Zug Verspätung hatte, erreichte sie den Termin.» یعنی؟",["چون قطار دیر کرد به قرار نرسید","با اینکه قطار دیر کرد، به قرار رسید","قطار سر وقت بود","قرار لغو شد"],1,"obwohl یعنی با اینکه."],
["B1","گرامر","Ich interessiere mich ___ die neue Stelle.",["an","auf","für","über"],2,"sich interessieren für یعنی علاقه‌مند بودن به."],
["B2","گرامر","Der Bericht, ___ gestern vorgelegt wurde, ist sehr ausführlich.",["den","der","dem","dessen"],1,"ضمیر موصولی فاعلی مذکر: der."],
["B2","واژه","«به تعویق انداختن» رسمی؟",["verschieben","versprechen","verstehen","versuchen"],0,"einen Termin verschieben یعنی قرار را جابه‌جا کردن."],
["B2","گرامر","Je früher wir beginnen, ___ besser.",["so","desto","als","wie"],1,"ساختار je … desto یعنی هرچه … همان‌قدر."],
["B2","خواندن","«Die Maßnahme stieß auf Zustimmung, wenngleich Bedenken blieben.» یعنی؟",["همه مخالف بودند","موافقت شد، هرچند نگرانی‌هایی ماند","اقدام لغو شد","نگرانی‌ها رفع شد"],1,"wenngleich یعنی هرچند."],
["B2","گرامر","Es wird erwartet, dass die Kosten ___ .",["sinken werden","sinken wird","gesunken","sänken"],0,"فاعل جمع die Kosten با werden می‌آید."]
];
var PLAN={
"A1":[["درس‌های پایه و واژه‌های روز","course"],["گرامر A1 قدم‌به‌قدم","grammar"],["چالش پنج‌دقیقه‌ای امروز","challenge"],["سایه‌خوانی جمله‌های ساده","shadow"]],
"A2":[["مأموریت شغلی روز","mission"],["داستان شغلی تعاملی","story"],["پادکست هم‌سطح A2","podcast"],["سایه‌خوانی","shadow"]],
"B1":[["نردبان جمله شغلی","ladder"],["خبر آلمانی سطح B1","news"],["پادکست هم‌سطح B1","podcast"],["جعبه‌ابزار: موقعیت‌های کاری","batch"]],
"B2":[["شبیه‌ساز telc B2","telc"],["گرامر B2","grammar"],["پادکست هم‌سطح B2","podcast"],["جعبه‌ابزار: نظر دادن و بحث","batch"]]
};
function goPlan(k){
 if(k==="mission"&&window.openMission)return window.openMission();
 if(k==="story"&&window.openStory)return window.openStory();
 if(k==="ladder"&&window.openLadder)return window.openLadder();
 if(k==="telc"&&window.openTelc)return window.openTelc();
 if(k==="batch"&&window.openBatch)return window.openBatch();
 if(k==="challenge")return renderChallenge();
 if(k==="shadow")return renderShadow(0);
 if(k==="podcast")return renderPodcast();
 if(k==="course")return showOnly("courseView");
 if(k==="grammar")return showOnly("grammarView");
 if(k==="news")return showOnly("newsView");
 renderHome();
}
function planHtml(level){
 return "<h4>برنامه روزانه پیشنهادی برای سطح "+esc(level)+"</h4><div class='hub-list'>"+
 PLAN[level].map(function(x,i){return "<button class='hub-item' data-plan='"+x[1]+"'><b>"+fa(i+1)+". "+esc(x[0])+"</b><span>بزن تا مستقیم بروی سراغش</span></button>";}).join("")+"</div>"+
 "<p class='mini'>ترتیب را می‌توانی عوض کنی؛ مهم این است که هر روز هر چهار مهارت کمی تمرین شوند، نه اینکه همه را یکجا تمام کنی.</p>";
}
function bindPlan(){body.querySelectorAll("[data-plan]").forEach(function(b){b.onclick=function(){goPlan(b.getAttribute("data-plan"));};});}
function renderPlacement(){
 var i=0,answers=[];
 function step(){
  if(i>=PLACE.length)return finish();
  var q=PLACE[i];
  body.innerHTML=homeBtn()+"<h3>تعیین سطح کوتاه</h3>"+
  "<p class='mini'>سؤال "+fa(i+1)+" از "+fa(PLACE.length)+" · "+esc(q[0])+" · "+esc(q[1])+" — حدس هم بزنی اشکالی ندارد؛ نتیجه فقط برای برنامه‌ریزی است، نه نمره رسمی.</p>"+
  "<div class='story-progress'>"+PLACE.map(function(_,j){return "<i class='"+(j<i?"done":j===i?"now":"")+"'></i>";}).join("")+"</div>"+
  "<div class='phrase-card' style='padding:16px;margin:10px 0'><b>"+esc(q[2])+"</b>"+
  q[3].map(function(o,oi){return "<button class='chip' style='display:block;width:100%;text-align:right;margin:8px 0;padding:12px' data-pa='"+oi+"'>"+esc(o)+"</button>";}).join("")+"</div>";
  bindHome();
  body.querySelectorAll("[data-pa]").forEach(function(b){b.onclick=function(){
   answers.push(+b.getAttribute("data-pa")===q[4]);i++;step();};});
 }
 function finish(){
  var per={},skill={};
  PLACE.forEach(function(q,j){per[q[0]]=per[q[0]]||[0,0];per[q[0]][1]++;if(answers[j])per[q[0]][0]++;
   skill[q[1]]=skill[q[1]]||[0,0];skill[q[1]][1]++;if(answers[j])skill[q[1]][0]++;});
  var level="A1";
  ["A1","A2","B1","B2"].forEach(function(l){if(per[l][0]>=3)level=l;});
  if(per.A1[0]<3)level="A1";
  var total=answers.filter(Boolean).length;
  st.level=level;st.levelDate=today();store(st);
  xp("smart-placement-"+today(),10);
  body.innerHTML=homeBtn()+"<h3>نتیجه تعیین سطح: "+esc(level)+"</h3>"+
  "<p>"+fa(total)+" پاسخ درست از "+fa(PLACE.length)+". این برآورد داخلی اپ است تا برنامه‌ات درست چیده شود؛ جای آزمون رسمی Goethe یا telc را نمی‌گیرد.</p>"+
  "<div class='phrase-card' style='padding:14px;margin:10px 0'><b>به تفکیک سطح</b>"+
  ["A1","A2","B1","B2"].map(function(l){return "<div>"+l+": "+fa(per[l][0])+" از "+fa(per[l][1])+"</div>";}).join("")+
  "<b style='display:block;margin-top:10px'>به تفکیک مهارت</b>"+
  Object.keys(skill).map(function(k){return "<div>"+esc(k)+": "+fa(skill[k][0])+" از "+fa(skill[k][1])+"</div>";}).join("")+"</div>"+
  planHtml(level)+
  "<div class='row'><button class='ctl' id='placeAgain'>دوباره تعیین سطح</button></div>";
  bindHome();bindPlan();
  document.getElementById("placeAgain").onclick=renderPlacement;
  window.scrollTo({top:0,behavior:"instant"});
 }
 step();window.scrollTo({top:0,behavior:"instant"});
}

/* ---------- چالش پنج‌دقیقه‌ای و دوئل: بانک اصل مشترک ---------- */
var BANK=[
["آرتیکل درست؟ ___ Zug",["der","die","das"],0,"der Zug"],
["آرتیکل درست؟ ___ Arbeit",["der","die","das"],1,"die Arbeit"],
["آرتیکل درست؟ ___ Formular",["der","die","das"],2,"das Formular"],
["معنی «Verspätung»؟",["تأخیر","بلیت","سکو","واگن"],0,"die Verspätung یعنی تأخیر."],
["معنی «Besprechung»؟",["استراحت","جلسه","حقوق","تعطیلات"],1,"die Besprechung یعنی جلسه."],
["Ich ___ morgen um sechs Uhr auf.",["stehe","steht","stehen","stand"],0,"aufstehen جداشدنی است: ich stehe … auf."],
["Wir fahren ___ dem Bus zur Arbeit.",["mit","bei","von","zu"],0,"وسیله نقلیه با mit می‌آید."],
["گذشته «gehen»؟",["gegangen","gegeht","gingen wir","geht"],0,"gehen → ist gegangen."],
["«لطفاً آهسته‌تر صحبت کنید»؟",["Sprechen Sie bitte langsamer.","Sprechen Sie bitte lauter.","Sprechen Sie bitte später.","Sprechen Sie bitte morgen."],0,"langsamer یعنی آهسته‌تر."],
["مخالف «früh»؟",["spät","schnell","laut","neu"],0,"früh ↔ spät."],
["Sie hat den Termin ___.",["verschoben","verschieben","verschiebt","verschobenen"],0,"گذشته کامل: hat … verschoben."],
["معنی «zuverlässig»؟",["قابل اعتماد","خسته","گران","شلوغ"],0,"zuverlässig یعنی قابل اعتماد."],
["___ du mir helfen?",["Kannst","Können","Kann","Könnt"],0,"با du: kannst."],
["Das ist der Kollege, ___ mir geholfen hat.",["der","den","dem","dessen"],0,"ضمیر موصولی فاعلی: der."],
["«درخواست دادن برای شغل»؟",["sich bewerben","sich freuen","sich erinnern","sich beeilen"],0,"sich bewerben um eine Stelle."],
["عدد «سی‌وپنج»؟",["fünfunddreißig","dreißigfünf","fünfzehn","dreiundfünfzig"],0,"fünfunddreißig = ۳۵."],
["Ich warte ___ den Zug.",["auf","an","über","für"],0,"warten auf یعنی منتظر چیزی بودن."],
["جمله درست؟",["Morgen ich arbeite.","Morgen arbeite ich.","Ich morgen arbeite.","Arbeite morgen ich."],1,"فعل همیشه جای دوم است."],
["معنی «Erfahrung»؟",["تجربه","آموزش","قرارداد","درآمد"],0,"die Erfahrung یعنی تجربه."],
["Er arbeitet, ___ Geld zu verdienen.",["um","damit er","weil","obwohl"],0,"um … zu برای هدف است."],
["جمع «der Wagen»؟",["die Wagen","die Wägen","die Wagons","die Wagene"],0,"جمع Wagen همان Wagen است."],
["«موفق باشید!» در کار؟",["Viel Erfolg!","Gute Nacht!","Auf Wiedersehen!","Guten Appetit!"],0,"Viel Erfolg یعنی موفق باشی."],
["Sie ___ seit zwei Jahren hier.",["arbeitet","arbeitete gestern","wird arbeiten","gearbeitet"],0,"seit با حال ساده می‌آید."],
["معنی «Schicht»؟",["شیفت کاری","پله","لایه غذا","نوبت دکتر"],0,"die Schicht یعنی شیفت."],
["Welcher Satz ist höflich?",["Gib mir das!","Könnten Sie mir das bitte geben?","Ich will das jetzt.","Mach schnell!"],1,"Könnten Sie … bitte مؤدبانه است."],
["Das Wetter ist heute ___ als gestern.",["besser","gut","am besten","guter"],0,"صفت تفضیلی gut می‌شود besser."],
["معنی «pünktlich»؟",["سر وقت","آرام","دقیق در حساب","مهربان"],0,"pünktlich یعنی سر وقت."],
["Ich habe keine Zeit, ___ ich arbeiten muss.",["weil","aber","oder","denn ich"],0,"weil دلیل می‌آورد."],
["«رزومه» به آلمانی؟",["der Lebenslauf","die Lebenszeit","der Laufweg","das Leben"],0,"der Lebenslauf یعنی رزومه."],
["Wenn es regnet, ___ wir zu Hause.",["bleiben","blieben wir gestern","bleibt ihr","geblieben"],0,"شرط واقعی با حال ساده."]
];
function runQuiz(qs,title,opts){
 opts=opts||{};var i=0,score=0,left=opts.seconds||0;
 function head(){return homeBtn()+"<h3>"+esc(title)+"</h3>"+
  "<p class='mini'>سؤال "+fa(i+1)+" از "+fa(qs.length)+" · امتیاز تا اینجا: "+fa(score)+
  (opts.seconds?" · زمان باقی‌مانده: <b id='smartClock'>"+fa(Math.floor(left/60))+":"+fa(("0"+(left%60)).slice(-2))+"</b>":"")+"</p>"+
  "<div class='story-progress'>"+qs.map(function(_,j){return "<i class='"+(j<i?"done":j===i?"now":"")+"'></i>";}).join("")+"</div>";}
 function step(){
  if(i>=qs.length)return finish(false);
  var q=qs[i];
  body.innerHTML=head()+"<div class='phrase-card' style='padding:16px;margin:10px 0'><b>"+esc(q[0])+"</b>"+
  q[1].map(function(o,oi){return "<button class='chip' style='display:block;width:100%;text-align:right;margin:8px 0;padding:12px' data-qa='"+oi+"'>"+esc(o)+"</button>";}).join("")+
  "<p class='mini' id='smartFb'></p></div>";
  bindHome();
  body.querySelectorAll("[data-qa]").forEach(function(b){b.onclick=function(){
   var ok=+b.getAttribute("data-qa")===q[2];if(ok)score++;
   document.getElementById("smartFb").textContent=(ok?"✅ درست! ":"❌ نه. ")+q[3];
   body.querySelectorAll("[data-qa]").forEach(function(x){x.disabled=true;});
   setTimeout(function(){i++;step();},900);};});
 }
 function finish(timeUp){
  stopTimer();
  var msg=opts.onDone?opts.onDone(score,qs.length):"";
  body.innerHTML=homeBtn()+"<h3>"+(timeUp?"وقت تمام شد":"تمام شد")+"</h3>"+
  "<p>امتیاز تو: <b>"+fa(score)+" از "+fa(qs.length)+"</b></p>"+msg+
  "<div class='row'><button class='btn btn-amber' id='quizAgain'>دوباره</button></div>";
  bindHome();
  document.getElementById("quizAgain").onclick=function(){opts.again?opts.again():renderHome();};
  window.scrollTo({top:0,behavior:"instant"});
 }
 if(opts.seconds){timer=setInterval(function(){left--;
   var c=document.getElementById("smartClock");
   if(c)c.textContent=fa(Math.floor(Math.max(left,0)/60))+":"+fa(("0"+(Math.max(left,0)%60)).slice(-2));
   if(left<=0)finish(true);},1000);}
 step();window.scrollTo({top:0,behavior:"instant"});
}
function renderChallenge(){
 var qs=seededPick(BANK,10,"challenge-"+today());
 runQuiz(qs,"چالش پنج‌دقیقه‌ای امروز",{seconds:300,again:renderChallenge,
  onDone:function(score){xp("smart-challenge-"+today(),score*2);
   return "<p class='mini'>سؤال‌های امروز برای همه یکسان و بر اساس تاریخ چیده شده‌اند. XP این چالش روزی یک بار داده می‌شود؛ تکرارش برای تمرین آزاد است.</p>";}});
}

/* ---------- سایه‌خوانی ---------- */
var SHADOW=[
["A1","Guten Morgen, ich heiße Sara und arbeite hier.","صبح بخیر، من سارا هستم و اینجا کار می‌کنم."],
["A1","Der Zug fährt um acht Uhr ab.","قطار ساعت هشت حرکت می‌کند."],
["A2","Könnten Sie mir bitte zeigen, wo der Ausgang ist?","می‌شود لطفاً نشانم بدهید خروجی کجاست؟"],
["A2","Ich habe heute Spätschicht und komme erst um Mitternacht nach Hause.","امروز شیفت عصر دارم و تازه نیمه‌شب به خانه می‌رسم."],
["A2","Wenn der Zug Verspätung hat, informiere ich die Fahrgäste sofort.","اگر قطار تأخیر داشته باشد، فوراً مسافران را خبر می‌کنم."],
["B1","Wir müssen den Plan ändern, weil zwei Kollegen krank sind.","باید برنامه را عوض کنیم، چون دو همکار بیمارند."],
["B1","Je ruhiger Sie sprechen, desto besser versteht man Sie.","هرچه آرام‌تر صحبت کنید، بهتر فهمیده می‌شوید."],
["B1","Ich würde mich freuen, wenn Sie mir eine Rückmeldung geben könnten.","خوشحال می‌شوم اگر بتوانید به من بازخورد بدهید."],
["B1","Obwohl die Arbeit anstrengend ist, macht sie mir viel Freude.","با اینکه کار خسته‌کننده است، برایم لذت زیادی دارد."],
["B2","Die Entscheidung wurde getroffen, nachdem alle Bedenken ausgeräumt waren.","تصمیم بعد از آن گرفته شد که همه نگرانی‌ها برطرف شده بود."],
["B2","Es kommt darauf an, wie zuverlässig die Verbindung am Wochenende ist.","بستگی دارد اتصال در آخر هفته چقدر قابل اعتماد باشد."],
["B2","Wer Verantwortung übernimmt, sollte auch bereit sein, Fehler offen anzusprechen.","کسی که مسئولیت می‌پذیرد، باید آماده باشد خطاها را هم آشکارا مطرح کند."]
];
function renderShadow(idx){
 idx=Math.max(0,Math.min(SHADOW.length-1,idx||0));
 var s=SHADOW[idx],hidden=false;
 var doneCount=Object.keys(st.shadowDone).length;
 function draw(){
  body.innerHTML=homeBtn()+"<h3>سایه‌خوانی جمله‌به‌جمله</h3>"+
  "<p class='mini'>جمله "+fa(idx+1)+" از "+fa(SHADOW.length)+" · سطح "+esc(s[0])+" · انجام‌شده: "+fa(doneCount)+" از "+fa(SHADOW.length)+"</p>"+
  "<p>روش: اول گوش کن، بعد هم‌زمان با صدا بلند تکرار کن، بعد متن را پنهان کن و از حفظ بگو.</p>"+
  "<div class='phrase-card' style='padding:16px;margin:10px 0'>"+
  (hidden?"<div dir='ltr' style='text-align:left;font-weight:900'>••••••••••••</div>":
   "<div dir='ltr' style='text-align:left;font-weight:900;font-size:1.1rem;line-height:1.9'>"+esc(s[1])+"</div><div>"+esc(s[2])+"</div>")+
  "<div class='row' style='margin-top:12px'>"+
  "<button class='chip' id='shPlay'>🔊 گوش کن</button>"+
  "<button class='chip' id='shSlow'>🐢 آهسته</button>"+
  "<button class='chip' id='shHide'>"+(hidden?"👁 نشان بده":"🙈 پنهان کن")+"</button>"+
  "<button class='chip' id='shSave'>＋ ذخیره در مرور</button></div></div>"+
  "<div class='row'><button class='ctl' id='shPrev'>قبلی</button>"+
  "<button class='btn btn-amber' id='shDone'>"+(st.shadowDone[idx]?"✓ انجام شد":"انجامش دادم")+"</button>"+
  "<button class='ctl' id='shNext'>بعدی</button></div>";
  bindHome();
  document.getElementById("shPlay").onclick=function(){speak(s[1],false,idx%2===0);};
  document.getElementById("shSlow").onclick=function(){speak(s[1],true,idx%2===0);};
  document.getElementById("shHide").onclick=function(){hidden=!hidden;draw();};
  document.getElementById("shSave").onclick=function(){saveWord(s[1],s[2]);this.textContent="✓ در مرور";};
  document.getElementById("shPrev").onclick=function(){renderShadow(idx-1);};
  document.getElementById("shNext").onclick=function(){renderShadow(idx+1);};
  document.getElementById("shDone").onclick=function(){
   if(!st.shadowDone[idx]){st.shadowDone[idx]=true;store(st);xp("smart-shadow-"+idx,3);}
   renderShadow(Math.min(SHADOW.length-1,idx+1));};
 }
 draw();window.scrollTo({top:0,behavior:"instant"});
}

/* ---------- پادکست هم‌سطح ---------- */
var POD=[
{level:"A2",title:"صبح در ایستگاه",lines:[
["F","Guten Morgen, Jonas. Dein Zug hat heute zehn Minuten Verspätung.","صبح بخیر یوناس. قطارت امروز ده دقیقه تأخیر دارد."],
["M","Oh nein. Dann verpasse ich meinen Anschluss in Hannover.","اوه نه. پس اتصالم در هانوفر را از دست می‌دهم."],
["F","Keine Sorge. Der nächste Zug fährt zwanzig Minuten später.","نگران نباش. قطار بعدی بیست دقیقه دیرتر حرکت می‌کند."],
["M","Gut. Dann trinke ich noch einen Kaffee und rufe im Büro an.","خوب است. پس یک قهوه دیگر می‌خورم و به اداره زنگ می‌زنم."]],
vocab:[["die Verspätung","تأخیر"],["der Anschluss","اتصال/قطار بعدی"],["sich Sorgen machen","نگران بودن"]],
quiz:[["قطار یوناس چقدر تأخیر دارد؟",["ده دقیقه","بیست دقیقه","یک ساعت"],0,"ده دقیقه تأخیر دارد."],
["قطار بعدی کی حرکت می‌کند؟",["فوراً","بیست دقیقه دیرتر","فردا"],1,"بیست دقیقه دیرتر حرکت می‌کند."],
["یوناس چه کار می‌کند؟",["به خانه برمی‌گردد","قهوه می‌خورد و به اداره زنگ می‌زند","بلیت را پس می‌دهد"],1,"قهوه و تماس با اداره."]]},
{level:"B1",title:"برنامه شیفت تازه",lines:[
["M","Ab nächster Woche arbeiten wir in einem neuen Schichtplan.","از هفته آینده با برنامه شیفت تازه‌ای کار می‌کنیم."],
["F","Das habe ich gehört. Ändert sich auch unsere Pause?","شنیده‌ام. استراحت ما هم عوض می‌شود؟"],
["M","Ja, die Pause ist jetzt länger, aber sie beginnt später.","بله، استراحت حالا طولانی‌تر است، اما دیرتر شروع می‌شود."],
["F","Das finde ich gut, solange wir vorher Bescheid wissen.","به نظرم خوب است، تا وقتی از قبل خبر داشته باشیم."]],
vocab:[["der Schichtplan","برنامه شیفت"],["die Pause","استراحت"],["Bescheid wissen","خبر داشتن"]],
quiz:[["برنامه تازه از کی شروع می‌شود؟",["از فردا","از هفته آینده","از ماه آینده"],1,"از هفته آینده."],
["استراحت چه تغییری می‌کند؟",["کوتاه‌تر می‌شود","حذف می‌شود","طولانی‌تر و دیرتر می‌شود"],2,"طولانی‌تر است و دیرتر شروع می‌شود."],
["شرط موافقت زن چیست؟",["حقوق بیشتر","خبر داشتن از قبل","شیفت کمتر"],1,"از قبل خبر داشته باشند."]]},
{level:"B2",title:"بازخورد در تیم",lines:[
["F","Ich möchte ansprechen, dass unsere Übergaben oft zu kurz sind.","می‌خواهم مطرح کنم که تحویل‌دادن‌های ما اغلب خیلی کوتاه‌اند."],
["M","Da stimme ich dir zu. Wichtige Informationen gehen dabei verloren.","موافقم. اطلاعات مهمی در این میان از دست می‌رود."],
["F","Mein Vorschlag wäre, eine kurze Checkliste einzuführen.","پیشنهادم این است که یک چک‌لیست کوتاه راه بیندازیم."],
["M","Einverstanden, vorausgesetzt, sie bleibt übersichtlich.","موافقم، به شرطی که واضح و جمع‌وجور بماند."]],
vocab:[["die Übergabe","تحویل شیفت/کار"],["ansprechen","مطرح کردن"],["übersichtlich","واضح و جمع‌وجور"]],
quiz:[["مشکل تحویل‌ها چیست؟",["خیلی طولانی‌اند","خیلی کوتاه‌اند","وجود ندارند"],1,"اغلب خیلی کوتاه‌اند."],
["پیشنهاد زن چیست؟",["جلسه بیشتر","چک‌لیست کوتاه","گزارش ماهانه"],1,"چک‌لیست کوتاه."],
["شرط مرد چیست؟",["چک‌لیست واضح بماند","حقوق بیشتر شود","تیم بزرگ‌تر شود"],0,"واضح و جمع‌وجور بماند."]]}
];
function renderPodcast(){
 body.innerHTML=homeBtn()+"<h3>پادکست کوتاه هم‌سطح</h3>"+
 "<p class='mini'>هر قسمت را اول بدون متن گوش کن، بعد متن را باز کن و واژه‌ها را ذخیره کن. صدا با صدای آلمانی گوشی پخش می‌شود و کیفیتش به گوشی بستگی دارد.</p>"+
 "<div class='hub-list'>"+POD.map(function(p,i){
  return "<button class='hub-item' data-pod='"+i+"'><b>"+esc(p.title)+" · "+esc(p.level)+"</b><span>"+fa(p.lines.length)+" جمله · متن و ترجمه · "+fa(p.quiz.length)+" سؤال درک مطلب</span></button>";}).join("")+"</div>";
 bindHome();
 body.querySelectorAll("[data-pod]").forEach(function(b){b.onclick=function(){renderEpisode(+b.getAttribute("data-pod"));};});
 window.scrollTo({top:0,behavior:"instant"});
}
function renderEpisode(i){
 var p=POD[i],showText=false,showFa=false;
 function draw(){
  body.innerHTML=homeBtn()+"<h3>"+esc(p.title)+" <small>"+esc(p.level)+"</small></h3>"+
  "<div class='row'><button class='btn btn-amber' id='podPlay'>▶ پخش کامل</button>"+
  "<button class='ctl' id='podStop'>⏸ توقف</button>"+
  "<button class='chip' id='podText'>"+(showText?"پنهان کردن متن":"نشان دادن متن")+"</button>"+
  "<button class='chip' id='podFa'>"+(showFa?"پنهان کردن ترجمه":"ترجمه فارسی")+"</button></div>"+
  (showText?p.lines.map(function(l,j){
    return "<div class='phrase-card' style='padding:12px;margin:8px 0'><div dir='ltr' style='text-align:left'><b>"+(l[0]==="F"?"👩":"👨")+"</b> "+esc(l[1])+"</div>"+
    (showFa?"<div>"+esc(l[2])+"</div>":"")+
    "<div class='row'><button class='chip' data-podline='"+j+"'>🔊 این جمله</button>"+
    "<button class='chip' data-podslow='"+j+"'>🐢 آهسته</button></div></div>";}).join(""):"")+
  "<h4>واژه‌های این قسمت</h4>"+p.vocab.map(function(v,j){
    return "<div class='phrase-card' style='padding:10px;margin:6px 0'><span dir='ltr' style='font-weight:900'>"+esc(v[0])+"</span> — "+esc(v[1])+
    " <button class='chip' data-podvocab='"+j+"'>＋ مرور</button></div>";}).join("")+
  "<h4>درک مطلب</h4>"+p.quiz.map(function(q,qi){
    return "<div class='phrase-card' style='padding:14px;margin:10px 0'><b>"+fa(qi+1)+". "+esc(q[0])+"</b>"+
    q[1].map(function(o,oi){return "<button class='chip' style='display:block;width:100%;text-align:right;margin:6px 0;padding:10px' data-podq='"+qi+"-"+oi+"'>"+esc(o)+"</button>";}).join("")+
    "<p class='mini' id='podfb-"+qi+"'></p></div>";}).join("")+
  "<div class='row'><button class='ctl' id='podList'>→ همه قسمت‌ها</button></div>";
  bindHome();
  document.getElementById("podPlay").onclick=function(){speakLines(p.lines);};
  document.getElementById("podStop").onclick=function(){if("speechSynthesis" in window)speechSynthesis.cancel();};
  document.getElementById("podText").onclick=function(){showText=!showText;draw();};
  document.getElementById("podFa").onclick=function(){showFa=!showFa;draw();};
  document.getElementById("podList").onclick=renderPodcast;
  body.querySelectorAll("[data-podline]").forEach(function(b){b.onclick=function(){var l=p.lines[+b.getAttribute("data-podline")];speak(l[1],false,l[0]==="F");};});
  body.querySelectorAll("[data-podslow]").forEach(function(b){b.onclick=function(){var l=p.lines[+b.getAttribute("data-podslow")];speak(l[1],true,l[0]==="F");};});
  body.querySelectorAll("[data-podvocab]").forEach(function(b){b.onclick=function(){var v=p.vocab[+b.getAttribute("data-podvocab")];saveWord(v[0],v[1]);b.textContent="✓ در مرور";};});
  var correct={};
  body.querySelectorAll("[data-podq]").forEach(function(b){b.onclick=function(){
   var parts=b.getAttribute("data-podq").split("-"),q=p.quiz[+parts[0]],ok=+parts[1]===q[2];
   document.getElementById("podfb-"+parts[0]).textContent=(ok?"✅ درست! ":"❌ نه. ")+q[3];
   if(ok)correct[parts[0]]=true;
   if(Object.keys(correct).length===p.quiz.length)xp("smart-pod-"+i,15);};});
 }
 draw();window.scrollTo({top:0,behavior:"instant"});
}

/* ---------- لیگ شخصی و دوئل با کد ---------- */
function weekKey(){var d=new Date(),day=(d.getDay()+6)%7;d.setDate(d.getDate()-day);
 return d.getFullYear()+"-"+(d.getMonth()+1)+"-"+d.getDate();}
function renderLeague(){
 var wk=weekKey(),curXp=(window.state&&window.state.xp)||0;
 if(st.weekKey!==wk){st.weekKey=wk;st.weekStartXp=curXp;store(st);}
 var gained=Math.max(0,curXp-(st.weekStartXp||0));
 var tiers=[[0,"شروع هفته"],[50,"برنزی"],[120,"نقره‌ای"],[250,"طلایی"],[450,"الماسی"]];
 var tier=tiers[0],next=null;
 tiers.forEach(function(t){if(gained>=t[0])tier=t;});
 for(var i=0;i<tiers.length;i++){if(gained<tiers[i][0]){next=tiers[i];break;}}
 var pct=next?Math.min(100,Math.round(gained/next[0]*100)):100;
 body.innerHTML=homeBtn()+"<h3>لیگ هفتگی من</h3>"+
 "<p>XP این هفته‌ات: <b>"+fa(gained)+"</b> · سطح فعلی: <b>"+esc(tier[1])+"</b>"+
 (next?" · تا سطح «"+esc(next[1])+"» "+fa(next[0]-gained)+" XP مانده.":" · به بالاترین سطح هفته رسیدی!")+"</p>"+
 "<div style='height:14px;border-radius:99px;background:var(--line);overflow:hidden;margin:12px 0'>"+
 "<div style='height:100%;width:"+pct+"%;background:var(--amber)'></div></div>"+
 tiers.map(function(t){return "<div class='phrase-card' style='padding:10px;margin:6px 0'>"+(gained>=t[0]?"✅":"⬜")+" <b>"+esc(t[1])+"</b> — از "+fa(t[0])+" XP هفتگی</div>";}).join("")+
 "<p class='mini'>صادقانه: لیگ آنلاین با رقیب واقعی نیازمند حساب کاربری و سرور است که هنوز در اپ ساخته نشده؛ برای همین اینجا رقیب ساختگی نمی‌بینی و فقط پیشرفت واقعی خودت سنجیده می‌شود. رقابت با دوستت را با «دوئل با کد» انجام بده.</p>"+
 "<div class='row'><button class='btn btn-amber' id='leagueDuel'>دوئل دوستانه با کد</button></div>";
 bindHome();
 document.getElementById("leagueDuel").onclick=renderDuel;
 window.scrollTo({top:0,behavior:"instant"});
}
function duelQuiz(code){
 var qs=seededPick(BANK,10,"duel-"+code.toUpperCase());
 runQuiz(qs,"دوئل با کد "+code.toUpperCase(),{again:renderDuel,
  onDone:function(score){
   return "<p>نتیجه‌ات را برای حریفت بفرست: <b>کد "+esc(code.toUpperCase())+" — امتیاز "+fa(score)+" از ۱۰</b></p>"+
   "<p class='mini'>حریفت با همین کد دقیقاً همان ده سؤال را می‌گیرد؛ امتیاز بالاتر برنده است.</p>";}});
}
function renderDuel(){
 body.innerHTML=homeBtn()+"<h3>دوئل دوستانه با کد</h3>"+
 "<p>یک کد بساز و برای دوستت بفرست؛ هر دو دقیقاً همان ده سؤال را جواب می‌دهید و امتیازتان را مقایسه می‌کنید. بدون حساب کاربری و بدون سرور.</p>"+
 "<div class='phrase-card' style='padding:16px;margin:10px 0'><b>دوئل تازه</b>"+
 "<div class='row' style='margin-top:10px'><button class='btn btn-amber' id='duelNew'>ساخت کد و شروع</button></div>"+
 "<p class='mini' id='duelCode'></p></div>"+
 "<div class='phrase-card' style='padding:16px;margin:10px 0'><b>کد دوستت را داری؟</b>"+
 "<div class='row' style='margin-top:10px'><input id='duelInput' dir='ltr' placeholder='ABC123' maxlength='8' style='flex:1;min-width:140px;padding:12px;border-radius:12px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink);text-transform:uppercase'>"+
 "<button class='btn btn-amber' id='duelJoin'>شروع با این کد</button></div></div>";
 bindHome();
 document.getElementById("duelNew").onclick=function(){
  var chars="ABCDEFGHJKMNPQRSTUVWXYZ23456789",code="";
  for(var i=0;i<6;i++)code+=chars[Math.floor(Math.random()*chars.length)];
  document.getElementById("duelCode").innerHTML="کد تو: <b dir='ltr'>"+code+"</b> — اول برای دوستت بفرست، بعد شروع کن. "+
  "<button class='chip' id='duelCopy'>کپی متن دعوت</button> <button class='chip' id='duelStart'>شروع دوئل</button>";
  document.getElementById("duelCopy").onclick=function(){
   var txt="دوئل آلمانی با من؟ در اپ «آلمانی برای کار» بخش مسیر هوشمند، دوئل با کد "+code+" را بزن؛ همان ده سؤال من را می‌گیری. امتیازت را برایم بفرست!";
   if(navigator.clipboard)navigator.clipboard.writeText(txt);
   this.textContent="✓ کپی شد";};
  document.getElementById("duelStart").onclick=function(){duelQuiz(code);};};
 document.getElementById("duelJoin").onclick=function(){
  var code=document.getElementById("duelInput").value.trim().toUpperCase();
  if(code.length<4){alert("کد را کامل وارد کن.");return;}
  duelQuiz(code);};
 window.scrollTo({top:0,behavior:"instant"});
}

/* ---------- خانه بخش ---------- */
function renderHome(){
 stopTimer();
 var level=st.level;
 body.innerHTML=
 (level?"<div class='phrase-card' style='padding:14px;margin:0 0 12px'><b>سطح برآوردی تو: "+esc(level)+"</b>"+
  (st.levelDate?" <span class='mini'>(تعیین سطح: <span dir='ltr'>"+esc(st.levelDate)+"</span>)</span>":"")+"</div>"+planHtml(level)
  :"<div class='phrase-card' style='padding:14px;margin:0 0 12px'><b>اول سطحت را مشخص کن</b><p class='mini'>بیست سؤال کوتاه از A1 تا B2؛ بعد برنامه روزانه‌ات بر اساس نتیجه چیده می‌شود.</p></div>")+
 "<div class='hub-list' style='margin-top:12px'>"+
 "<button class='hub-item' id='smPlace'><b>تعیین سطح کوتاه</b><span>۲۰ سؤال از A1 تا B2 با تفکیک مهارت و برنامه روزانه</span></button>"+
 "<button class='hub-item' id='smChallenge'><b>چالش پنج‌دقیقه‌ای امروز</b><span>ده سؤال مخلوط با زمان‌سنج و XP روزانه</span></button>"+
 "<button class='hub-item' id='smShadow'><b>سایه‌خوانی جمله‌به‌جمله</b><span>گوش کن، هم‌زمان تکرار کن، متن را پنهان کن</span></button>"+
 "<button class='hub-item' id='smPod'><b>پادکست کوتاه هم‌سطح</b><span>سه قسمت A2 تا B2 با متن، ترجمه و درک مطلب</span></button>"+
 "<button class='hub-item' id='smLeague'><b>لیگ هفتگی من</b><span>XP واقعی هفته‌ات و سطح‌های برنزی تا الماسی</span></button>"+
 "<button class='hub-item' id='smDuel'><b>دوئل دوستانه با کد</b><span>همان ده سؤال برای تو و دوستت، بدون حساب کاربری</span></button>"+
 "</div>";
 bindPlan();
 document.getElementById("smPlace").onclick=renderPlacement;
 document.getElementById("smChallenge").onclick=renderChallenge;
 document.getElementById("smShadow").onclick=function(){renderShadow(0);};
 document.getElementById("smPod").onclick=renderPodcast;
 document.getElementById("smLeague").onclick=renderLeague;
 document.getElementById("smDuel").onclick=renderDuel;
}
function openSmart(){if(typeof showOnly==="function")showOnly("smartView");renderHome();window.scrollTo({top:0,behavior:"instant"});}
window.openSmart=openSmart;
var back=document.getElementById("smartBack");
if(back)back.onclick=function(){stopTimer();showOnly("practiceView");};
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!document.getElementById("smartHub")){
 var b=document.createElement("button");b.className="hub-item";b.id="smartHub";b.type="button";
 b.innerHTML="<b>مسیر هوشمند من</b><span>تعیین سطح و برنامه روزانه، چالش پنج‌دقیقه‌ای، سایه‌خوانی، پادکست هم‌سطح و دوئل با کد</span>";
 b.onclick=openSmart;hub.insertBefore(b,hub.firstChild);
}
})();
</script>
'''
s = s.replace("</body>", js + "\n</body>", 1)
p.write_text(s)
print("ok", len(s))
