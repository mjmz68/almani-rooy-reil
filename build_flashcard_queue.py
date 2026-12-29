#!/usr/bin/env python3
"""Flashcard queue fix (2026-12-30).

Bug: the flashcard deck was a circular list of ALL words; «بلدم» only
marked the word and advanced with modulo, so known words came back in the
same session and in every later session. «هنوز نه» only queued SRS typing
review and did not repeat inside the session.

Fix, main lesson/review deck + career-word deck:
- Session queue excludes known words whose long-term review is not due.
- «بلدم» removes the card from the session queue and schedules long-term
  SRS return (3/7/21/60 days by level); it does not come back today.
- «هنوز نه» moves the card to the end of the same session queue so it
  repeats in this session, and queues near SRS review.
- UI text explains what each button does; empty queue shows completion
  with a manual "review all again" option.
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).parent
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
orig = s
misses = []
def rep(old, new, cnt=1):
    global s
    if old not in s:
        misses.append(old[:100]); return
    s = s.replace(old, new, cnt)

# ---------- main deck: build queue excluding known-not-due ----------
rep("""function openLesson(i){
  state.lesson=i; state.reviewAll=false; state.role="all"; state.cardIndex=0;
  state.cardOrder = LESSONS[i].vocab.map(function(_,j){return j;});""",
"""function buildCardOrder(vocab){
  var now=Date.now();
  return vocab.map(function(v,j){return j;}).filter(function(j){
    var v=vocab[j];
    if(!state.known[v._id]) return true;
    var r=state.srs[v._id];
    return !!(r && r.due<=now); /* known words return only when long-term review is due */
  });
}
function openLesson(i){
  state.lesson=i; state.reviewAll=false; state.role="all"; state.cardIndex=0;
  state.cardOrder = buildCardOrder(LESSONS[i].vocab);""")

rep("""  state.reviewAll=true; state.cardIndex=0;
  var all=currentVocab();
  state.cardOrder = all.map(function(_,j){return j;});""",
"""  state.reviewAll=true; state.cardIndex=0;
  var all=currentVocab();
  state.cardOrder = buildCardOrder(all);""")

rep('''  $("lessonIntro").textContent = faNum(all.length)+" واژه از هر "+faNum(LESSONS.length)+" درس A1 و A2؛ کارت را بزن تا معنی‌اش را ببینی.";''',
'''  $("lessonIntro").textContent = faNum(state.cardOrder.length)+" واژه برای مرور مانده از "+faNum(all.length)+" واژهٔ هر "+faNum(LESSONS.length)+" درس A1 و A2؛ واژه‌های بلد تا موعد مرور بلندمدت نمی‌آیند.";''')

# ---------- main deck: render + handlers ----------
rep("""function currentCard(){
  var vocab=currentVocab();
  return vocab[state.cardOrder[state.cardIndex]];
}""",
"""function currentCard(){
  var vocab=currentVocab();
  if(!state.cardOrder.length) return null;
  if(state.cardIndex>=state.cardOrder.length) state.cardIndex=0;
  return vocab[state.cardOrder[state.cardIndex]];
}""")

rep("""function renderCard(){
  var vocab=currentVocab(), v=currentCard();
  var card=$("flashCard"); card.classList.remove("flipped");""",
"""function renderCard(){
  var vocab=currentVocab(), v=currentCard();
  var card=$("flashCard"); card.classList.remove("flipped");
  var empty=!v;
  ["prevCard","nextCard","speakCard","knowBtn","notYetBtn"].forEach(function(id){ $(id).disabled=empty; });
  $("shuffleBtn").textContent = empty ? "مرور همه از اول" : "بر بزن";
  if(empty){
    $("cardFront").innerHTML =
      '<span class="word">همهٔ واژه‌های این دور را بلدی ✓</span>'+
      '<span class="hint">واژه‌های «بلدم» در مرور بلندمدت برمی‌گردند، نه همین امروز.</span>';
    $("cardBack").innerHTML =
      '<span class="meaning">آفرین ✓</span>'+
      '<span class="hint">اگر خواستی، با «مرور همه از اول» دوباره همه را ببین.</span>';
    $("cardCount").textContent = "۰ کارت مانده";
    $("knownNote").textContent = "";
    return;
  }""")

rep('''  $("cardCount").textContent = faNum(state.cardIndex+1)+" از "+faNum(vocab.length);
  $("knownNote").textContent = state.known[v._id] ? "✓ این واژه را بلدی" : "";''',
'''  $("cardCount").textContent = faNum(state.cardIndex+1)+" از "+faNum(state.cardOrder.length)+" کارت مانده در این دور";
  $("knownNote").textContent = "«بلدم» از این دور بیرون می‌رود و در مرور بلندمدت برمی‌گردد؛ «هنوز نه» همین دور دوباره می‌آید.";''')

rep("""$("nextCard").addEventListener("click",function(){
  state.cardIndex=(state.cardIndex+1)%state.cardOrder.length; renderCard();
});
$("prevCard").addEventListener("click",function(){
  state.cardIndex=(state.cardIndex-1+state.cardOrder.length)%state.cardOrder.length; renderCard();
});
$("speakCard").addEventListener("click",function(){
  var v=currentCard(); speak(v[0]+" "+v[1]+". "+v[4]);
});
$("knowBtn").addEventListener("click",function(){
  state.known[currentCard()._id]=true; saveProgress(); updateProgress();
  state.cardIndex=(state.cardIndex+1)%state.cardOrder.length; renderCard();
});
$("notYetBtn").addEventListener("click",function(){
  delete state.known[currentCard()._id]; queueMistake(currentCard()); saveProgress(); updateProgress();
  state.cardIndex=(state.cardIndex+1)%state.cardOrder.length; renderCard();
});
$("shuffleBtn").addEventListener("click",function(){""",
"""$("nextCard").addEventListener("click",function(){
  if(!state.cardOrder.length) return;
  state.cardIndex=(state.cardIndex+1)%state.cardOrder.length; renderCard();
});
$("prevCard").addEventListener("click",function(){
  if(!state.cardOrder.length) return;
  state.cardIndex=(state.cardIndex-1+state.cardOrder.length)%state.cardOrder.length; renderCard();
});
$("speakCard").addEventListener("click",function(){
  var v=currentCard(); if(v) speak(v[0]+" "+v[1]+". "+v[4]);
});
$("knowBtn").addEventListener("click",function(){
  var v=currentCard(); if(!v) return;
  state.known[v._id]=true;
  var r=state.srs[v._id]||{level:0,wrong:0};
  var days=[3,7,21,60][Math.min(r.level||0,3)];
  r.level=Math.min((r.level||0)+1,4);
  r.due=Math.max(r.due||0, Date.now()+days*86400000);
  state.srs[v._id]=r;
  state.cardOrder.splice(state.cardIndex,1); /* out of this session */
  if(state.cardIndex>=state.cardOrder.length) state.cardIndex=0;
  saveProgress(); updateProgress(); renderSrsStatus(); renderCard();
});
$("notYetBtn").addEventListener("click",function(){
  var v=currentCard(); if(!v) return;
  delete state.known[v._id]; queueMistake(v);
  var cur=state.cardOrder.splice(state.cardIndex,1)[0];
  state.cardOrder.push(cur); /* repeats later in this same session */
  if(state.cardIndex>=state.cardOrder.length-1 && state.cardOrder.length>1) state.cardIndex=0;
  saveProgress(); updateProgress(); renderCard();
});
$("shuffleBtn").addEventListener("click",function(){
  if(!state.cardOrder.length){
    state.cardOrder=currentVocab().map(function(_,j){return j;});
    state.cardIndex=0; renderCard(); return;
  }""")

# ---------- career-word deck ----------
rep("var items=raw.map(cwNorm), filter=\"all\", mode=\"flash\", query=\"\", idx=0, flipped=false;",
    "var items=raw.map(cwNorm), filter=\"all\", mode=\"flash\", query=\"\", idx=0, flipped=false, queue=null;")

rep("""    function mark(it,val){ var st=cwStore(); st[key(it)]=val; cwSave(st); }""",
"""    function mark(it,val){ var st=cwStore(); st[key(it)]=val;
      if(val===1) st[key(it)+"|due"]=Date.now()+7*86400000; else delete st[key(it)+"|due"];
      cwSave(st); }
    function flashVisible(){ var st=cwStore(), now=Date.now();
      return visible().filter(function(it){
        if(filter==="known") return true;
        if(st[key(it)]!==1) return true;
        var due=st[key(it)+"|due"];
        return !!(due && due<=now); /* known returns only at long-term due date */
      }); }""")

rep("""      if(idx>=vis.length)idx=0; var it=vis[idx], a=cwArt(it.de);""",
"""      if(!queue) queue=flashVisible();
      if(!queue.length){
        body.innerHTML="<div class='cw-empty'>همهٔ واژه‌های این دور را بلدی ✓<br>واژه‌های «بلدم» بعد از یک هفته برای مرور بلندمدت برمی‌گردند؛ «هنوز نه» همین دور دوباره می‌آید.</div>"+
        "<div class='cw-actions'><button class='cw-know' data-cw-restart>مرور همه از اول</button></div>";
        body.querySelector("[data-cw-restart]").onclick=function(){queue=visible();idx=0;flipped=false;render();};
        return;
      }
      if(idx>=queue.length)idx=0; var it=queue[idx], a=cwArt(it.de);""")

rep("""      "<div class='cw-nav'><button data-cw-prev>→ قبلی</button><span class='mini'>"+faNum(idx+1)+" از "+faNum(vis.length)+"</span><button data-cw-speak-one>▶ تلفظ</button><button data-cw-shuffle>بر بزن</button><button data-cw-next>بعدی ←</button></div>";""",
"""      "<div class='mini' style='text-align:center;margin-top:6px'>«بلدم» از این دور بیرون می‌رود و یک هفته بعد برمی‌گردد؛ «هنوز نه» همین دور دوباره می‌آید.</div>"+
      "<div class='cw-nav'><button data-cw-prev>→ قبلی</button><span class='mini'>"+faNum(idx+1)+" از "+faNum(queue.length)+" کارت مانده</span><button data-cw-speak-one>▶ تلفظ</button><button data-cw-shuffle>بر بزن</button><button data-cw-next>بعدی ←</button></div>";""")

rep("""      body.querySelector("[data-cw-yes]").onclick=function(){mark(it,1);idx=(idx+1)%vis.length;flipped=false;render();};
      body.querySelector("[data-cw-no]").onclick=function(){mark(it,-1);idx=(idx+1)%vis.length;flipped=false;render();};
      body.querySelector("[data-cw-prev]").onclick=function(){idx=(idx-1+vis.length)%vis.length;flipped=false;render();};
      body.querySelector("[data-cw-next]").onclick=function(){idx=(idx+1)%vis.length;flipped=false;render();};
      body.querySelector("[data-cw-shuffle]").onclick=function(){idx=Math.floor(Math.random()*vis.length);flipped=false;render();};""",
"""      body.querySelector("[data-cw-yes]").onclick=function(){mark(it,1);queue.splice(idx,1);if(idx>=queue.length)idx=0;flipped=false;render();};
      body.querySelector("[data-cw-no]").onclick=function(){mark(it,-1);var cur=queue.splice(idx,1)[0];queue.push(cur);if(idx>=queue.length-1&&queue.length>1)idx=0;flipped=false;render();};
      body.querySelector("[data-cw-prev]").onclick=function(){idx=(idx-1+queue.length)%queue.length;flipped=false;render();};
      body.querySelector("[data-cw-next]").onclick=function(){idx=(idx+1)%queue.length;flipped=false;render();};
      body.querySelector("[data-cw-shuffle]").onclick=function(){for(var i=queue.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=queue[i];queue[i]=queue[j];queue[j]=t;}idx=0;flipped=false;render();};""")

# reset session queue when filter/query/mode changes
rep("search.oninput=function(){query=search.value.trim().toLowerCase();idx=0;flipped=false;render();};",
    "search.oninput=function(){query=search.value.trim().toLowerCase();idx=0;queue=null;flipped=false;render();};")
rep('filter=b.getAttribute("data-cw-filter");root.querySelectorAll("[data-cw-filter]").forEach(function(x){x.classList.toggle("active",x===b);});idx=0;flipped=false;render();',
    'filter=b.getAttribute("data-cw-filter");root.querySelectorAll("[data-cw-filter]").forEach(function(x){x.classList.toggle("active",x===b);});idx=0;queue=null;flipped=false;render();')
rep('mode=b.getAttribute("data-cw-mode");root.querySelectorAll("[data-cw-mode]").forEach(function(x){x.classList.toggle("active",x===b);});idx=0;flipped=false;render();',
    'mode=b.getAttribute("data-cw-mode");root.querySelectorAll("[data-cw-mode]").forEach(function(x){x.classList.toggle("active",x===b);});idx=0;queue=null;flipped=false;render();')

# grid toggle: marking known in grid also schedules due (mark() already does);
# unmarking sets -1 so it returns to flash queue next session. OK.

if misses:
    print("MISSES:")
    for m in misses: print(" -", m)
    sys.exit(1)
if s == orig:
    print("NO CHANGE"); sys.exit(1)
idx.write_text(s, encoding="utf-8")
print("patched ok, delta bytes:", len(s.encode())-len(orig.encode()))
