#!/usr/bin/env python3
"""P0 competitive gaps: skill dashboard, speaking loop, criteria writing
feedback, landing/subscription transparency, and a second weekly news pack.
Local-only: no account backend, no payment, no invented price. Idempotent."""
import pathlib, re
root = pathlib.Path(__file__).parent
p = root / "index.html"
s = p.read_text(encoding="utf-8")

CSS = r'''
/* p0-gaps-v1-css */
.p0-card{background:var(--surface);border:1px solid var(--line);border-radius:24px;padding:18px;margin:14px 0;box-shadow:0 10px 28px rgba(13,33,56,.07)}
.p0-card h2{margin:0 0 6px}.p0-sub{color:var(--muted);line-height:1.9;margin:0 0 12px}
.skill-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.skill-box{border:1px solid var(--line);border-radius:16px;padding:12px;background:var(--surface2);min-width:0}
.skill-box b{display:block;margin-bottom:4px}.skill-box .mini{line-height:1.8}
.skill-bar{height:8px;border-radius:99px;background:color-mix(in srgb,var(--line) 70%,transparent);overflow:hidden;margin:8px 0}
.skill-bar i{display:block;height:100%;background:linear-gradient(90deg,#e8a317,#15917b);border-radius:99px}
.p0-weak{margin-top:12px;border:1px dashed #e8a317;border-radius:16px;padding:12px;line-height:1.9}
.p0-today-weak{margin-top:10px;background:rgba(232,163,23,.14);border-radius:14px;padding:10px 12px;line-height:1.9}
.p0-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.p0-actions .btn,.p0-actions .ctl{min-height:44px}
.speak-prompt{font-size:1.35rem;line-height:1.7;direction:ltr;text-align:left;background:var(--surface2);border-radius:16px;padding:14px}
.speak-fa{line-height:1.9;color:var(--muted);margin:8px 0}
.p0-table{width:100%;border-collapse:collapse;line-height:1.8}.p0-table th,.p0-table td{border-bottom:1px solid var(--line);padding:9px 6px;text-align:right;vertical-align:top}
.p0-steps{display:grid;gap:10px}.p0-step{border:1px solid var(--line);border-radius:16px;padding:12px;background:var(--surface2);line-height:1.9}
.p0-sample{direction:ltr;text-align:left;background:var(--surface2);border-radius:14px;padding:12px;line-height:1.8}
.feedback{white-space:pre-line}
@media(max-width:520px){.skill-grid{grid-template-columns:1fr 1fr}.p0-card{padding:15px}}
/* /p0-gaps-v1-css */
'''

HTML = r'''
<!-- p0-gaps-v1-html -->
<div id="p0SpeakingView" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="p0SpeakBack" type="button">→ برگشت به تمرین‌ها</button>
<div class="lesson-head"><h2>حلقه گفتاری شغلی</h2><div class="de">Sprechen: aufnehmen, prüfen, noch einmal</div>
<p>جمله شغلی را بشنو، صدایت را ضبط کن، متن شنیده‌شده را ببین، فقط یک ضعف را اصلاح کن و دوباره بگو. ضبط روی همین دستگاه می‌ماند و جایی فرستاده نمی‌شود.</p></div>
<section class="p0-card" aria-label="تمرین گفتاری">
<div class="mini" id="p0SpeakMeta"></div>
<div class="speak-prompt" id="p0SpeakPrompt" dir="ltr"></div>
<div class="speak-fa" id="p0SpeakFa"></div>
<div class="p0-actions">
<button class="ctl" id="p0SpeakListen" type="button">شنیدن جمله</button>
<button class="btn btn-amber" id="p0SpeakRecord" type="button">ضبط صدای من</button>
<button class="ctl" id="p0SpeakStop" type="button" disabled>پایان ضبط</button>
<button class="ctl" id="p0SpeakNext" type="button">جمله بعدی</button>
</div>
<div id="p0SpeakAudio" style="margin-top:10px"></div>
<label for="p0SpeakTranscript" style="display:block;margin-top:14px;font-weight:800">متن شنیده‌شده یا نوشته تو</label>
<textarea class="write-area" id="p0SpeakTranscript" dir="ltr" placeholder="Was hast du gesagt?"></textarea>
<div class="p0-actions">
<button class="btn btn-amber" id="p0SpeakCheck" type="button">بررسی و پیدا کردن یک ضعف</button>
<button class="ctl" id="p0SpeakRetry" type="button">تلاش دوباره</button>
</div>
<div class="feedback" id="p0SpeakFeedback" role="status"></div>
<p class="mini">اگر مرورگر تشخیص گفتار آلمانی نداشته باشد، ضبط و بازپخش کار می‌کند و می‌توانی متن گفته‌ات را خودت بنویسی. این نمره رسمی آزمون نیست؛ فقط پوشش واژه‌های جمله هدف را می‌سنجد.</p>
</section></div></div>
<!-- /p0-gaps-v1-html -->
'''

