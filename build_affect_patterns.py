#!/usr/bin/env python3
# AffectUI patterns (MIT) adapted as original code: empty state, thinking pill,
# change summary, decision inbox, gentle motion with reduced-motion respect.
import pathlib
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
assert "affect-patterns-v1" not in s

CSS = """
/* affect-patterns-v1 */
.af-empty{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;
  border:1.5px dashed var(--line);border-radius:var(--radius);background:var(--surface2);
  padding:22px 18px;margin:12px 0;color:var(--muted);line-height:1.9}
.af-empty .af-ico{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;
  background:var(--chip);color:var(--teal);font-size:1.35rem;font-weight:900}
.af-empty b{color:var(--ink);font-size:1.02rem}
.af-empty p{margin:0;font-size:.92rem}
.af-think{display:inline-flex;align-items:center;gap:8px;background:var(--chip);color:var(--ink);
  border:1px solid var(--line);border-radius:99px;padding:7px 16px;font-weight:800;font-size:.92rem}
.af-think i{width:8px;height:8px;border-radius:50%;background:var(--teal);
  animation:afPulse 1s ease-in-out infinite}
.af-think i:nth-child(2){animation-delay:.15s;background:var(--amber)}
.af-think i:nth-child(3){animation-delay:.3s}
@keyframes afPulse{0%,100%{transform:scale(.7);opacity:.45}50%{transform:scale(1.25);opacity:1}}
.af-card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
  box-shadow:var(--shadow);padding:16px 18px;margin:0 0 18px}
.af-card h3{margin:0 0 6px;font-size:1.05rem}
.af-card .af-sub{margin:0 0 12px;color:var(--muted);font-size:.92rem;line-height:1.9}
.af-changes{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.af-changes li{display:flex;gap:10px;align-items:flex-start;line-height:1.85;font-size:.95rem}
.af-changes .af-dot{flex:0 0 auto;width:9px;height:9px;border-radius:50%;margin-top:9px;background:var(--amber)}
.af-changes li:nth-child(2) .af-dot{background:var(--teal)}
.af-changes li:nth-child(3) .af-dot{background:var(--navy2)}
.af-changes li:nth-child(4) .af-dot{background:var(--green)}
.af-decide{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.af-choice{border:1.5px solid var(--line);background:var(--surface2);color:var(--ink);
  border-radius:14px;padding:14px 12px;font:inherit;font-weight:900;cursor:pointer;line-height:1.7;
  transition:transform .18s ease,border-color .18s ease,background .18s ease}
.af-choice small{display:block;font-weight:600;color:var(--muted);font-size:.82rem}
.af-choice:hover{border-color:var(--teal);transform:translateY(-2px)}
.af-choice:active{transform:translateY(0) scale(.98)}
.af-done{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
.af-link{background:none;border:0;color:var(--teal);font:inherit;font-weight:900;cursor:pointer;padding:6px 2px}
.af-rise{animation:afRise .45s ease both}
@keyframes afRise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){
  .af-think i,.af-rise{animation:none}
  .af-choice{transition:none}
  .af-choice:hover{transform:none}
}
"""

# inject CSS before first </style>
s = s.replace("</style>", CSS + "\n</style>", 1)

# --- home cards: decision inbox + change summary after today plan ---
anchor = '<section class="today-card" id="todayPlanCard" aria-label="برنامه امروز من"><div id="todayPlanBody"></div></section>'
assert anchor in s
cards = anchor + """
<section class="af-card af-rise" id="afDecideCard" aria-label="تصمیم امروز">
  <h3>تصمیم امروز</h3>
  <p class="af-sub">امروز اول کدام؟ یک ضربه کافی است؛ بقیه برنامه سر جایش می‌ماند.</p>
  <div id="afDecideBody"></div>
</section>
<section class="af-card af-rise hidden" id="afChangesCard" aria-label="چه تازه است">
  <h3>چه تازه است؟</h3>
  <p class="af-sub">تغییرهای تازه اپ، کوتاه و بدون تبلیغ:</p>
  <ul class="af-changes">
    <li><span class="af-dot"></span><span><b>گفت‌وگوی زنده</b> در بخش گفتاری: سؤال، انتخاب جواب و بلند گفتن.</span></li>
    <li><span class="af-dot"></span><span><b>حساب و اشتراک یکی شدند</b> و زیر دکمه آدمک رفتند؛ صفحه اول خلوت‌تر شد.</span></li>
    <li><span class="af-dot"></span><span><b>دکمه مرور</b> جای اشتراک در نوار پایین نشست؛ مرور کار هر روز است.</span></li>
    <li><span class="af-dot"></span><span><b>فلش‌کارت درست شد:</b> «بلدم» از چرخه نزدیک بیرون می‌رود و فقط «هنوز نه» تکرار می‌شود.</span></li>
  </ul>
  <div class="af-done" style="margin-top:12px"><span class="mini">همین‌ها بود.</span>
  <button class="af-link" id="afChangesClose" type="button">فهمیدم، ببند</button></div>
</section>"""
s = s.replace(anchor, cards, 1)

# --- empty states ---
old_note = """'<p class="ps-mini">دفترچه هنوز خالی است. از کارت واژه ذخیره کن یا همین‌جا دستی اضافه کن.</p>'"""
new_note = """'<div class="af-empty"><span class="af-ico" aria-hidden="true">✎</span><b>دفترچه هنوز خالی است</b><p>از کارت واژه ذخیره کن یا همین پایین دستی اضافه کن؛ واژه‌های خودت اینجا جمع می‌شوند.</p></div>'"""
assert old_note in s
s = s.replace(old_note, new_note, 1)

