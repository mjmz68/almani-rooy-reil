import pathlib
root=pathlib.Path.home()/"workspace/tools/almani-rooy-reil"
p=root/"index.html"; s=p.read_text()
assert "batch-all-v1" not in s
frags=[]
for n in (1,2,3,4):
    t=(pathlib.Path.home()/f"workspace/goals/a1-1/hidden_files/batch-frag-{n}.js").read_text().strip().rstrip(";")
    assert t.startswith("[") and t.endswith("]"), n
    frags.append(t[1:-1])
data=",".join(frags)

html='''
<!-- batch-all-v1-html -->
<div id="batchView" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="batchBack" type="button">→ برگشت به تمرین‌ها</button>
<div class="lesson-head"><h2>جعبه‌ابزار آلمانی واقعی</h2><div class="de" dir="ltr">Grammatik · Umgangssprache · Berufswörterbuch</div>
<p>همه قالب‌های کاربردی یکجا: قانون‌های جمله، آلمانی طبیعی و اصطلاح، موقعیت‌های محل کار، مرجع سریع گرامر، نردبان داستان و دیکشنری تخصصی همه شغل‌ها. محتوا اصل همین اپ است.</p></div>
<section class="p0-card" aria-label="جعبه ابزار آلمانی"><div id="batchBody"></div></section>
</div></div>
<!-- /batch-all-v1-html -->
'''
s=s.replace('<div id="practiceView"', html+'<div id="practiceView"',1)
# showOnly list + nav
s=s.replace('"telcView"]','"telcView","batchView"]',1)
s=s.replace('telcView:"navPractice"','telcView:"navPractice",batchView:"navPractice"',1)