JS = r'''
<script>
/* p0-gaps-v1-js — local P0 features; progress keys untouched. */
(function(){
"use strict";
function $(id){return document.getElementById(id);}
function read(k,d){try{var v=JSON.parse(localStorage.getItem(k)||"null");return v==null?d:v;}catch(e){return d;}}
function write(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function fa(n){return (typeof faNum==="function")?faNum(n):String(n);}
function countPrefix(obj,prefix){return Object.keys(obj||{}).filter(function(k){return k.indexOf(prefix)===0;}).length;}
function profile(){var p=read("almani-today-profile-v1",null);return p&&p.jobId?p:null;}
function jobTrack(){var p=profile(),i=0;if(p&&window.CAREER_TRACKS){for(var j=0;j<CAREER_TRACKS.length;j++)if(CAREER_TRACKS[j][0]===p.jobId)i=j;}return window.CAREER_TRACKS?CAREER_TRACKS[i]:null;}

/* ---- second weekly pack: six more original practice-news items ---- */
if(window.NEWS&&NEWS.length<12){
NEWS.push(
{id:"nachtschicht",cat:"کار و سلامت",fa:"خواب بهتر بعد از شیفت شب",de:"Besser schlafen nach der Nachtschicht",
a1:"Viele Menschen arbeiten nachts. Am Tag schlafen sie. Das Zimmer muss dunkel und ruhig sein. Sie trinken keinen Kaffee am Morgen. So bleiben sie gesund.",
a2:"Wer nachts arbeitet, muss am Tag gut schlafen. Ein dunkles, ruhiges Zimmer hilft. Kaffee am Morgen macht das Schlafen schwer. Auch ein fester Plan für Essen und Bewegung ist wichtig. So bleibt man gesund und fit für die Arbeit.",
b1:"Nachtschichten bringen den Rhythmus des Körpers durcheinander. Deshalb brauchen Beschäftigte am Tag einen dunklen, ruhigen Raum und feste Zeiten für Schlaf, Essen und Bewegung. Kaffee kurz vor dem Schlafen ist keine gute Idee. Wer seinen Plan ernst nimmt, ist in der nächsten Schicht konzentrierter und macht weniger Fehler.",
vocab:[["die Nachtschicht","شیفت شب"],["dunkel","تاریک"],["ruhig","آرام"],["der Rhythmus","ریتم"],["konzentriert","متمرکز"],["der Fehler","خطا"]],
q:[["Was hilft beim Schlafen am Tag?",["Ein dunkles, ruhiges Zimmer","Viel Kaffee","Laute Musik"],0,"اتاق تاریک و آرام کمک می‌کند."],["Was ist vor dem Schlafen keine gute Idee?",["Wasser trinken","Kaffee trinken","Das Zimmer lüften"],1,"قهوه خواب را سخت می‌کند."],["Warum ist ein fester Plan wichtig?",["Man bleibt gesund und konzentriert.","Man arbeitet länger.","Man braucht keinen Schlaf."],0,"برنامه ثابت سلامت و تمرکز را بهتر می‌کند."]]},
{id:"bibliothek",cat:"شهر و زندگی",fa:"کتابخانه تا دیر وقت باز است",de:"Die Bibliothek bleibt länger offen",
a1:"Die Bibliothek ist jetzt bis acht Uhr offen. Viele Schüler lernen dort. Es gibt ruhige Plätze und Computer. Bücher kann man kostenlos lesen.",
a2:"Die Stadtbibliothek bleibt jetzt bis zwanzig Uhr geöffnet. Viele Schüler und Studenten lernen dort, weil es ruhig ist. Es gibt Computer, Internet und Hilfe bei Fragen. Bücher und Filme kann man mit einer Karte ausleihen.",
b1:"Die Stadtbibliothek hat ihre Öffnungszeiten verlängert und bleibt nun bis zwanzig Uhr geöffnet. Besonders Schüler, Studenten und Menschen im Homeoffice nutzen die ruhigen Arbeitsplätze. Neben Büchern gibt es Computer, Internet und Beratung. Die Stadt hofft, dass dadurch mehr Menschen lernen und sich weiterbilden können.",
vocab:[["die Bibliothek","کتابخانه"],["geöffnet","باز"],["ruhig","آرام"],["ausleihen","امانت گرفتن"],["die Beratung","مشاوره"],["sich weiterbilden","خود را ارتقا دادن"]],
q:[["Bis wann ist die Bibliothek offen?",["Bis achtzehn Uhr","Bis zwanzig Uhr","Die ganze Nacht"],1,"تا ساعت بیست باز است."],["Warum lernen viele dort?",["Es ist ruhig.","Es ist laut.","Es gibt Essen."],0,"چون آرام است."],["Was kann man ausleihen?",["Autos","Bücher und Filme","Wohnungen"],1,"کتاب و فیلم امانت داده می‌شود."]]},
{id:"wohnung",cat:"خانه و شهر",fa:"خانه کوچک، اجاره بالا",de:"Kleine Wohnung, hohe Miete",
a1:"In der Stadt sind Wohnungen teuer. Viele Leute suchen lange. Eine kleine Wohnung kostet viel Geld. Sie fragen Freunde und sehen im Internet nach.",
a2:"In vielen Städten ist die Miete hoch. Wer eine Wohnung sucht, braucht Zeit und alle Papiere. Kleine Wohnungen sind schnell weg. Manche Menschen wohnen zusammen, damit es günstiger wird. Wichtig ist ein klarer Vertrag.",
b1:"Die Suche nach einer bezahlbaren Wohnung dauert in vielen Städten lange. Kleine Wohnungen sind besonders gefragt und schnell vergeben. Bewerber sollten ihre Unterlagen vollständig haben und den Vertrag genau lesen. Wohngemeinschaften können die Kosten senken, brauchen aber klare Regeln für Küche, Bad und Ruhezeiten.",
vocab:[["die Miete","اجاره"],["die Wohnung","خانه/آپارتمان"],["der Vertrag","قرارداد"],["die Unterlagen","مدارک"],["günstig","ارزان‌تر"],["die Wohngemeinschaft","خانه مشترک"]],
q:[["Warum suchen viele lange?",["Wohnungen sind teuer und gefragt.","Es gibt zu viele Häuser.","Niemand will wohnen."],0,"خانه گران و پرتقاضاست."],["Was sollte man genau lesen?",["Den Vertrag","Die Werbung","Das Kochbuch"],0,"قرارداد را باید دقیق خواند."],["Was kann Kosten senken?",["Eine Wohngemeinschaft","Ein größeres Auto","Mehr Kaffee"],0,"خانه مشترک هزینه را کم می‌کند."]]},
{id:"arzttermin",cat:"سلامت",fa:"قرار پزشک بدون انتظار طولانی",de:"Arzttermin ohne langes Warten",
a1:"Ich habe einen Termin beim Arzt. Ich komme pünktlich. Ich bringe meine Karte mit. Der Arzt fragt: Wo tut es weh?",
a2:"Beim Arzt ist ein Termin wichtig. Man sollte pünktlich kommen und die Versichertenkarte mitbringen. Vorher schreibt man die Beschwerden kurz auf. So vergisst man nichts und der Arzt kann besser helfen.",
b1:"Ein gut vorbereiteter Arzttermin spart Zeit für beide Seiten. Patienten sollten pünktlich erscheinen, ihre Versichertenkarte mitbringen und Beschwerden sowie Medikamente notieren. Wer etwas nicht versteht, sollte nachfragen. Am Ende ist es sinnvoll, die nächsten Schritte kurz zu wiederholen.",
vocab:[["der Termin","قرار"],["die Versichertenkarte","کارت بیمه"],["die Beschwerden","ناراحتی‌ها/علائم"],["das Medikament","دارو"],["nachfragen","دوباره پرسیدن"],["pünktlich","سر وقت"]],
q:[["Was bringt man zum Arzt mit?",["Die Versichertenkarte","Ein Fahrrad","Den Pass des Nachbarn"],0,"کارت بیمه لازم است."],["Warum schreibt man Beschwerden auf?",["Damit man nichts vergisst.","Damit es länger dauert.","Damit der Arzt rät."],0,"تا چیزی فراموش نشود."],["Was tut man, wenn man etwas nicht versteht?",["Man schweigt.","Man fragt nach.","Man geht sofort."],1,"باید دوباره پرسید."]]},
{id:"hitze",cat:"هوا و سلامت",fa:"روزهای گرم و آب کافی",de:"Heiße Tage und genug Wasser",
a1:"Heute ist es sehr heiß. Ich trinke viel Wasser. Ich bleibe im Schatten. Kinder und alte Menschen brauchen Pausen.",
a2:"An heißen Tagen muss man genug Wasser trinken. Man sollte im Schatten bleiben und schwere Arbeit am Mittag vermeiden. Kinder und ältere Menschen brauchen besondere Pausen. Ein Hut und leichte Kleidung helfen auch.",
b1:"Hitze kann für Kinder, ältere Menschen und Beschäftigte im Freien gefährlich werden. Deshalb sind Wasser, Schatten und regelmäßige Pausen wichtig. Schwere Arbeit sollte man in die kühleren Morgenstunden legen. Wer Schwindel oder starke Kopfschmerzen hat, braucht schnell Hilfe.",
vocab:[["die Hitze","گرما"],["der Schatten","سایه"],["die Pause","استراحت"],["leicht","سبک"],["der Schwindel","سرگیجه"],["gefährlich","خطرناک"]],
q:[["Was muss man an heißen Tagen tun?",["Genug Wasser trinken","Wenig trinken","In der Sonne arbeiten"],0,"آب کافی لازم است."],["Wer braucht besondere Pausen?",["Kinder und ältere Menschen","Nur Sportler","Niemand"],0,"کودکان و سالمندان."],["Wann ist schwere Arbeit besser?",["Am Mittag","In kühleren Morgenstunden","In der Nacht ohne Licht"],1,"صبح خنک‌تر بهتر است."]]},
{id:"reparatur",cat:"کار و زندگی",fa:"تعمیر به‌جای خرید تازه",de:"Reparieren statt neu kaufen",
a1:"Mein Fahrrad ist kaputt. Ich repariere es mit Hilfe. Das ist billig und gut. Ich brauche kein neues Fahrrad.",
a2:"Viele Dinge kann man reparieren: Fahrräder, Kleidung und kleine Geräte. In einem Reparaturcafé helfen erfahrene Leute. Das spart Geld und Müll. Man lernt auch, wie die Dinge funktionieren.",
b1:"Reparieren spart Geld, Rohstoffe und Müll. In Reparaturcafés zeigen erfahrene Helfer, wie man Fahrräder, Kleidung oder kleine Geräte wieder fit macht. Nicht alles lässt sich retten, besonders bei elektrischen Geräten ist Vorsicht nötig. Trotzdem lohnt sich der Versuch oft mehr als ein schneller Neukauf.",
vocab:[["kaputt","خراب"],["reparieren","تعمیر کردن"],["der Müll","زباله"],["erfahren","باتجربه"],["die Vorsicht","احتیاط"],["sich lohnen","ارزش داشتن"]],
q:[["Was spart Reparieren?",["Geld und Müll","Zeit immer","Wasser"],0,"پول و زباله را کم می‌کند."],["Wo helfen erfahrene Leute?",["Im Reparaturcafé","Im Kino","Am Flughafen"],0,"در کافه تعمیر."],["Wobei ist Vorsicht nötig?",["Bei elektrischen Geräten","Bei Kleidung","Bei Büchern"],0,"در وسایل برقی احتیاط لازم است."]]}
);
var sub=$("newsHomeSub");
if(sub&&typeof newsTodayIdx==="function"){var t=NEWS[newsTodayIdx()];sub.textContent="خبر امروز: «"+t.fa+"» — در سه سطح A1، A2 و B1، با صدا، واژه و سؤال. بسته تازه هفتگی فعال است.";}
}

/* ---- four-skill dashboard from real local activity ---- */
function skillData(){
 var st=window.state||{},play=st.playDone||{};
 var news=read("news-done-v1",{}),speakLog=read("p0-speaking-v1",{}),writeLog=read("p0-writing-v1",{});
 var reading=Object.keys(news).length, listening=countPrefix(play,"listen|");
 var speaking=countPrefix(play,"rp|")+Object.keys(speakLog.best||{}).length;
 var writing=Object.keys(st.writingCorrect||{}).length+(writeLog.count||0);
 var rows=[
  {id:"listening",fa:"شنیداری",de:"Hören",n:listening,target:20,act:"news",cta:"تمرین شنیداری با خبر"},
  {id:"speaking",fa:"گفتاری",de:"Sprechen",n:speaking,target:20,act:"speaking",cta:"شروع حلقه گفتاری"},
  {id:"reading",fa:"خواندن",de:"Lesen",n:reading,target:(window.NEWS?NEWS.length:12),act:"news",cta:"خواندن خبر امروز"},
  {id:"writing",fa:"نوشتاری",de:"Schreiben",n:writing,target:20,act:"writing",cta:"تمرین نوشتاری"}
 ];
 rows.forEach(function(r){r.pct=Math.min(100,Math.round(r.n*100/Math.max(1,r.target)));});
 var priority={speaking:0,writing:1,listening:2,reading:3};
 var weak=rows.slice().sort(function(a,b){return a.pct-b.pct||priority[a.id]-priority[b.id];})[0];
 return {rows:rows,weak:weak};
}
function goSkill(act){
 if(act==="speaking")openSpeaking();
 else if(act==="writing"&&typeof openWritingView==="function")openWritingView();
 else if(typeof openNews==="function")openNews();
}
function renderDashboard(){
 var card=$("p0Dashboard");if(!card)return;
 var d=skillData(),st=window.state||{};
 var known=Object.keys(st.known||{}).length,totalW=window.TOTAL_WORDS||250;
 var gram=Object.keys(st.grammarCorrect||{}).length;
 card.innerHTML="<h2>داشبورد چهار مهارت</h2><p class='p0-sub'>بر اساس فعالیت ثبت‌شده روی همین دستگاه؛ نمره رسمی آزمون نیست. ضعیف‌ترین مهارت، کار بعدی پیشنهادی را می‌سازد.</p>"+
 "<div class='skill-grid'>"+d.rows.map(function(r){
   return "<div class='skill-box'><b>"+r.fa+" · <span dir='ltr'>"+r.de+"</span></b><div class='skill-bar'><i style='width:"+r.pct+"%'></i></div><div class='mini'>فعالیت ثبت‌شده: "+fa(r.n)+"</div><div class='mini'>پیشرفت هدف: "+fa(r.pct)+" درصد</div></div>";
 }).join("")+"</div>"+
 "<p class='mini' style='margin-top:10px'>واژه بلدم: "+fa(known)+" از "+fa(totalW)+"</p><p class='mini'>تمرین گرامر درست: "+fa(gram)+" از "+fa(78)+"</p>"+
 "<div class='p0-weak'><b>کار بعدی بر اساس ضعف تو: "+d.weak.fa+"</b><br>این پیشنهاد به برنامه امروز وصل است؛ اول همین را انجام بده، بعد سراغ بخش‌های دیگر برو."+
 "<div class='p0-actions'><button class='btn btn-amber' id='p0WeakGo' type='button'>"+d.weak.cta+"</button><button class='ctl' id='p0SpeakGo' type='button'>حلقه گفتاری شغلی</button></div></div>";
 $("p0WeakGo").onclick=function(){goSkill(d.weak.act);};
 $("p0SpeakGo").onclick=openSpeaking;
 var today=$("todayPlanBody");
 if(today&&today.querySelector(".today-tasks")&&!today.querySelector(".p0-today-weak")){
   var note=document.createElement("div");note.className="p0-today-weak";
   note.innerHTML="<b>تمرکز مهارتی امروز: "+d.weak.fa+"</b> — از داشبورد چهار مهارت آمده است.";
   today.appendChild(note);
 }
}
function ensureDashboard(){
 if(!$("p0Dashboard")){
  var progress=document.querySelector(".progress-card");
  if(progress){var sec=document.createElement("section");sec.id="p0Dashboard";sec.className="p0-card";sec.setAttribute("aria-label","داشبورد چهار مهارت");progress.insertAdjacentElement("afterend",sec);}
 }
 renderDashboard();
}
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!$("p0HubSpeak")){
 var b=document.createElement("button");b.className="hub-item";b.id="p0HubSpeak";b.type="button";
 b.innerHTML="<b>حلقه گفتاری شغلی</b><span>ضبط، متن، یک ضعف و تلاش دوباره</span>";
 b.onclick=openSpeaking;hub.insertBefore(b,hub.firstChild);
}

/* ---- speaking loop ---- */
var speakOffset=read("p0-speaking-offset-v1",0),recorder=null,chunks=[],stream=null,attempt=1;
function prompts(){var t=jobTrack();var arr=(t&&Array.isArray(t[5]))?t[5]:[];return arr.length?arr:[["Guten Tag! Wie kann ich Ihnen helfen?","روز بخیر! چطور می‌توانم کمکتان کنم؟"]];}
function promptItem(){var arr=prompts();var day=Math.floor(Date.now()/864e5);return arr[Math.abs(day+speakOffset)%arr.length];}
function renderPrompt(){
 var item=promptItem(),t=jobTrack();
 $("p0SpeakMeta").textContent="مسیر شغلی: "+(t?t[1]:"عمومی")+" · تلاش "+fa(attempt);
 $("p0SpeakPrompt").textContent=item[0];$("p0SpeakFa").textContent=item[1];
 $("p0SpeakTranscript").value="";$("p0SpeakFeedback").className="feedback";$("p0SpeakFeedback").textContent="";
 $("p0SpeakAudio").innerHTML="";
}
function openSpeaking(){if(typeof showOnly==="function")showOnly("p0SpeakingView");attempt=1;renderPrompt();window.scrollTo({top:0,behavior:"smooth"});}
window.openP0Speaking=openSpeaking;
if($("p0SpeakBack"))$("p0SpeakBack").onclick=function(){showOnly("practiceView");};
if($("p0SpeakListen"))$("p0SpeakListen").onclick=function(){if(typeof speak==="function")speak(promptItem()[0]);};
if($("p0SpeakNext"))$("p0SpeakNext").onclick=function(){speakOffset++;write("p0-speaking-offset-v1",speakOffset);attempt=1;renderPrompt();};
if($("p0SpeakRetry"))$("p0SpeakRetry").onclick=function(){attempt++;renderPrompt();$("p0SpeakTranscript").focus();};
function setTranscript(t){$("p0SpeakTranscript").value=t;checkSpeaking();}
function startRecognition(){
 var SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR)return false;
 try{var rec=new SR();rec.lang="de-DE";rec.interimResults=false;
 rec.onresult=function(e){setTranscript(e.results[0][0].transcript);};
 rec.onerror=function(){$("p0SpeakFeedback").className="feedback show bad";$("p0SpeakFeedback").textContent="تشخیص گفتار جواب نداد؛ صدایت را گوش کن و متن گفته‌ات را دستی بنویس.";};
 rec.start();return true;}catch(e){return false;}
}
if($("p0SpeakRecord"))$("p0SpeakRecord").onclick=function(){
 var fb=$("p0SpeakFeedback");
 if(!navigator.mediaDevices||!window.MediaRecorder){fb.className="feedback show bad";fb.textContent="این مرورگر ضبط صدا ندارد؛ بلند بگو و متن گفته‌ات را در کادر بنویس.";startRecognition();return;}
 navigator.mediaDevices.getUserMedia({audio:true}).then(function(st){
  stream=st;chunks=[];recorder=new MediaRecorder(st);
  recorder.ondataavailable=function(e){if(e.data.size)chunks.push(e.data);};
  recorder.onstop=function(){
   var blob=new Blob(chunks,{type:recorder.mimeType||"audio/webm"}),url=URL.createObjectURL(blob);
   $("p0SpeakAudio").innerHTML="<audio controls src='"+url+"' style='width:100%'></audio><p class='mini'>صدای خودت را گوش کن؛ این فایل فقط در حافظه همین صفحه است.</p>";
   if(stream)stream.getTracks().forEach(function(x){x.stop();});
   $("p0SpeakRecord").disabled=false;$("p0SpeakStop").disabled=true;
  };
  recorder.start();$("p0SpeakRecord").disabled=true;$("p0SpeakStop").disabled=false;
  fb.className="feedback show ok";fb.textContent="در حال ضبط… جمله را بلند و آرام بگو.";
  startRecognition();
 }).catch(function(){fb.className="feedback show bad";fb.textContent="اجازه میکروفن داده نشد؛ بلند بگو و متن گفته‌ات را دستی بنویس.";startRecognition();});
};
if($("p0SpeakStop"))$("p0SpeakStop").onclick=function(){if(recorder&&recorder.state!=="inactive")recorder.stop();};
function norm(t){return (typeof normalizeDe==="function")?normalizeDe(t):String(t||"").toLowerCase().replace(/[^a-z0-9 ]/g," ").split(/\s+/).filter(Boolean);}
function checkSpeaking(){
 var item=promptItem(),want=norm(item[0]),got=norm($("p0SpeakTranscript").value);
 var fb=$("p0SpeakFeedback");
 if(!got.length){fb.className="feedback show bad";fb.textContent="اول ضبط کن یا متن گفته‌ات را بنویس؛ بعد بررسی می‌کنم.";return;}
 var hit=want.filter(function(w){return got.indexOf(w)>=0;});
 var missing=want.filter(function(w){return got.indexOf(w)<0;});
 var score=Math.round(hit.length*100/Math.max(1,want.length));
 var weakness=missing.length?("فقط این ضعف را اصلاح کن: واژه «"+missing[0]+"» جا افتاده یا واضح شنیده نشده. همان بخش را آرام تکرار کن، بعد کل جمله را دوباره بگو.")
  :(score>=90?"واژه‌ها کامل‌اند؛ ضعف بعدی ریتم است: جمله را در دو تکه طبیعی بگو و پایانش را واضح تمام کن.":"ترتیب و مکث‌ها را اصلاح کن؛ اول تکه اول، بعد تکه دوم.");
 fb.className="feedback show "+(score>=60?"ok":"bad");
 fb.textContent="پوشش واژه‌های جمله هدف: "+fa(score)+" درصد\nمتن تو:\n"+$("p0SpeakTranscript").value+"\n"+weakness+"\nحالا «تلاش دوباره» را بزن.";
 var log=read("p0-speaking-v1",{best:{}});log.best=log.best||{};
 var key=item[0];if(!log.best[key]||score>log.best[key])log.best[key]=score;
 log.last={prompt:key,score:score,attempt:attempt,date:new Date().toISOString()};write("p0-speaking-v1",log);
 if(score>=60&&typeof awardXp==="function")awardXp("p0-speaking|"+todayKey()+"|"+key,10);
 renderDashboard();
}
if($("p0SpeakCheck"))$("p0SpeakCheck").onclick=checkSpeaking;

/* ---- criteria-based writing feedback (transparent local heuristics) ---- */
window.analyzeWriting=function(text){
 var t=(text||"").trim(),words=t?t.split(/\s+/).filter(Boolean):[],wc=words.length;
 var paras=t?t.split(/\n\s*\n/).filter(Boolean).length:0;
 var connectors=(t.match(/\b(weil|deshalb|aber|und|dann|zuerst|außerdem|trotzdem|damit|wenn)\b/gi)||[]).length;
 var unique={};words.forEach(function(w){unique[w.toLowerCase().replace(/[^a-zäöüß]/gi,"")]=1;});
 var uniq=Object.keys(unique).filter(Boolean).length;
 var sentences=t.split(/[.!?]+/).filter(function(x){return x.trim();});
 var capBad=sentences.filter(function(x){return /^[a-zäöü]/.test(x.trim());}).length;
 var placeholders=(t.match(/\[[^\]]+\]/g)||[]).length;
 function clamp(n){return Math.max(1,Math.min(5,Math.round(n)));}
 var task=clamp((wc>=80?2:wc>=40?1.4:.7)+(/Sehr geehrte/.test(t)?1:0)+(/Mit freundlichen Grüßen/.test(t)?1:0)+(placeholders?-.7:.5)+(/!/.test(t)?-.3:.3));
 var coherence=clamp(1+(paras>=3?1.6:paras===2?1:.3)+Math.min(1.6,connectors*.4)+(sentences.length>=5?.6:0));
 var vocab=clamp(1+Math.min(2,wc/60)+Math.min(1.4,(wc?uniq/wc:0)*1.6));
 var grammar=clamp(3.4-Math.min(1.5,capBad*.5)-(/  +/.test(t)?.3:0)-(/\b(ich bin der beste|perfekt|alles kann)\b/i.test(t)?.5:0)+(sentences.length>=4?.6:0));
 var rows=[["انجام تکلیف",task,"سلام رسمی، پایان رسمی، طول کافی و پرکردن همه جای خالی‌ها را کامل کن."],
 ["انسجام",coherence,"متن را سه پاراگراف کن و با weil، deshalb یا dann دلیل و نتیجه را وصل کن."],
 ["واژه",vocab,"برای هر ادعا یک مثال شغلی و واژه دقیق همان کار اضافه کن؛ تکرار را کم کن."],
 ["گرامر و نشانه‌گذاری",grammar,"شروع هر جمله را بزرگ کن، علامت تعجب رسمی را حذف کن و جمله‌های خیلی بلند را بشکن."]];
 var weak=rows.slice().sort(function(a,b){return a[1]-b[1];})[0];
 var log=read("p0-writing-v1",{count:0});log.count=(log.count||0)+1;
 log.last={scores:rows.map(function(r){return r[1];}),words:wc,date:new Date().toISOString()};write("p0-writing-v1",log);
 setTimeout(renderDashboard,0);
 return "بازخورد معیارمحور محلی — نمره رسمی آزمون نیست.\n"+
  rows.map(function(r){return r[0]+": "+fa(r[1])+" از "+fa(5);}).join("\n")+
  "\nتعداد کلمه: "+fa(wc)+"\nقدم بعدی فقط همین است: "+weak[2]+
  "\nبازنویسی کوتاه: همان متن را با همین یک اصلاح دوباره بنویس و دوباره بررسی کن.";
};

/* ---- landing / subscription transparency ---- */
window.openPremium=function(note){
 showOnly("premiumView");
 var active=(typeof isPremium==="function")&&isPremium();
 $("premiumDetail").innerHTML=
 "<section class='p0-card'>"+(note?"<p><b>"+esc(note)+"</b></p>":"")+
 "<h2>آلمانیِ شغلت، هر روز فقط سه کار روشن</h2>"+
 "<p class='p0-sub'>برای فارسی‌زبان‌هایی که می‌خواهند در آلمان با زبان همان شغلشان کار کنند؛ نه کتابخانه عظیم و نه وعده شغل یا نمره. سطح زبان و معادل‌سازی مدرک به شغل و ایالت بستگی دارد.</p>"+
 "<div class='p0-steps'>"+
 "<div class='p0-step'><b>قدم اول:</b> شغل، سطح و زمان روزانه‌ات را انتخاب کن.</div>"+
 "<div class='p0-step'><b>قدم دوم:</b> برنامه امروز سه کار مشخص می‌دهد؛ داشبورد چهار مهارت ضعیف‌ترین بخش را نشان می‌دهد.</div>"+
 "<div class='p0-step'><b>قدم سوم:</b> با حلقه گفتاری و بازخورد نوشتاری، فقط یک ضعف را اصلاح و دوباره تلاش کن.</div></div>"+
 "<h3>نمونه واقعی بازخورد</h3><div class='p0-sample'>Ich habe Erfahrung im Krankenhaus. Ich arbeite gern mit Menschen.</div>"+
 "<p class='mini'>بازخورد نمونه:<br>انجام تکلیف: ۳ از ۵<br>انسجام: ۲ از ۵<br>واژه: ۳ از ۵<br>گرامر: ۴ از ۵<br>قدم بعدی: دو جمله را با deshalb وصل کن و یک مثال واقعی از کارت اضافه کن.</p>"+
 "<h3>رایگان و اشتراک، شفاف</h3><table class='p0-table'><thead><tr><th>بخش</th><th>رایگان</th><th>اشتراک</th></tr></thead><tbody>"+
 "<tr><td>مسیر کامل A1 تا B2</td><td>برش کامل آغاز هر بخش</td><td>ادامه همه مسیرها</td></tr>"+
 "<tr><td>مسیرهای شغلی و خبر</td><td>شروع مسیرها و خبر امروز</td><td>آرشیو خبر و ابزار عمیق</td></tr>"+
 "<tr><td>پیشرفت، مرور و جعبه اشتباهات</td><td>همیشه رایگان</td><td>همیشه رایگان و بدون قفل</td></tr>"+
 "<tr><td>پرداخت و قیمت</td><td>۷ روز آزمایشی بدون کارت</td><td>پرداخت آنلاین و قیمت نهایی هنوز فعال نیست؛ عددی حدس زده نمی‌شود</td></tr>"+
 "</tbody></table>"+
 (active?"<p class='feedback show ok'>دسترسی کامل تو فعال است تا "+new Date(premiumUntil()).toLocaleDateString("fa-IR")+"</p>":
 "<div class='p0-actions'><button class='btn btn-amber' id='trialBtn' type='button'>فعال‌کردن ۷ روز آزمایشی رایگان</button><button class='ctl' id='p0FreeStart' type='button'>شروع رایگان همین حالا</button></div><p class='mini'>بدون اطلاعات کارت و بدون تمدید خودکار؛ بعد از ۷ روز پیشرفتت می‌ماند.</p>")+
 "<h3>حساب کاربری و همگام‌سازی</h3><p class='p0-sub'>فعلاً پیشرفت روی همین مرورگر ذخیره می‌شود و پشتیبان دانلود/بازیابی داری. همگام‌سازی واقعی میان گوشی و دستگاه دیگر، حساب امن و حق دسترسی اشتراک به بک‌اند، پایگاه داده و درگاه پرداخت نیاز دارد؛ تا آن‌ها ساخته نشوند، ورود جعلی یا همگام‌سازی ادعایی نمی‌گذاریم.</p>"+
 "<h3>پرسش‌های مهم</h3>"+
 "<details class='fold'><summary>اگر اشتراک تمام شود پیشرفت پاک می‌شود؟</summary><p class='mini'>نه. پیشرفت، مرور و جعبه اشتباهات قفل یا پاک نمی‌شود.</p></details>"+
 "<details class='fold'><summary>این اپ شغل یا نمره آزمون تضمین می‌کند؟</summary><p class='mini'>نه. ابزار تمرین شغلی است؛ نتیجه به تمرین، مدرک، معادل‌سازی و شرایط کارفرما بستگی دارد.</p></details>"+
 "<details class='fold'><summary>صدای ضبط‌شده کجا می‌رود؟</summary><p class='mini'>در حلقه گفتاری روی همین دستگاه می‌ماند و برای سرور ما فرستاده نمی‌شود. تشخیص گفتار مرورگر، اگر فعال باشد، تابع قوانین همان مرورگر است.</p></details>"+
 "</section>";
 var tb=$("trialBtn");if(tb)tb.onclick=function(){localStorage.setItem("premium-until",String(Date.now()+7*864e5));openPremium("هفته آزمایشی فعال شد؛ همه مسیرها باز است.");};
 var fs=$("p0FreeStart");if(fs)fs.onclick=function(){showOnly("homeView");if(typeof continueLearning==="function")continueLearning();};
};

ensureDashboard();
document.addEventListener("visibilitychange",function(){if(!document.hidden)renderDashboard();});
var homeBtn=$("navHome");if(homeBtn)homeBtn.addEventListener("click",function(){setTimeout(renderDashboard,0);});
})();
</script>
'''