old_srs = """  el.textContent = due ? faNum(due)+" واژه موعد مرور دارد؛ معنی را می‌بینی و آلمانی‌اش را تایپ می‌کنی."
    : total ? "امروز موعدی نداری؛ "+faNum(total)+" واژه در صف مرور آینده است."
    : "هنوز واژه‌ای در جعبه نیست؛ «هنوز نه» یا جواب غلط آرتیکل، واژه را اینجا می‌آورد.";"""
new_srs = """  if(!due && !total){
    el.innerHTML='<span class="af-empty" style="margin:0"><span class="af-ico" aria-hidden="true">↻</span><b>جعبه مرور هنوز خالی است</b><p>«هنوز نه» در فلش‌کارت یا جواب غلط آرتیکل، واژه را اینجا می‌آورد تا سر موعد برگردد.</p></span>';
    return;
  }
  el.textContent = due ? faNum(due)+" واژه موعد مرور دارد؛ معنی را می‌بینی و آلمانی‌اش را تایپ می‌کنی."
    : "امروز موعدی نداری؛ "+faNum(total)+" واژه در صف مرور آینده است.";"""
assert old_srs in s
s = s.replace(old_srs, new_srs, 1)

old_done = """box.innerHTML='<p class="mini">مرور تمام شد ✓ واژه‌های درست در ۱، ۳، ۷ و ۲۱ روز آینده برمی‌گردند.</p>';"""
new_done = """box.innerHTML='<div class="af-empty"><span class="af-ico" aria-hidden="true">✓</span><b>مرور تمام شد</b><p>واژه‌های درست در ۱، ۳، ۷ و ۲۱ روز آینده برمی‌گردند؛ امروز کار دیگری با این جعبه نداری.</p></div>';"""
assert old_done in s
s = s.replace(old_done, new_done, 1)

# --- thinking pill: writing feedback ---
old_w = """$("writingAnalyze").addEventListener("click",function(){ var fb=$("writingFeedback"); fb.className="feedback show ok"; fb.textContent=analyzeWriting($("writingText").value); });"""
new_w = """$("writingAnalyze").addEventListener("click",function(){ var fb=$("writingFeedback"); var txt=$("writingText").value;
  fb.className="feedback show"; fb.innerHTML='<span class="af-think" role="status"><i></i><i></i><i></i>دارم متن را بررسی می‌کنم…</span>';
  setTimeout(function(){ fb.className="feedback show ok"; fb.textContent=analyzeWriting(txt); },650); });"""
assert old_w in s
s = s.replace(old_w, new_w, 1)

# --- thinking pill: speaking feedback ---
old_sp = 'if($("p0SpeakCheck"))$("p0SpeakCheck").onclick=checkSpeaking;'
new_sp = """if($("p0SpeakCheck"))$("p0SpeakCheck").onclick=function(){ var fb=$("p0SpeakFeedback");
  if(fb){ fb.className="feedback show"; fb.innerHTML='<span class="af-think" role="status"><i></i><i></i><i></i>دارم گفته‌ات را بررسی می‌کنم…</span>'; }
  setTimeout(checkSpeaking,650); };"""
assert old_sp in s
s = s.replace(old_sp, new_sp, 1)

# --- decision inbox + change summary logic before </body> ---
JS = """
<script>
/* affect-patterns-v1 logic */
(function(){
  function today(){ var d=new Date(); return d.getFullYear()+"-"+(d.getMonth()+1)+"-"+d.getDate(); }
  var body=document.getElementById("afDecideBody");
  function renderDecide(){
    if(!body) return;
    var saved=null;
    try{ saved=JSON.parse(localStorage.getItem("af-decide")||"null"); }catch(e){}
    if(saved && saved.day===today()){
      body.innerHTML='<div class="af-done"><span>امروز اول: <b>'+(saved.choice==="review"?"مرور واژه‌ها":"درس تازه")+'</b> ✓</span>'
        +'<button class="af-link" id="afDecideAgain" type="button">عوضش کن</button></div>';
      document.getElementById("afDecideAgain").onclick=function(){
        try{localStorage.removeItem("af-decide");}catch(e){} renderDecide();
      };
      return;
    }
    body.innerHTML='<div class="af-decide">'
      +'<button class="af-choice" id="afPickReview" type="button">مرور واژه‌ها<small>همان‌هایی که داری فراموش می‌کنی</small></button>'
      +'<button class="af-choice" id="afPickLesson" type="button">درس تازه<small>قدم بعدی مسیر یادگیری</small></button></div>';
    function pick(choice,targetId){
      try{localStorage.setItem("af-decide",JSON.stringify({day:today(),choice:choice}));}catch(e){}
      renderDecide();
      var t=document.getElementById(targetId);
      if(t) t.click();
    }
    document.getElementById("afPickReview").onclick=function(){pick("review","navReview");};
    document.getElementById("afPickLesson").onclick=function(){pick("lesson","courseBtn");};
  }
  renderDecide();

  var card=document.getElementById("afChangesCard");
  if(card){
    var seen=false;
    try{ seen=localStorage.getItem("af-whatsnew-v1")==="1"; }catch(e){}
    if(!seen) card.classList.remove("hidden");
    var close=document.getElementById("afChangesClose");
    if(close) close.onclick=function(){
      card.classList.add("hidden");
      try{localStorage.setItem("af-whatsnew-v1","1");}catch(e){}
    };
  }
})();
</script>
"""
assert "</body>" in s
s = s.replace("</body>", JS + "</body>", 1)

p.write_text(s, encoding="utf-8")
print("ok", len(s))
