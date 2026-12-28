#!/usr/bin/env python3
"""مأموریت شغلی روز: واژه + دیالوگ + کوییز + گفتاری در یک جریان.
اصل تازه، بدون کپی از لینگوفا؛ فقط مکانیک کلی مأموریت روزانه.
خطاها به مرور فردا وصل می‌شوند. ذخیره جدا: mission-v1 / mission-review-v1.
"""
from pathlib import Path
P = Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
orig = s
if "mission-v1" in s:
    print("already applied"); raise SystemExit

def rep(old, new, n=1):
    global s
    assert old in s, old[:90]
    s = s.replace(old, new, n)

# 1) CSS
CSS = """
/* mission-v1-css */
.mission-card{background:linear-gradient(135deg,var(--navy),var(--navy2));color:#fff;border-radius:24px;padding:20px;margin:18px 0;box-shadow:var(--shadow)}
.mission-card h2{margin:0 0 6px;color:#fff}
.mission-card .mini{color:rgba(255,255,255,.82);line-height:1.9}
.mission-meta{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
.mission-meta span{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.25);border-radius:99px;padding:5px 12px;font-weight:800;font-size:.88rem}
.mission-steps{display:flex;gap:6px;margin:14px 0}
.mission-steps i{flex:1;height:8px;border-radius:99px;background:var(--line)}
.mission-steps i.done{background:var(--teal)}
.mission-steps i.now{background:var(--amber)}
.mission-jobchips{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
.mission-chip{border:1.5px solid var(--line);background:var(--surface);color:var(--ink);border-radius:99px;padding:9px 14px;font-weight:800;min-height:44px;cursor:pointer;font-family:inherit}
.mission-chip.active{background:var(--navy);color:#fff;border-color:var(--navy)}
.mission-word{font-size:1.7rem;font-weight:900;text-align:center;padding:22px 10px 6px}
.mission-meaning{text-align:center;font-size:1.15rem;font-weight:800;color:var(--teal);min-height:2em;padding-bottom:10px}
.mission-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.mission-actions .btn,.mission-actions .ctl{min-height:44px}
.mission-review-item{border:1px dashed var(--amber);border-radius:14px;padding:12px;margin:10px 0;line-height:1.9}
"""
rep("</style>", CSS + "</style>")

# 2) home card after today plan
rep('<section class="today-card" id="todayPlanCard" aria-label="برنامه امروز من"><div id="todayPlanBody"></div></section>',
    '<section class="today-card" id="todayPlanCard" aria-label="برنامه امروز من"><div id="todayPlanBody"></div></section>\n'
    '<section class="mission-card" id="missionCard" aria-label="مأموریت شغلی روز"><div id="missionCardBody"></div></section>')

# 3) mission view before practiceView
VIEW = """
<!-- mission-v1-html -->
<div id="missionView" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="missionBack" type="button">→ برگشت به خانه</button>
<div class="lesson-head"><h2>مأموریت شغلی روز</h2><div class="de" dir="ltr">Berufsmission des Tages</div>
<p>یک موقعیت واقعی از شغل خودت: واژه، دیالوگ، کوییز و گفتاری در یک جریان کوتاه. خطاها فردا برای مرور برمی‌گردند.</p></div>
<div class="mission-jobchips" id="missionJobs" aria-label="انتخاب مسیر شغلی مأموریت"></div>
<section class="p0-card" aria-label="مأموریت امروز"><div id="missionBody"></div></section>
</div></div>
<!-- /mission-v1-html -->
"""
rep('<div id="practiceView" class="hidden">', VIEW + '<div id="practiceView" class="hidden">')

# 4) showOnly knows missionView
rep('"newsView","p0SpeakingView"]', '"newsView","p0SpeakingView","missionView"]')
rep('p0SpeakingView:"navPractice"}', 'p0SpeakingView:"navPractice",missionView:"navPractice"}')