def replace_block(text, start, end, block):
    pat = re.compile(re.escape(start) + r'.*?' + re.escape(end), re.S)
    if pat.search(text):
        return pat.sub(lambda _: block.strip(), text, count=1)
    return None

out = replace_block(s, '/* p0-gaps-v1-css */', '/* /p0-gaps-v1-css */', CSS)
s = out if out is not None else s.replace('</style>', CSS + '\n</style>', 1)
out = replace_block(s, '<!-- p0-gaps-v1-html -->', '<!-- /p0-gaps-v1-html -->', HTML)
s = out if out is not None else s.replace('<div id="practiceView"', HTML + '\n<div id="practiceView"', 1)
_pat = re.compile(r'<script>\n/\* p0-gaps-v1-js.*?</script>\s*</body>', re.S)
out = _pat.sub(lambda _: JS.strip() + '\n</body>', s, count=1) if _pat.search(s) else None
# The JS block itself ends with </script>; handle first install separately.
if out is None:
    s = s.replace('</body>', JS + '\n</body>', 1)
else:
    # replace_block consumed through </body>; JS already contains closing script.
    s = out
# showOnly must know the speaking view (both view lists + nav map).
s = s.replace('"premiumView","newsView"]', '"premiumView","newsView","p0SpeakingView"]')
s = s.replace('newsView:"navPractice"}', 'newsView:"navPractice",p0SpeakingView:"navPractice"}')
p.write_text(s, encoding='utf-8')

