#!/usr/bin/env python3
"""داستان شغلی تعاملی (نمونه راه‌آهن): داستان شاخه‌ای اصل A2.
مکانیک کلی از داستان‌های سطح‌بندی‌شده الهام گرفته؛ هیچ متنی کپی نشده.
ذخیره جدا: story-v1 / story-review-v1. پیشرفت اصلی دست نمی‌خورد.
"""
from pathlib import Path
P = Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
if "story-v1" in s:
    print("already applied"); raise SystemExit

def rep(old, new, n=1):
    global s
    assert old in s, old[:90]
    s = s.replace(old, new, n)

CSS = """
/* story-v1-css */
.story-progress{display:flex;gap:6px;margin:14px 0}
.story-progress i{flex:1;height:8px;border-radius:99px;background:var(--line)}
.story-progress i.done{background:var(--teal)}
.story-progress i.now{background:var(--amber)}
.story-text{font-size:calc(1.12rem * var(--lesson-fs));line-height:2;text-align:left}
.story-fa{font-size:calc(1rem * var(--lesson-fs));line-height:1.9;color:var(--muted);border-top:1px dashed var(--line);margin-top:12px;padding-top:10px}
.story-word{border:0;background:none;padding:0 1px;font:inherit;color:inherit;cursor:pointer;border-bottom:2px dotted var(--amber);border-radius:4px;min-height:32px}
.story-word:hover,.story-word:focus-visible{background:color-mix(in srgb,var(--amber) 22%,transparent);outline:none}
.story-gloss{border:1.5px solid var(--amber);border-radius:14px;padding:12px 14px;margin:12px 0;line-height:1.9;background:color-mix(in srgb,var(--amber) 8%,var(--surface))}
.story-choices{display:grid;gap:10px;margin-top:16px}
.story-choice{text-align:right;background:var(--surface);border:1.5px solid var(--line);border-radius:16px;padding:14px 16px;cursor:pointer;font-family:inherit;color:var(--ink);min-height:52px}
.story-choice:hover,.story-choice:focus-visible{border-color:var(--amber);outline:none}
.story-choice b{display:block;font-size:calc(1.02rem * var(--lesson-fs));line-height:1.8}
.story-choice span{color:var(--muted);font-size:.92rem}
.story-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.story-actions .btn,.story-actions .ctl{min-height:44px}
.story-end{border:1.5px solid var(--teal);border-radius:16px;padding:14px 16px;margin:14px 0;line-height:1.95}
.story-saved{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.story-saved span{background:var(--surface2);border:1px solid var(--line);border-radius:99px;padding:5px 12px;font-weight:800;font-size:.9rem}
"""
rep("</style>", CSS + "</style>")

VIEW = """
<!-- story-v1-html -->
<div id="storyView" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="storyBack" type="button">→ برگشت به تمرین‌ها</button>
<div class="lesson-head"><h2>داستان شغلی تعاملی</h2><div class="de" dir="ltr">Interaktive Berufsgeschichte · A2</div>
<p>داستان را بخوان، روی واژه‌های خط‌دار بزن تا معنی‌شان را ببینی، و مسیر داستان را خودت انتخاب کن. هر انتخاب، پایان را عوض می‌کند.</p></div>
<section class="p0-card" aria-label="داستان تعاملی راه‌آهن"><div id="storyBody"></div></section>
</div></div>
<!-- /story-v1-html -->
"""
rep('<div id="practiceView" class="hidden">', VIEW + '<div id="practiceView" class="hidden">')
rep('"newsView","p0SpeakingView","missionView"]', '"newsView","p0SpeakingView","missionView","storyView"]')
rep('missionView:"navPractice"}', 'missionView:"navPractice",storyView:"navPractice"}')