js='''
<script>
/* batch-all-v1: همه موارد صف + دیکشنری تخصصی مشاغل — محتوای اصل */
(function(){
"use strict";
var SECTIONS=[__DATA__];
var body=document.getElementById("batchBody"); if(!body)return;
var cur=null, dictQ="", dictCareer="all";
function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function fa(n){return typeof window.faNum==="function"?window.faNum(n):String(n);}
function speakB(t,slow){ if(!("speechSynthesis" in window))return; speechSynthesis.cancel();
 var u=new SpeechSynthesisUtterance(t);u.lang="de-DE";u.rate=slow?0.62:0.92;
 if(typeof pickGermanVoices==="function"){var p=pickGermanVoices();if(p&&(p.female||p.male))u.voice=p.female||p.male;}
 speechSynthesis.speak(u);}
function saved(de){return !!(window.state&&window.state.srs&&window.state.srs["batch:"+de]);}
function saveW(de,faText){ if(!(window.state&&window.state.srs))return;
 var id="batch:"+de,r=window.state.srs[id]||{level:0,wrong:0};
 r.level=0;r.due=Date.now();r.story={de:de,fa:faText};window.state.srs[id]=r;
 if(typeof saveProgress==="function")saveProgress();
 if(typeof renderSrsStatus==="function")renderSrsStatus();}
function dictItems(){
 var out=[],seen={};
 function add(de,faText,career,plural){ var k=de+"|"+career; if(seen[k]||!de)return; seen[k]=1;
  out.push({de:de,fa:faText,career:career,plural:plural||""}); }
 if(window.CAREER_TRACKS)CAREER_TRACKS.forEach(function(m){
  (m[4]||[]).forEach(function(w){ if(typeof w==="string"){var p=w.split(" — ");add(p[0],p[1]||"",m[1]);}
   else if(w&&w[0])add(w[0],w[1]||"",m[1],w[2]); });
  (m[9]||[]).forEach(function(c){ (c[4]||[]).forEach(function(w){ if(w&&w[0])add(w[0],w[1]||"",m[1],w[2]); }); });
 });
 return out;
}
function renderDict(){
 var items=dictItems(), careers=[];
 items.forEach(function(x){if(careers.indexOf(x.career)<0)careers.push(x.career);});
 var q=dictQ.trim().toLowerCase();
 var list=items.filter(function(x){return (dictCareer==="all"||x.career===dictCareer)&&
   (!q||x.de.toLowerCase().indexOf(q)>=0||x.fa.indexOf(dictQ.trim())>=0);});
 var shown=list.slice(0,120);
 body.innerHTML="<button class='back-btn' id='batchHome'>→ همه بخش‌ها</button>"+
 "<h3>دیکشنری تخصصی مشاغل</h3><p class='mini'>"+fa(items.length)+" واژه از همه مسیرهای شغلی اپ؛ جست‌وجو به آلمانی یا فارسی، فیلتر بر اساس شغل، شنیدن و ذخیره در جعبه مرور.</p>"+
 "<div class='row' style='display:flex;gap:8px;flex-wrap:wrap'><input id='dictSearch' type='search' placeholder='جست‌وجو: Zug یا قطار…' value='"+esc(dictQ)+"' style='flex:2;min-width:160px;padding:12px;border-radius:12px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink)'>"+
 "<select id='dictCareer' style='flex:1;min-width:140px;padding:12px;border-radius:12px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink)'><option value='all'>همه شغل‌ها</option>"+
 careers.map(function(c){return "<option"+(dictCareer===c?" selected":"")+">"+esc(c)+"</option>";}).join("")+"</select></div>"+
 "<p class='mini'>"+fa(list.length)+" نتیجه"+(list.length>shown.length?" — "+fa(shown.length)+" تای اول":"")+"</p>"+
 shown.map(function(x,i){return "<div class='phrase-card' style='padding:12px;margin:8px 0'><div dir='ltr' style='text-align:left;font-weight:900'>"+esc(x.de)+
  (x.plural&&x.plural!=="—"?" <small>("+esc(x.plural)+")</small>":"")+"</div><div>"+esc(x.fa)+" · <small>"+esc(x.career)+"</small></div>"+
  "<div class='row'><button class='chip' data-dspeak='"+i+"'>🔊 گوش کن</button>"+
  "<button class='chip' data-dsave='"+i+"'>"+(saved(x.de)?"✓ در مرور":"＋ ذخیره در مرور")+"</button></div></div>";}).join("")+
 "<p class='mini'>دیکشنری‌های بیرونی برای بررسی عمیق‌تر: <a href='https://www.duden.de/' target='_blank' rel='noopener'>Duden</a> · <a href='https://de.wiktionary.org/' target='_blank' rel='noopener'>Wiktionary</a> · <a href='https://de.langenscheidt.com/' target='_blank' rel='noopener'>Langenscheidt</a> · <a href='https://dic.b-amooz.com/de/dictionary' target='_blank' rel='noopener'>بیاموز</a></p>";
 document.getElementById("batchHome").onclick=function(){cur=null;render();};
 var inp=document.getElementById("dictSearch");
 inp.oninput=function(){dictQ=inp.value;var pos=inp.selectionStart;renderDict();
  var n=document.getElementById("dictSearch");n.focus();try{n.setSelectionRange(pos,pos);}catch(e){}};
 document.getElementById("dictCareer").onchange=function(){dictCareer=this.value;renderDict();};
 body.querySelectorAll("[data-dspeak]").forEach(function(b){b.onclick=function(){speakB(shown[+b.getAttribute("data-dspeak")].de);};});
 body.querySelectorAll("[data-dsave]").forEach(function(b){b.onclick=function(){var x=shown[+b.getAttribute("data-dsave")];saveW(x.de,x.fa);b.textContent="✓ در مرور";};});
}
function renderSection(sec){
 body.innerHTML="<button class='back-btn' id='batchHome'>→ همه بخش‌ها</button>"+
 "<h3>"+esc(sec.title)+" <small>"+esc(sec.level)+"</small></h3><p>"+esc(sec.intro)+"</p>"+
 sec.cards.map(function(c,i){return "<div class='phrase-card' style='padding:14px;margin:10px 0'>"+
  "<div dir='ltr' style='text-align:left;font-weight:900;font-size:1.05rem'>"+esc(c[0])+"</div>"+
  "<div>"+esc(c[1])+"</div>"+(c[2]?"<p class='mini' style='white-space:pre-line'>"+esc(c[2])+"</p>":"")+
  (c[3]?"<div dir='ltr' style='text-align:left'>"+esc(c[3])+"</div><div class='mini'>"+esc(c[4]||"")+"</div>":"")+
  "<div class='row'><button class='chip' data-bspeak='"+i+"'>🔊 گوش کن</button>"+
  "<button class='chip' data-bslow='"+i+"'>🐢 آهسته</button>"+
  "<button class='chip' data-bsave='"+i+"'>"+(saved(c[0])?"✓ در مرور":"＋ ذخیره در مرور")+"</button></div></div>";}).join("")+
 "<h4>تمرین سریع</h4>"+sec.quiz.map(function(q,qi){
  return "<div class='phrase-card' style='padding:14px;margin:10px 0'><b>"+fa(qi+1)+". "+esc(q[0])+"</b>"+
  q[1].map(function(o,oi){return "<button class='chip' style='display:block;width:100%;text-align:right;margin:6px 0' data-bq='"+qi+"-"+oi+"'>"+esc(o)+"</button>";}).join("")+
  "<p class='mini' id='bfb-"+qi+"'></p></div>";}).join("");
 document.getElementById("batchHome").onclick=function(){cur=null;render();window.scrollTo({top:0,behavior:"instant"});};
 body.querySelectorAll("[data-bspeak]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-bspeak")];speakB(c[3]||c[0]);};});
 body.querySelectorAll("[data-bslow]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-bslow")];speakB(c[3]||c[0],true);};});
 body.querySelectorAll("[data-bsave]").forEach(function(b){b.onclick=function(){var c=sec.cards[+b.getAttribute("data-bsave")];saveW(c[0],c[1]);b.textContent="✓ در مرور";};});
 body.querySelectorAll("[data-bq]").forEach(function(b){b.onclick=function(){
  var p=b.getAttribute("data-bq").split("-"),q=sec.quiz[+p[0]],ok=+p[1]===q[2];
  document.getElementById("bfb-"+p[0]).textContent=(ok?"✅ درست! ":"❌ نه. ")+q[3];};});
}
function render(){
 if(cur==="dict"){renderDict();return;}
 if(cur){renderSection(cur);return;}
 body.innerHTML="<div class='hub-list'>"+
  "<button class='hub-item' id='dictHub'><b>دیکشنری تخصصی مشاغل</b><span>جست‌وجوی واژه همه شغل‌ها با شنیدن و ذخیره در مرور</span></button>"+
  SECTIONS.map(function(sec,i){return "<button class='hub-item' data-bsec='"+i+"'><b>"+esc(sec.title)+"</b><span>"+esc(sec.level)+" · "+fa(sec.cards.length)+" کارت · "+fa(sec.quiz.length)+" تمرین</span></button>";}).join("")+"</div>";
 document.getElementById("dictHub").onclick=function(){cur="dict";render();window.scrollTo({top:0,behavior:"instant"});};
 body.querySelectorAll("[data-bsec]").forEach(function(b){b.onclick=function(){cur=SECTIONS[+b.getAttribute("data-bsec")];render();window.scrollTo({top:0,behavior:"instant"});};});
}
function openBatch(){if(typeof showOnly==="function")showOnly("batchView");cur=null;render();window.scrollTo({top:0,behavior:"instant"});}
window.openBatch=openBatch;
var back=document.getElementById("batchBack");
if(back)back.onclick=function(){if("speechSynthesis" in window)speechSynthesis.cancel();showOnly("practiceView");};
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!document.getElementById("batchHub")){
 var b=document.createElement("button");b.className="hub-item";b.id="batchHub";b.type="button";
 b.innerHTML="<b>جعبه‌ابزار آلمانی واقعی</b><span>قانون جمله، اصطلاح، موقعیت کاری، مرجع گرامر و دیکشنری تخصصی مشاغل</span>";
 b.onclick=openBatch; hub.insertBefore(b,hub.firstChild);
}
})();
</script>
'''
js=js.replace("__DATA__",data)
s=s.replace("</body>",js+"\n</body>",1)
p.write_text(s)
print("sections data chars",len(data),"total",len(s))