readme = root / 'README.md'
r = readme.read_text(encoding='utf-8')
note = """

## داشبورد مهارت، گفتار، نوشتار و اشتراک شفاف
داشبورد چهار مهارت از فعالیت محلی کاربر ضعیف‌ترین مهارت را به کار بعدی و برنامه امروز وصل می‌کند؛ نمره رسمی آزمون نیست. حلقه گفتاری شغلی ضبط و بازپخش روی همان دستگاه، متن تشخیص‌داده‌شده در صورت پشتیبانی مرورگر، مقایسه واژه‌های جمله هدف، فقط یک ضعف و تلاش دوباره دارد. بازخورد نوشتاری چهار معیار انجام تکلیف، انسجام، واژه و گرامر را جدا نشان می‌دهد و یک قدم بعدی و بازنویسی کوتاه می‌دهد. صفحه اشتراک نمونه بازخورد و جدول رایگان/پولی دارد؛ پرداخت و قیمت نهایی هنوز فعال نیست. خبر تمرینی اصل به ۱۲ آیتم رسید تا بسته هفتگی دوم هم پوشش داده شود. حساب کاربری و همگام‌سازی واقعی به بک‌اند، پایگاه داده و درگاه پرداخت نیاز دارد و فعلاً پیشرفت محلی با پشتیبان دانلود/بازیابی است.
"""
if 'داشبورد مهارت، گفتار، نوشتار و اشتراک شفاف' not in r:
    readme.write_text(r.rstrip() + note + '\n', encoding='utf-8')
print('p0 gaps applied', len(s))