JS = r"""
<script>
/* story-v1: داستان شغلی تعاملی — نمونه راه‌آهن، متن اصل A2.
   شاخه‌ای با چند پایان؛ واژه قابل کلیک + ذخیره در مرور؛ تمرین پایانی.
   ذخیره جدا story-v1 / story-review-v1 تا پیشرفت اصلی دست نخورد. */
(function(){
"use strict";
var SKEY="story-v1", RKEY="story-review-v1";
function read(k,d){try{var v=JSON.parse(localStorage.getItem(k)||"null");return v==null?d:v;}catch(e){return d;}}
function write(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function escS(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function fa(n){return (typeof faNum==="function")?faNum(n):String(n);}

/* واژه‌نامه داستان: شکل در متن -> [واژه با آرتیکل, معنی فارسی] */
var GLOSS={
 "Zugbegleiter":["der Zugbegleiter","مهماندار قطار"],
 "Abteil":["das Abteil","کوپه"],
 "Fahrkarte":["die Fahrkarte","بلیت"],
 "Wagen":["der Wagen","واگن"],
 "Platz":["der Platz","صندلی، جا"],
 "ruhig":["ruhig","آرام"],
 "wütend":["wütend","عصبانی"],
 "prüfen":["prüfen","بررسی کردن"],
 "begleiten":["begleiten","همراهی کردن"],
 "besetzt":["besetzt","اشغال‌شده، پر"],
 "schläft":["schlafen","خوابیدن"],
 "wecken":["wecken","بیدار کردن"],
 "frei":["frei","آزاد، خالی"],
 "Tee":["der Tee","چای"],
 "Entschuldigung":["die Entschuldigung","عذرخواهی؛ ببخشید"],
 "leise":["leise","آهسته، بی‌صدا"],
 "Gepäck":["das Gepäck","بار، چمدان"],
 "lächelt":["lächeln","لبخند زدن"]
};

/* گره‌های داستان. [[واژه]] یعنی قابل کلیک. */
var NODES={
 start:{title:"واگن اشتباه",de:"Der falsche Wagen",
  text:"Es ist Abend. Du bist [[Zugbegleiter]] und gehst durch den Zug. In einem [[Abteil]] sitzt eine Frau. Sie ist [[wütend]] und sagt laut: „Mein [[Platz]] ist hier, aber ein Mann sitzt auf meinem Platz!“ Die anderen Fahrgäste schauen dich an.",
  fa:"عصر است. تو مهماندار قطاری و در قطار راه می‌روی. در یک کوپه زنی نشسته است. عصبانی است و بلند می‌گوید: «جای من اینجاست، ولی یک مرد روی جایم نشسته!» بقیه مسافرها به تو نگاه می‌کنند.",
  choices:[
   {de:"„Guten Abend. Darf ich Ihre Fahrkarte sehen?“",fa:"آرام بلیت را بررسی کن",to:"calm"},
   {de:"„Bitte stehen Sie auf. Das ist nicht Ihr Platz.“",fa:"مستقیم بگو بلند شود",to:"strict"}]},
 calm:{title:"اول بلیت",de:"Zuerst die Fahrkarte",
  text:"Du bleibst [[ruhig]] und [[prüfen|prüfst]] die [[Fahrkarte]]. Auf der Fahrkarte steht: [[Wagen]] 7, [[Platz]] 21. Aber ihr seid in Wagen 5. Du sagst freundlich: „Ihr Platz ist in Wagen 7. Ich zeige Ihnen den Weg.“",
  fa:"آرام می‌مانی و بلیت را بررسی می‌کنی. روی بلیت نوشته: واگن ۷، صندلی ۲۱. ولی شما در واگن ۵ هستید. دوستانه می‌گویی: «جای شما در واگن ۷ است. راه را نشانتان می‌دهم.»",
  choices:[
   {de:"Du begleitest die Frau zu Wagen 7.",fa:"همراهش برو تا واگن ۷",to:"walk"},
   {de:"„Gehen Sie geradeaus, dann links.“",fa:"فقط راه را توضیح بده",to:"point"}]},
 strict:{title:"صدای بلندتر",de:"Noch lauter",
  text:"Die Frau wird noch wütender. „Ich habe eine [[Fahrkarte]]! Warum muss ich aufstehen?“ Die Fahrgäste werden unruhig. Du atmest tief und sagst: „[[Entschuldigung]]. Ich [[prüfen|prüfe]] Ihre Fahrkarte zusammen mit Ihnen.“",
  fa:"زن عصبانی‌تر می‌شود. «من بلیت دارم! چرا باید بلند شوم؟» مسافرها بی‌قرار می‌شوند. نفس عمیق می‌کشی و می‌گویی: «ببخشید. بلیتتان را با هم بررسی می‌کنم.»",
  choices:[
   {de:"Die Fahrkarte prüfen: Wagen 7, Platz 21.",fa:"بلیت را بررسی کن: واگن ۷، صندلی ۲۱",to:"walk"}]},
 point:{title:"دوباره برگشت",de:"Sie kommt zurück",
  text:"Nach fünf Minuten kommt die Frau zurück. Sie hat ihr [[Gepäck]] noch in der Hand und ist müde. „Ich finde Wagen 7 nicht“, sagt sie [[leise]]. Jetzt gehst du mit ihr.",
  fa:"بعد از پنج دقیقه زن برمی‌گردد. هنوز چمدانش دستش است و خسته است. آهسته می‌گوید: «واگن ۷ را پیدا نمی‌کنم.» حالا همراهش می‌روی.",
  choices:[
   {de:"Du begleitest die Frau zu Wagen 7.",fa:"همراهش برو تا واگن ۷",to:"walk"}]},
 walk:{title:"صندلی پر است",de:"Der Platz ist besetzt",
  text:"In [[Wagen]] 7 ist [[Platz]] 21 [[besetzt]]. Ein alter Mann [[schläft]] dort. Die Frau schaut dich an: „Und jetzt?“ Im nächsten [[Abteil]] ist ein Platz [[frei]], aber ohne Fenster.",
  fa:"در واگن ۷ صندلی ۲۱ اشغال شده است. مردی پیر آنجا خوابیده. زن به تو نگاه می‌کند: «حالا چه؟» در کوپه بعدی یک صندلی آزاد هست، ولی بدون پنجره.",
  choices:[
   {de:"Den Mann leise wecken.",fa:"مرد را آهسته بیدار کن",to:"wake"},
   {de:"Der Frau den freien Platz anbieten.",fa:"صندلی آزاد را به زن پیشنهاد بده",to:"freeSeat"},
   {de:"„Das ist Ihr Platz. Setzen Sie sich einfach.“",fa:"اصرار کن همان‌جا بنشیند",to:"insist"}]},
 wake:{title:"پایان خوب",de:"Ein gutes Ende",end:"good",
  text:"Du [[wecken|weckst]] den Mann [[leise]]. Er sagt: „[[Entschuldigung]], ich bin müde.“ Er geht zu seinem Platz. Die Frau setzt sich, [[lächelt]] und sagt: „Danke. Ein [[Tee]] wäre jetzt schön.“ Du bringst ihr einen Tee.",
  fa:"مرد را آهسته بیدار می‌کنی. می‌گوید: «ببخشید، خسته‌ام.» به جای خودش می‌رود. زن می‌نشیند، لبخند می‌زند و می‌گوید: «ممنون. حالا یک چای خوب می‌شود.» برایش چای می‌آوری.",
  choices:[]},
 freeSeat:{title:"پایان آرام",de:"Ein ruhiges Ende",end:"ok",
  text:"Die Frau nimmt den freien [[Platz]] ohne Fenster. „Hauptsache, ich kann sitzen“, sagt sie. Du hilfst ihr mit dem [[Gepäck]] und bringst ihr einen [[Tee]]. Sie ist nicht mehr [[wütend]].",
  fa:"زن صندلی آزاد بدون پنجره را قبول می‌کند. می‌گوید: «مهم این است که می‌توانم بنشینم.» در چمدان کمکش می‌کنی و برایش چای می‌آوری. دیگر عصبانی نیست.",
  choices:[]},
 insist:{title:"پایان پرسر و صدا",de:"Ein lautes Ende",end:"learn",
  text:"Die Frau setzt sich neben den schlafenden Mann. Beide sind unzufrieden und sprechen laut. Die anderen Fahrgäste beschweren sich. Du lernst: Im Zug hilft [[ruhig]] sprechen mehr als laut sprechen.",
  fa:"زن کنار مرد خوابیده می‌نشیند. هر دو ناراضی‌اند و بلند صحبت می‌کنند. بقیه مسافرها شکایت می‌کنند. یاد می‌گیری: در قطار آرام صحبت کردن بیشتر از بلند صحبت کردن کمک می‌کند.",
  choices:[]}
};
var ORDER=["start","calm","strict","point","walk","wake","freeSeat","insist"];
var QUIZ=[
 {q:"Warum ist die Frau am Anfang wütend?",fa:"چرا زن اول داستان عصبانی است؟",
  opts:["Ein Mann sitzt auf ihrem Platz.","Der Zug ist zu spät.","Sie hat keine Fahrkarte."],a:0},
 {q:"Was steht auf der Fahrkarte?",fa:"روی بلیت چه نوشته شده؟",
  opts:["Wagen 5, Platz 7","Wagen 7, Platz 21","Wagen 21, Platz 7"],a:1},
 {q:"Was hilft im Zug am besten?",fa:"در قطار چه چیزی بیشتر کمک می‌کند؟",
  opts:["Laut sprechen","Weggehen","Ruhig sprechen und prüfen"],a:2}
];

function state(){
  var st=read(SKEY,null);
  if(!st||!NODES[st.node]){st={node:"start",path:["start"],showFa:false,quiz:{},endings:[],done:false};write(SKEY,st);}
  return st;
}
function save(st){write(SKEY,st);}
function plainText(t){return t.replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,function(m,k,form){return form||k;});}
function richText(t){
  return escS(t).replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,function(m,k,form){
    return "<button type='button' class='story-word' data-story-word='"+escS(k)+"' dir='ltr'>"+escS(form||k)+"</button>";
  });
}
function speakStory(text,rate){
  if(!("speechSynthesis" in window))return;
  window.speechSynthesis.cancel();
  var u=new SpeechSynthesisUtterance(text);u.lang="de-DE";u.rate=rate;
  if(typeof pickGermanVoices==="function"){var p=pickGermanVoices();if(p&&(p.female||p.male))u.voice=p.female||p.male;}
  window.speechSynthesis.speak(u);
}
function savedWords(){return read(RKEY,[]);}
function render(){
  var box=document.getElementById("storyBody");if(!box)return;
  var st=state(), node=NODES[st.node];
  var total=5, done=Math.min(st.path.length,total);
  var bars="";for(var i=0;i<total;i++)bars+="<i class='"+(i<done-1?"done":(i===done-1?"now":""))+"'></i>";
  var html="<div class='story-progress' aria-hidden='true'>"+bars+"</div>"+
   "<p class='mini'>داستان نمونه راه‌آهن · سطح A2 · قدم "+fa(done)+" از "+fa(total)+
   (st.endings.length?" · پایان‌های دیده‌شده: "+fa(st.endings.length)+" از "+fa(3):"")+"</p>"+
   "<h3>"+escS(node.title)+"</h3><p class='de' dir='ltr' style='text-align:left;margin:0 0 8px;font-weight:800'>"+escS(node.de)+"</p>"+
   "<p class='story-text' dir='ltr'>"+richText(node.text)+"</p>"+
   "<div id='storyGloss'></div>"+
   "<div class='story-actions'>"+
   "<button class='ctl' id='storyListen' type='button'>گوش کن</button>"+
   "<button class='ctl' id='storyListenSlow' type='button'>آهسته گوش کن</button>"+
   "<button class='ctl' id='storyFaBtn' type='button'>"+(st.showFa?"پنهان‌کردن ترجمه":"ترجمه فارسی")+"</button>"+
   "<button class='ctl' id='storyRestart' type='button'>از اول</button></div>";
  if(st.showFa)html+="<p class='story-fa'>"+escS(node.fa)+"</p>";
  if(node.end){
    var endFa=node.end==="good"?"پایان خوب: مسافر آرام شد و به جایش رسید.":
      node.end==="ok"?"پایان آرام: مشکل حل شد، هرچند صندلی پنجره نداشت.":
      "پایان آموزشی: این مسیر سر و صدا ساخت؛ دوباره امتحان کن و مسیر دیگری را انتخاب کن.";
    html+="<div class='story-end'><b>"+escS(endFa)+"</b></div>"+quizHtml(st)+savedHtml();
  }else{
    html+="<p class='mini' style='margin-top:14px'>تو چه کار می‌کنی؟</p><div class='story-choices'>"+
     node.choices.map(function(c,i){
       return "<button type='button' class='story-choice' data-story-choice='"+i+"'><b dir='ltr'>"+escS(c.de)+"</b><span>"+escS(c.fa)+"</span></button>";
     }).join("")+"</div>";
  }
  box.innerHTML=html;
  bind(st,node);
}
function quizHtml(st){
  var answered=Object.keys(st.quiz).length, score=0;
  QUIZ.forEach(function(q,i){if(st.quiz[i]===q.a)score++;});
  var html="<h4>تمرین پایانی</h4>"+QUIZ.map(function(q,i){
    var picked=st.quiz[i];
    return "<div class='ex'><p class='ex-q'><span class='de' dir='ltr'>"+escS(q.q)+"</span><br>"+escS(q.fa)+"</p>"+
     q.opts.map(function(o,j){
       var cls="opt"+(picked!=null?(j===q.a?" correct":(j===picked?" wrong":"")):"");
       return "<button type='button' class='"+cls+"' data-story-quiz='"+i+":"+j+"' dir='ltr'"+(picked!=null?" disabled":"")+">"+escS(o)+"</button>";
     }).join("")+"</div>";
  }).join("");
  if(answered===QUIZ.length){
    html+="<p class='feedback show "+(score===QUIZ.length?"ok":"bad")+"'>نتیجه تمرین: "+fa(score)+" از "+fa(QUIZ.length)+
     (score===QUIZ.length?" · آفرین، داستان را کامل فهمیدی.":" · جواب‌های درست سبز شده‌اند؛ یک بار دیگر داستان را بخوان.")+"</p>"+
     "<div class='story-actions'><button class='btn btn-amber' id='storyAgain' type='button'>مسیر دیگری را امتحان کن</button></div>";
  }
  return html;
}
function savedHtml(){
  var w=savedWords();if(!w.length)return "";
  return "<h4>واژه‌های ذخیره‌شده برای مرور</h4><div class='story-saved'>"+
   w.map(function(x){return "<span dir='ltr'>"+escS(x.de)+"</span><span>"+escS(x.fa)+"</span>";}).join("")+"</div>";
}
function bind(st,node){
  document.querySelectorAll("[data-story-word]").forEach(function(b){
    b.onclick=function(){
      var k=b.getAttribute("data-story-word"), g=GLOSS[k];if(!g)return;
      var saved=savedWords().some(function(x){return x.de===g[0];});
      document.getElementById("storyGloss").innerHTML=
       "<div class='story-gloss'><b dir='ltr'>"+escS(g[0])+"</b> · "+escS(g[1])+
       "<div class='story-actions'><button class='ctl' id='storyWordSay' type='button'>تلفظ</button>"+
       "<button class='ctl' id='storyWordSave' type='button'"+(saved?" disabled":"")+">"+(saved?"در مرور ذخیره شده":"ذخیره برای مرور")+"</button></div></div>";
      document.getElementById("storyWordSay").onclick=function(){speakStory(g[0],0.8);};
      var sb=document.getElementById("storyWordSave");
      if(sb)sb.onclick=function(){
        var w=savedWords();w.push({de:g[0],fa:g[1],at:Date.now()});write(RKEY,w);
        sb.disabled=true;sb.textContent="در مرور ذخیره شده";
      };
    };
  });
  document.querySelectorAll("[data-story-choice]").forEach(function(b){
    b.onclick=function(){
      var c=node.choices[+b.getAttribute("data-story-choice")];if(!c)return;
      st.node=c.to;st.path.push(c.to);st.showFa=false;
      var n=NODES[c.to];
      if(n.end&&st.endings.indexOf(c.to)<0)st.endings.push(c.to);
      save(st);render();window.scrollTo({top:0,behavior:"instant"});
    };
  });
  document.querySelectorAll("[data-story-quiz]").forEach(function(b){
    b.onclick=function(){
      var p=b.getAttribute("data-story-quiz").split(":");
      st.quiz[p[0]]=+p[1];save(st);
      if(Object.keys(st.quiz).length===QUIZ.length&&typeof awardXp==="function"){
        awardXp("story|railway-sample|"+st.node,15);
      }
      render();
    };
  });
  var L=document.getElementById("storyListen");if(L)L.onclick=function(){speakStory(plainText(node.text),0.92);};
  var LS=document.getElementById("storyListenSlow");if(LS)LS.onclick=function(){speakStory(plainText(node.text),0.65);};
  var F=document.getElementById("storyFaBtn");if(F)F.onclick=function(){st.showFa=!st.showFa;save(st);render();};
  var R=document.getElementById("storyRestart");if(R)R.onclick=function(){restart(st);};
  var A=document.getElementById("storyAgain");if(A)A.onclick=function(){restart(st);};
}
function restart(st){
  st.node="start";st.path=["start"];st.showFa=false;st.quiz={};save(st);render();
  window.scrollTo({top:0,behavior:"instant"});
}
function openStory(){if(typeof showOnly==="function")showOnly("storyView");render();window.scrollTo({top:0,behavior:"instant"});}
window.openStory=openStory;
var back=document.getElementById("storyBack");
if(back)back.onclick=function(){showOnly("practiceView");};
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!document.getElementById("storyHub")){
  var b=document.createElement("button");b.className="hub-item";b.id="storyHub";b.type="button";
  b.innerHTML="<b>داستان شغلی تعاملی</b><span>داستان شاخه‌ای راه‌آهن؛ انتخاب تو پایان را عوض می‌کند</span>";
  b.onclick=openStory;
  var mission=document.getElementById("missionHub");
  if(mission&&mission.nextSibling)hub.insertBefore(b,mission.nextSibling);else hub.insertBefore(b,hub.firstChild);
}
})();
</script>
"""
rep("</body>", JS + "</body>")
P.write_text(s, encoding="utf-8")
print("story applied", len(s))
