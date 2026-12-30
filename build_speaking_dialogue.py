#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Interactive speaking dialogue for the German app (original content)."""
import pathlib
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "speaking-dialogue-v1" in s:
    print("already applied"); raise SystemExit

CSS = """
<style>
/* speaking-dialogue-v1 */
.sd-card{background:var(--surface);border:1px solid var(--line);border-radius:24px;padding:18px;margin:14px 0;box-shadow:0 10px 28px rgba(13,33,56,.07);max-width:100%;box-sizing:border-box}
.sd-head{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.sd-head h3{margin:0;font-size:1.15rem}
.sd-scenes{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}
.sd-scene{border:1px solid var(--line);background:var(--surface);color:var(--text);border-radius:999px;padding:8px 14px;font-weight:800;cursor:pointer;font-family:inherit}
.sd-scene.on{background:var(--navy,#0d2138);color:#fff;border-color:transparent}
.sd-bar{height:10px;border-radius:999px;background:var(--line);overflow:hidden;margin:10px 0 14px}
.sd-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#0e7490,#f5a623);border-radius:999px;transition:width .35s}
.sd-chat{display:flex;flex-direction:column;gap:10px;margin:8px 0}
.sd-bubble{max-width:88%;padding:12px 14px;border-radius:18px;line-height:1.9;box-sizing:border-box;overflow-wrap:break-word}
.sd-partner{align-self:flex-start;background:var(--surface-2,#eef4f6);border:1px solid var(--line);border-bottom-right-radius:6px}
.sd-user{align-self:flex-end;background:#0d2138;color:#fff;border-bottom-left-radius:6px}
.sd-who{font-size:.78rem;font-weight:900;opacity:.75;margin-bottom:2px}
.sd-de{font-weight:800;direction:ltr;text-align:left}
.sd-fa{font-size:.92rem;opacity:.85}
.sd-opts{display:flex;flex-direction:column;gap:9px;margin-top:12px}
.sd-opt{text-align:left;direction:ltr;border:2px solid var(--line);background:var(--surface);color:var(--text);border-radius:16px;padding:13px 15px;font-weight:800;cursor:pointer;font-family:inherit;font-size:1rem}
.sd-opt.correct{border-color:#16a34a;background:rgba(22,163,74,.12)}
.sd-opt.wrong{border-color:#e11d48;background:rgba(225,29,72,.10)}
.sd-opt:disabled{opacity:.85;cursor:default}
.sd-note{margin-top:12px;border-radius:14px;padding:11px 14px;line-height:1.9;font-weight:700;display:none}
.sd-note.show{display:block}
.sd-note.ok{background:rgba(22,163,74,.13)}
.sd-note.bad{background:rgba(225,29,72,.10)}
.sd-actions{display:flex;gap:9px;flex-wrap:wrap;margin-top:14px}
.sd-actions button{font-family:inherit}
.sd-audio audio{width:100%;margin-top:10px}
@media(max-width:520px){.sd-card{padding:15px}.sd-bubble{max-width:94%}}
</style>
"""

HTML = """
<!-- speaking-dialogue-v1 -->
<section class="sd-card" id="sdCard" aria-label="گفت‌وگوی تعاملی">
<div class="sd-head"><h3>گفت‌وگوی زنده</h3><span class="mini" id="sdMeta"></span></div>
<p class="mini" style="line-height:1.9">طرف مقابل یک جمله می‌گوید؛ اول گوش کن، بعد جواب درست را انتخاب کن، بعد همان جواب را بلند بگو و صدایت را ضبط کن. هر صحنه چهار نوبت دارد.</p>
<div class="sd-scenes" id="sdScenes"></div>
<div class="sd-bar" aria-hidden="true"><i id="sdBarFill"></i></div>
<div class="sd-chat" id="sdChat"></div>
<div class="sd-actions">
<button class="ctl" id="sdListen" type="button">شنیدن جمله طرف مقابل</button>
<button class="ctl" id="sdFaToggle" type="button">ترجمه فارسی</button>
</div>
<div class="sd-opts" id="sdOpts"></div>
<div class="sd-note" id="sdNote" role="status"></div>
<div class="sd-actions" id="sdSayRow" style="display:none">
<button class="btn btn-amber" id="sdRecord" type="button">حالا بلند بگو و ضبط کن</button>
<button class="ctl" id="sdStop" type="button" disabled>پایان ضبط</button>
<button class="ctl" id="sdSaid" type="button">بدون ضبط گفتم</button>
</div>
<div class="sd-audio" id="sdAudio"></div>
<div class="sd-actions">
<button class="btn btn-amber" id="sdNext" type="button" style="display:none">نوبت بعدی</button>
<button class="ctl" id="sdRestart" type="button">از اول این صحنه</button>
</div>
</section>
<!-- /speaking-dialogue-v1 -->
"""