# 5) JS before </body>
JS = r"""
<script>
/* mission-v1: مأموریت شغلی روز — جریان یکپارچه واژه/دیالوگ/کوییز/گفتاری.
   محتوای اصل موجود مسیرهای شغلی؛ ذخیره جدا تا پیشرفت اصلی دست نخورد.
   خطای هر قدم وارد mission-review-v1 می‌شود و فردا اول مأموریت مرور می‌شود. */
(function(){
"use strict";
var MKEY="mission-v1", RKEY="mission-review-v1";
function read(k,d){try{var v=JSON.parse(localStorage.getItem(k)||"null");return v==null?d:v;}catch(e){return d;}}
function write(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function escM(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function fa(n){return (typeof faNum==="function")?faNum(n):String(n);}
function profile(){var p=read("almani-today-profile-v1",null);return p&&p.jobId?p:null;}
function trackById(id){for(var i=0;i<CAREER_TRACKS.length;i++)if(CAREER_TRACKS[i][0]===id)return CAREER_TRACKS[i];return CAREER_TRACKS[0];}
function curJobId(){var st=read(MKEY,null);if(st&&st.date===todayKey()&&st.jobId)return st.jobId;var p=profile();return p?p.jobId:CAREER_TRACKS[0][0];}
function seed(str){var h=0;for(var i=0;i<str.length;i++)h=(h*31+str.charCodeAt(i))>>>0;return h;}
function pick(arr,n,off){var out=[];if(!arr||!arr.length)return out;for(var i=0;i<Math.min(n,arr.length);i++)out.push(arr[(off+i)%arr.length]);return out;}
function wordNorm(v){if(Array.isArray(v))return{de:v[0],fa:v[1]};var p=String(v).split(" — ");return{de:p[0],fa:p.slice(1).join(" — ")};}
function missionData(jobId){
  var t=trackById(jobId), sd=seed(todayKey()+"|"+jobId);
  var words=(t[4]||[]).map(wordNorm);
  var word=words.length?words[sd%words.length]:{de:"die Arbeit",fa:"کار"};
  var dialogue=pick(t[8]||[],4,sd);
  if(!dialogue.length)dialogue=pick((t[5]||[]).map(function(e){return["—",e[0],e[1]];}),4,sd);
  var quiz=pick(t[6]||[],2,sd*7+3);
  var sents=t[5]||[];
  var speak=sents.length?sents[(sd*13+5)%sents.length]:["Guten Tag! Wie kann ich Ihnen helfen?","روز بخیر! چطور می‌توانم کمکتان کنم؟"];
  return {track:t,word:word,dialogue:dialogue,quiz:quiz,speak:speak};
}
function state(jobId){
  var st=read(MKEY,null);
  if(!st||st.date!==todayKey()||st.jobId!==jobId){
    st={date:todayKey(),jobId:jobId,step:0,done:[],completed:false,speakScore:null,errors:[]};
    write(MKEY,st);
  }
  return st;
}
function dueReviews(){
  var now=Date.now();
  return read(RKEY,[]).filter(function(r){return r.due<=now;});
}
function queueReview(key,text,faText){
  var list=read(RKEY,[]), tomorrow=new Date();tomorrow.setDate(tomorrow.getDate()+1);tomorrow.setHours(6,0,0,0);
  list=list.filter(function(r){return r.key!==key;});
  list.push({key:key,text:text,fa:faText,due:tomorrow.getTime(),from:todayKey()});
  write(RKEY,list.slice(-40));
}
function clearReview(key){write(RKEY,read(RKEY,[]).filter(function(r){return r.key!==key;}));}
function stepsFor(jobId){
  var steps=[];
  if(dueReviews().length)steps.push({id:"review",title:"مرور خطاهای قبلی"});
  steps.push({id:"word",title:"واژه کلیدی"});
  steps.push({id:"dialogue",title:"دیالوگ محل کار"});
  steps.push({id:"quiz",title:"کوییز کوتاه"});
  steps.push({id:"speak",title:"گفتاری"});
  return steps;
}
function renderCard(){
  var box=document.getElementById("missionCardBody");if(!box)return;
  var jobId=curJobId(), d=missionData(jobId), st=state(jobId), steps=stepsFor(jobId);
  var doneCount=steps.filter(function(s){return st.done.indexOf(s.id)>=0;}).length;
  var due=dueReviews().length;
  box.innerHTML="<h2>مأموریت شغلی روز</h2>"+
   "<p class='mini'>موقعیت امروز از مسیر «"+escM(d.track[1])+"»: واژه، دیالوگ، کوییز و گفتاری در یک جریان. "+
   (st.completed?"مأموریت امروز کامل شد ✓ فردا موقعیت تازه می‌آید.":"حدود پنج دقیقه؛ خطاها فردا برای مرور برمی‌گردند.")+"</p>"+
   "<div class='mission-meta'><span>"+escM(d.track[1])+"</span><span>قدم "+fa(Math.min(doneCount+ (st.completed?0:1),steps.length))+" از "+fa(steps.length)+"</span>"+
   (due?"<span>مرور خطا: "+fa(due)+"</span>":"")+
   (st.speakScore!=null?"<span>گفتاری: "+fa(st.speakScore)+" درصد</span>":"")+"</div>"+
   "<button class='btn btn-amber' id='missionOpen' type='button'>"+(st.completed?"دیدن مأموریت امروز":(doneCount?"ادامه مأموریت":"شروع مأموریت"))+"</button>";
  document.getElementById("missionOpen").onclick=openMission;
}
function renderJobs(jobId){
  var box=document.getElementById("missionJobs");if(!box)return;
  box.innerHTML=CAREER_TRACKS.map(function(t){
    return "<button type='button' class='mission-chip"+(t[0]===jobId?" active":"")+"' data-mission-job='"+escM(t[0])+"'>"+escM(t[1])+"</button>";
  }).join("");
  box.querySelectorAll("[data-mission-job]").forEach(function(b){b.onclick=function(){
    var st=state(b.getAttribute("data-mission-job"));st.step=0;write(MKEY,st);renderMission();renderCard();
  };});
}
function normWords(x){return String(x||"").toLowerCase().replace(/[.,!?;:„“"()]/g," ").split(/\s+/).filter(Boolean);}
function renderMission(){
  var jobId=curJobId(), d=missionData(jobId), st=state(jobId), steps=stepsFor(jobId);
  renderJobs(jobId);
  var idx=Math.min(st.step,steps.length-1), step=steps[idx];
  var body=document.getElementById("missionBody");if(!body)return;
  var head="<div class='mini'>مسیر: "+escM(d.track[1])+" · قدم "+fa(idx+1)+" از "+fa(steps.length)+": "+escM(step.title)+"</div>"+
   "<div class='mission-steps' aria-hidden='true'>"+steps.map(function(s,i){
     return "<i class='"+(st.done.indexOf(s.id)>=0?"done":(i===idx?"now":""))+"'></i>";}).join("")+"</div>";
  function finishStep(){
    if(st.done.indexOf(step.id)<0)st.done.push(step.id);
    if(idx>=steps.length-1){
      st.completed=true;write(MKEY,st);
      if(typeof awardXp==="function")awardXp("mission|"+todayKey()+"|"+jobId,20);
      renderMission();renderCard();return;
    }
    st.step=idx+1;write(MKEY,st);renderMission();renderCard();
    window.scrollTo({top:0,behavior:"instant"});
  }
  if(st.completed){
    body.innerHTML=head+"<h3>مأموریت امروز کامل شد ✓</h3>"+
     "<p>واژه امروز: <b dir='ltr'>"+escM(d.word.de)+"</b> یعنی «"+escM(d.word.fa)+"»."+
     (st.speakScore!=null?" پوشش گفتاری تو "+fa(st.speakScore)+" درصد بود.":"")+"</p>"+
     (st.errors.length?"<p class='mini'>"+fa(st.errors.length)+" مورد برای مرور فردا ذخیره شد؛ فردا اول مأموریت برمی‌گردد.</p>":"<p class='mini'>خطایی برای مرور فردا نمانده. آفرین.</p>")+
     "<div class='mission-actions'><button class='ctl' id='missionAgain' type='button'>مرور دوباره قدم‌ها</button>"+
     "<button class='btn btn-amber' id='missionHome' type='button'>برگشت به خانه</button></div>";
    document.getElementById("missionAgain").onclick=function(){st.completed=false;st.step=0;st.done=[];write(MKEY,st);renderMission();};
    document.getElementById("missionHome").onclick=function(){showOnly("homeView");if(typeof updateProgress==="function")updateProgress();renderCard();};
    return;
  }
  if(step.id==="review"){
    var due=dueReviews();
    body.innerHTML=head+"<h3>اول خطاهای قبلی را مرور کن</h3>"+
     due.map(function(r){return "<div class='mission-review-item'><b dir='ltr'>"+escM(r.text)+"</b><br>"+escM(r.fa)+"</div>";}).join("")+
     "<p class='mini'>هر مورد را بلند بگو، بعد ادامه بده. این‌ها از خطای مأموریت‌های قبلی آمده‌اند.</p>"+
     "<div class='mission-actions'><button class='btn btn-amber' id='missionNext' type='button'>مرور کردم، قدم بعدی</button></div>";
    document.getElementById("missionNext").onclick=function(){due.forEach(function(r){clearReview(r.key);});finishStep();};
  }
  else if(step.id==="word"){
    var flipped=false;
    body.innerHTML=head+"<h3>واژه کلیدی امروز</h3>"+
     "<div class='mission-word' dir='ltr'>"+escM(d.word.de)+"</div>"+
     "<div class='mission-meaning' id='missionMeaning'>معنی را حدس بزن، بعد نشانش بده.</div>"+
     "<div class='mission-actions'><button class='ctl' id='missionWordListen' type='button'>شنیدن واژه</button>"+
     "<button class='ctl' id='missionFlip' type='button'>نشان دادن معنی</button></div>"+
     "<div class='mission-actions'><button class='btn btn-amber' id='missionKnow' type='button'>بلدم ✓</button>"+
     "<button class='ctl' id='missionNotYet' type='button'>هنوز نه</button></div>";
    document.getElementById("missionWordListen").onclick=function(){if(typeof speak==="function")speak(d.word.de.replace(/^(der|die|das)\s+/i,""));};
    document.getElementById("missionFlip").onclick=function(){flipped=true;document.getElementById("missionMeaning").textContent=d.word.fa;};
    document.getElementById("missionKnow").onclick=finishStep;
    document.getElementById("missionNotYet").onclick=function(){
      queueReview("word|"+jobId+"|"+d.word.de,d.word.de,d.word.fa);
      if(st.errors.indexOf(d.word.de)<0)st.errors.push(d.word.de);write(MKEY,st);finishStep();
    };
  }
  else if(step.id==="dialogue"){
    body.innerHTML=head+"<h3>دیالوگ محل کار</h3><p class='mini'>هر خط را بلند بگو، بعد با دکمه شنیدن مقایسه کن.</p>"+
     d.dialogue.map(function(r,j){
       return "<div class='role-line'><div class='who'>"+escM(r[0])+"</div><div class='body'><div class='de' dir='ltr'>"+escM(r[1])+"</div><div>"+escM(r[2])+"</div></div>"+
       "<button class='speak-mini' data-mission-say='"+j+"' type='button'>▶ بشنو</button></div>";
     }).join("")+
     "<div class='mission-actions'><button class='btn btn-amber' id='missionNext' type='button'>بلند گفتم، قدم بعدی</button></div>";
    body.querySelectorAll("[data-mission-say]").forEach(function(b){b.onclick=function(){
      if(typeof speak==="function")speak(d.dialogue[+b.getAttribute("data-mission-say")][1],"passenger");};});
    document.getElementById("missionNext").onclick=finishStep;
  }
  else if(step.id==="quiz"){
    var answered={};
    body.innerHTML=head+"<h3>کوییز کوتاه</h3>"+
     d.quiz.map(function(q,j){
       return "<div class='news-q'><b>"+fa(j+1)+". </b>"+escM(q[0])+"<div class='opts'>"+
        q[1].map(function(o,k){return "<button class='opt' data-mq='"+j+"' data-mo='"+k+"' type='button'>"+escM(o)+"</button>";}).join("")+
        "</div><div class='feedback' role='status'></div></div>";
     }).join("")+
     "<div class='mission-actions'><button class='btn btn-amber' id='missionNext' type='button' disabled>قدم بعدی</button></div>"+
     "<p class='mini'>برای ادامه، به هر دو سؤال جواب بده. جواب غلط فردا برای مرور برمی‌گردد.</p>";
    body.querySelectorAll("[data-mq]").forEach(function(b){b.onclick=function(){
      var j=+b.getAttribute("data-mq"),k=+b.getAttribute("data-mo"),q=d.quiz[j];
      var box=b.closest(".news-q"),fb=box.querySelector(".feedback");
      box.querySelectorAll(".opt").forEach(function(x){x.classList.remove("correct","wrong");});
      if(k===q[2]){b.classList.add("correct");fb.className="feedback show ok";fb.textContent="درست است. "+(q[3]||"");}
      else{b.classList.add("wrong");fb.className="feedback show bad";fb.textContent="نه. "+(q[3]||"دوباره تلاش کن.");
        queueReview("quiz|"+jobId+"|"+q[0],q[0],q[3]||"");
        if(st.errors.indexOf(q[0])<0)st.errors.push(q[0]);write(MKEY,st);}
      answered[j]=true;
      if(Object.keys(answered).length>=d.quiz.length)document.getElementById("missionNext").disabled=false;
    };});
    document.getElementById("missionNext").onclick=finishStep;
  }
  else if(step.id==="speak"){
    body.innerHTML=head+"<h3>گفتاری: این جمله را بگو</h3>"+
     "<div class='speak-prompt' dir='ltr'>"+escM(d.speak[0])+"</div><div class='speak-fa'>"+escM(d.speak[1])+"</div>"+
     "<div class='mission-actions'><button class='ctl' id='missionSpeakListen' type='button'>شنیدن جمله</button>"+
     "<button class='ctl' id='missionSpeakRec' type='button'>گفتن با میکروفن</button></div>"+
     "<label for='missionTranscript' style='display:block;margin-top:14px;font-weight:800'>متن شنیده‌شده یا نوشته تو</label>"+
     "<textarea class='write-area' id='missionTranscript' dir='ltr' placeholder='Was hast du gesagt?'></textarea>"+
     "<div class='mission-actions'><button class='btn btn-amber' id='missionSpeakCheck' type='button'>بررسی و پایان مأموریت</button></div>"+
     "<div class='feedback' id='missionSpeakFb' role='status'></div>"+
     "<p class='mini'>اگر مرورگر تشخیص گفتار آلمانی نداشته باشد، بلند بگو و متن گفته‌ات را بنویس. این نمره رسمی آزمون نیست؛ فقط پوشش واژه‌های جمله هدف سنجیده می‌شود.</p>";
    document.getElementById("missionSpeakListen").onclick=function(){if(typeof speak==="function")speak(d.speak[0]);};
    document.getElementById("missionSpeakRec").onclick=function(){
      var SR=window.SpeechRecognition||window.webkitSpeechRecognition,fb=document.getElementById("missionSpeakFb");
      if(!SR){fb.className="feedback show bad";fb.textContent="این مرورگر تشخیص گفتار ندارد؛ بلند بگو و متن گفته‌ات را دستی بنویس.";return;}
      try{var rec=new SR();rec.lang="de-DE";rec.interimResults=false;
        rec.onresult=function(e){document.getElementById("missionTranscript").value=e.results[0][0].transcript;};
        rec.onerror=function(){fb.className="feedback show bad";fb.textContent="تشخیص گفتار جواب نداد؛ متن گفته‌ات را دستی بنویس.";};
        rec.start();}catch(e){fb.className="feedback show bad";fb.textContent="میکروفن شروع نشد؛ متن گفته‌ات را دستی بنویس.";}
    };
    document.getElementById("missionSpeakCheck").onclick=function(){
      var want=normWords(d.speak[0]),got=normWords(document.getElementById("missionTranscript").value);
      var fb=document.getElementById("missionSpeakFb");
      if(!got.length){fb.className="feedback show bad";fb.textContent="اول بگو یا متن گفته‌ات را بنویس؛ بعد بررسی می‌کنم.";return;}
      var hit=want.filter(function(w){return got.indexOf(w)>=0;});
      var missing=want.filter(function(w){return got.indexOf(w)<0;});
      var score=Math.round(hit.length*100/Math.max(1,want.length));
      st.speakScore=score;write(MKEY,st);
      if(score<60){
        queueReview("speak|"+jobId+"|"+d.speak[0],d.speak[0],d.speak[1]);
        if(st.errors.indexOf(d.speak[0])<0)st.errors.push(d.speak[0]);write(MKEY,st);
        fb.className="feedback show bad";
        fb.textContent="پوشش واژه‌ها: "+fa(score)+" درصد. فقط این ضعف را اصلاح کن: واژه «"+(missing[0]||"")+"» جا افتاده یا واضح شنیده نشده. جمله برای مرور فردا ذخیره شد؛ یک بار دیگر تلاش کن یا مأموریت را تمام کن.";
        var again=document.createElement("button");again.className="btn btn-amber";again.type="button";again.textContent="تمام کردن مأموریت";
        again.onclick=finishStep;fb.after(again);return;
      }
      fb.className="feedback show ok";
      fb.textContent="پوشش واژه‌ها: "+fa(score)+" درصد. آفرین؛ مأموریت کامل می‌شود.";
      setTimeout(finishStep,600);
    };
  }
}
function openMission(){showOnly("missionView");renderMission();window.scrollTo({top:0,behavior:"instant"});}
window.openMission=openMission;
var back=document.getElementById("missionBack");
if(back)back.onclick=function(){showOnly("homeView");if(typeof updateProgress==="function")updateProgress();renderCard();};
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!document.getElementById("missionHub")){
  var b=document.createElement("button");b.className="hub-item";b.id="missionHub";b.type="button";
  b.innerHTML="<b>مأموریت شغلی روز</b><span>واژه، دیالوگ، کوییز و گفتاری در یک جریان</span>";
  b.onclick=openMission;hub.insertBefore(b,hub.firstChild);
}
renderCard();
var homeBtn=document.getElementById("navHome");
if(homeBtn)homeBtn.addEventListener("click",function(){setTimeout(renderCard,0);});
})();
</script>
"""
rep("</body>", JS + "\n</body>")

assert s != orig
P.write_text(s, encoding="utf-8")
print("patched", len(orig), "->", len(s))