JS = """
<script>
/* speaking-dialogue-v1: interactive staged dialogue, original content */
(function(){
"use strict";
function $(id){return document.getElementById(id);}
if(!$("sdCard"))return;
var SCENES=[
{title:"زبان‌ها",level:"A1",turns:[
{partner:"Hallo! Sprichst du Persisch?",fa:"سلام! فارسی حرف می‌زنی؟",opts:[["Ich spreche Persisch.",1,"درست است. با ich واکه e می‌ماند: ich spreche؛ با du واکه i می‌شود: du sprichst."],["Ich sprichst Persisch.",0,"sprichst فقط با du می‌آید. با ich بگو: ich spreche."],["Du spreche Persisch.",0,"با du پایان st می‌آید و واکه i می‌شود: du sprichst."]]},
{partner:"Und welche Sprache lernst du?",fa:"و چه زبانی یاد می‌گیری؟",opts:[["Ich lerne Deutsch.",1,"درست است. lerne با ich و lernst با du."],["Ich lernst Deutsch.",0,"lernst شکل du است؛ با ich بگو lerne."],["Ich lernen Deutsch.",0,"lernen مصدر است؛ در جمله با ich می‌شود lerne."]]},
{partner:"Lernst du jeden Tag?",fa:"هر روز یاد می‌گیری؟",opts:[["Ja, ich lerne jeden Tag ein bisschen.",1,"آفرین؛ جواب کامل و طبیعی است."],["Ja, ich lernst jeden Tag.",0,"با ich شکل lerne درست است، نه lernst."],["Ja, jeden Tag ich lerne.",0,"ترتیب درست: ich lerne jeden Tag؛ فعل در جای دوم می‌نشیند."]]},
{partner:"Sprichst du auch Englisch?",fa:"انگلیسی هم حرف می‌زنی؟",opts:[["Ein bisschen, aber ich übe noch.",1,"عالی؛ هم جواب دادی، هم صادقانه گفتی هنوز تمرین می‌کنی."],["Ein bisschen, aber ich übst noch.",0,"übst شکل du است؛ با ich بگو übe."],["Ja, ich spreche Englisch sehr gut und perfekt.",0,"از نظر گرامر درست است، ولی در این صحنه جواب فروتنانه و واقعی بهتر است."]]}
]},
{title:"محل کار",level:"A1",turns:[
{partner:"Guten Morgen! Arbeitest du heute?",fa:"صبح بخیر! امروز کار می‌کنی؟",opts:[["Ja, ich arbeite heute.",1,"درست است؛ arbeite با ich و arbeitest با du."],["Ja, ich arbeitest heute.",0,"arbeitest شکل du است؛ با ich بگو arbeite."],["Ja, ich arbeiten heute.",0,"arbeiten مصدر است؛ با ich می‌شود arbeite."]]},
{partner:"Hast du Zeit für einen Kaffee?",fa:"برای یک قهوه وقت داری؟",opts:[["Gern, aber erst nach der Arbeit.",1,"طبیعی و مؤدبانه است؛ اول کار، بعد قهوه."],["Gern, aber ich hast keine Zeit.",0,"hast شکل du است؛ با ich بگو habe."],["Ja, ich habe Zeit für ein Kaffee.",0,"Kaffee مذکر است: für einen Kaffee."]]},
{partner:"Wann fängt deine Schicht an?",fa:"شیفتت کی شروع می‌شود؟",opts:[["Meine Schicht fängt um sechs an.",1,"درست است؛ an در پایان جمله می‌نشیند."],["Meine Schicht anfängt um sechs.",0,"فعل جداشدنی anfangen در جمله ساده جدا می‌شود: fängt ... an."],["Um sechs meine Schicht fängt an.",0,"وقتی جمله با زمان شروع می‌شود، فعل باز هم جای دوم است: Um sechs fängt meine Schicht an."]]},
{partner:"Viel Erfolg heute!",fa:"امروز موفق باشی!",opts:[["Danke, dir auch einen guten Tag!",1,"پاسخ گرم و درست است."],["Danke, du auch einen guten Tag!",0,"بعد از Danke برای آرزوی متقابل بگو: dir auch."],["Ja, Erfolg ist gut.",0,"جواب این آرزو تشکر است: Danke, dir auch!"]]}
]},
{title:"مسیر و ایستگاه",level:"A2",turns:[
{partner:"Entschuldigung, wo ist der Bahnhof?",fa:"ببخشید، ایستگاه قطار کجاست؟",opts:[["Der Bahnhof ist geradeaus, dann links.",1,"کوتاه، روشن و درست است."],["Der Bahnhof sind geradeaus.",0,"Bahnhof مفرد است؛ فعل ist می‌آید، نه sind."],["Bahnhof ist der geradeaus.",0,"ترتیب درست: Der Bahnhof ist geradeaus."]]},
{partner:"Ist es weit von hier?",fa:"از اینجا دور است؟",opts:[["Nein, nur fünf Minuten zu Fuß.",1,"دقیق و طبیعی است."],["Nein, nur fünf Minuten mit Fuß.",0,"ترکیب ثابت zu Fuß یعنی پیاده."],["Nein, es ist weit nicht.",0,"nicht قبل از صفت می‌نشیند: Es ist nicht weit."]]},
{partner:"Fährt der Zug heute pünktlich?",fa:"قطار امروز سر وقت حرکت می‌کند؟",opts:[["Ja, heute fährt er pünktlich.",1,"درست است؛ fährt شکل سوم شخص fahren است."],["Ja, heute fahrt er pünktlich.",0,"fahren با er واکه عوض می‌کند: er fährt."],["Ja, er fahren heute pünktlich.",0,"با er شکل fährt درست است."]]},
{partner:"Vielen Dank für deine Hilfe!",fa:"برای کمکت خیلی ممنون!",opts:[["Gern geschehen. Gute Fahrt!",1,"پایان مؤدبانه و کامل است."],["Gern geschehen. Gute Fahrt du!",0,"du اضافه است؛ فقط بگو Gute Fahrt!"],["Bitte, ich helfe gern dich.",0,"helfen با داتیو می‌آید: ich helfe dir."]]}
]}
];
var scene=0,turn=0,score=0,answered=false,showFa=false,rec=null,chunks=[],stream=null;
function faNum(n){return String(n).replace(/\\d/g,function(d){return "۰۱۲۳۴۵۶۷۸۹"[d];});}
function esc(t){return String(t).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function renderScenes(){
 $("sdScenes").innerHTML=SCENES.map(function(sc,i){
  return '<button type="button" class="sd-scene'+(i===scene?" on":"")+'" data-sd-scene="'+i+'">'+esc(sc.title)+' · <span dir="ltr">'+sc.level+'</span></button>';
 }).join("");
 Array.prototype.forEach.call(document.querySelectorAll("[data-sd-scene]"),function(b){
  b.onclick=function(){scene=+b.getAttribute("data-sd-scene");start();};
 });
}
function bubble(who,text,faText){
 var d=document.createElement("div");
 d.className="sd-bubble "+(who==="partner"?"sd-partner":"sd-user");
 d.innerHTML='<div class="sd-who">'+(who==="partner"?"طرف مقابل":"تو")+'</div><div class="sd-de">'+esc(text)+'</div>'+(faText?'<div class="sd-fa" '+(showFa?"":"style=\\"display:none\\"")+'>'+esc(faText)+'</div>':"");
 return d;
}
function cur(){return SCENES[scene].turns[turn];}
function render(){
 renderScenes();
 var sc=SCENES[scene];
 $("sdMeta").textContent="صحنه "+esc(sc.title)+" · نوبت "+faNum(Math.min(turn+1,sc.turns.length))+" از "+faNum(sc.turns.length)+" · امتیاز "+faNum(score);
 $("sdBarFill").style.width=Math.round(turn*100/sc.turns.length)+"%";
 var chat=$("sdChat");chat.innerHTML="";
 for(var i=0;i<turn;i++){
  chat.appendChild(bubble("partner",sc.turns[i].partner,sc.turns[i].fa));
  var right=sc.turns[i].opts.filter(function(o){return o[1];})[0];
  chat.appendChild(bubble("user",right[0],""));
 }
 if(turn<sc.turns.length)chat.appendChild(bubble("partner",cur().partner,cur().fa));
 $("sdOpts").innerHTML="";
 $("sdNote").className="sd-note";$("sdNote").textContent="";
 $("sdSayRow").style.display="none";$("sdNext").style.display="none";$("sdAudio").innerHTML="";
 answered=false;
 if(turn>=sc.turns.length){finish();return;}
 var order=cur().opts.map(function(o,i){return i;});
 var rot=(scene*2+turn)%order.length;
 order=order.slice(rot).concat(order.slice(0,rot));
 order.forEach(function(idx){var o=cur().opts[idx];
  var b=document.createElement("button");b.type="button";b.className="sd-opt";b.setAttribute("data-sd-opt",idx);b.textContent=o[0];
  b.onclick=function(){choose(idx,b);};
  $("sdOpts").appendChild(b);
 });
}
function choose(idx,btn){
 if(answered)return;answered=true;
 var o=cur().opts[idx];
 Array.prototype.forEach.call($("sdOpts").children,function(b){
  b.disabled=true;
  var oi=+b.getAttribute("data-sd-opt");
  if(cur().opts[oi][1])b.classList.add("correct");
  else if(oi===idx)b.classList.add("wrong");
 });
 if(o[1])score++;
 var note=$("sdNote");note.className="sd-note show "+(o[1]?"ok":"bad");
 note.textContent=(o[1]?"درست گفتی. ":"نه، این یکی نیست. ")+o[2]+" حالا جواب درست را بلند بگو.";
 $("sdSayRow").style.display="flex";
 $("sdNext").style.display="inline-block";
 $("sdNext").textContent=turn===SCENES[scene].turns.length-1?"پایان صحنه":"نوبت بعدی";
}
function finish(){
 $("sdBarFill").style.width="100%";
 var sc=SCENES[scene];
 var note=$("sdNote");note.className="sd-note show ok";
 note.textContent="صحنه «"+sc.title+"» تمام شد. امتیاز تو: "+faNum(score)+" از "+faNum(sc.turns.length)+". "+
  (score===sc.turns.length?"همه جواب‌ها درست بود؛ صحنه بعدی را انتخاب کن.":"یک بار دیگر همین صحنه را بلند تمرین کن تا جواب‌ها خودکار شوند.");
 $("sdListen").disabled=true;
 try{
  var key="sd-done|"+sc.title+"|"+new Date().toISOString().slice(0,10);
  if(score>=3&&typeof awardXp==="function")awardXp(key,10);
 }catch(e){}
}
function start(){turn=0;score=0;$("sdListen").disabled=false;render();}
$("sdListen").onclick=function(){if(turn<SCENES[scene].turns.length&&typeof speak==="function")speak(cur().partner);};
$("sdFaToggle").onclick=function(){showFa=!showFa;renderKeep();};
function renderKeep(){
 Array.prototype.forEach.call(document.querySelectorAll(".sd-fa"),function(el){el.style.display=showFa?"":"none";});
}
$("sdNext").onclick=function(){turn++;render();};
$("sdRestart").onclick=start;
$("sdSaid").onclick=function(){
 var note=$("sdNote");note.className="sd-note show ok";
 note.textContent="ثبت شد. اگر توانستی، یک بار هم با ضبط بگو تا صدای خودت را بشنوی.";
};
function target(){var r=cur().opts.filter(function(o){return o[1];})[0];return r?r[0]:"";}
function checkTranscript(t){
 var want=target().toLowerCase().replace(/[^a-zäöüß ]/g," ").split(/\\s+/).filter(Boolean);
 var got=String(t||"").toLowerCase().replace(/[^a-zäöüß ]/g," ").split(/\\s+/).filter(Boolean);
 var hit=want.filter(function(w){return got.indexOf(w)>=0;}).length;
 var pct=Math.round(hit*100/Math.max(1,want.length));
 var note=$("sdNote");note.className="sd-note show "+(pct>=60?"ok":"bad");
 note.textContent="شنیده شد: "+t+" · پوشش واژه‌های جواب: "+faNum(pct)+" درصد. "+
  (pct>=60?"خوب است؛ حالا به نوبت بعدی برو.":"آرام‌تر و تکه‌تکه دوباره بگو.");
}
function startRecog(){
 var SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR)return;
 try{var r=new SR();r.lang="de-DE";r.interimResults=false;
  r.onresult=function(e){checkTranscript(e.results[0][0].transcript);};
  r.onerror=function(){};r.start();}catch(e){}
}
$("sdRecord").onclick=function(){
 var note=$("sdNote");
 if(!navigator.mediaDevices||!window.MediaRecorder){
  note.className="sd-note show bad";
  note.textContent="این مرورگر ضبط صدا ندارد؛ جواب را بلند بگو و «بدون ضبط گفتم» را بزن.";
  startRecog();return;
 }
 navigator.mediaDevices.getUserMedia({audio:true}).then(function(st){
  stream=st;chunks=[];rec=new MediaRecorder(st);
  rec.ondataavailable=function(e){if(e.data.size)chunks.push(e.data);};
  rec.onstop=function(){
   var blob=new Blob(chunks,{type:rec.mimeType||"audio/webm"});
   $("sdAudio").innerHTML="<audio controls src='"+URL.createObjectURL(blob)+"'></audio><p class='mini'>صدای خودت را گوش کن؛ ضبط فقط در حافظه همین صفحه می‌ماند.</p>";
   if(stream)stream.getTracks().forEach(function(x){x.stop();});
   $("sdRecord").disabled=false;$("sdStop").disabled=true;
  };
  rec.start();$("sdRecord").disabled=true;$("sdStop").disabled=false;
  note.className="sd-note show ok";note.textContent="در حال ضبط… جواب درست را بلند و آرام بگو: "+target();
  startRecog();
 }).catch(function(){
  note.className="sd-note show bad";
  note.textContent="اجازه میکروفن داده نشد؛ جواب را بلند بگو و «بدون ضبط گفتم» را بزن.";
 });
};
$("sdStop").onclick=function(){if(rec&&rec.state!=="inactive")rec.stop();};
start();
window.__sdOpen=function(){start();};
})();
</script>
"""

# insert HTML at top of speaking view, before existing card
anchor = '<section class="p0-card" aria-label="تمرین گفتاری">'
assert anchor in s
s = s.replace(anchor, HTML + anchor, 1)
s = s.replace("</body>", CSS + JS + "\n</body>", 1)
p.write_text(s, encoding="utf-8")
print("applied", len(s))
