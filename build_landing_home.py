#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Landing home for fresh users; today dashboard for returning users.

Pattern taken from Leonxlnx/taste-skill (MIT): art direction first, first
sentence before layout, browser review at several widths. No text or code
copied; copy and implementation are original and in the app's own style.
Fresh = no saved profile and no saved progress. Returning users keep the
existing today dashboard with no advertising hero.
Also fixes two anti-slop witnesses: filler sentence under «امروز» removed,
desktop content width capped again.
"""
import pathlib, sys

p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "landing-home-v1" in s:
    print("already applied"); raise SystemExit

def must(old, new, label, count=1):
    global s
    if s.count(old) < count:
        print("NOT FOUND:", label, s.count(old)); sys.exit(1)
    s = s.replace(old, new, count)

# 1) anti-slop witness: filler sentence under «امروز»
must("'<h2>امروز</h2><p class=\"rm-sub\">فقط قدم بعدی مهم است؛ بقیه بخش‌ها در کتابخانه پایین صفحه‌اند و هیچ‌کدام حذف نشده‌اند.</p>'",
     "'<h2>امروز</h2>'", "today filler sentence")

CSS = """
<style>
/* landing-home-v1: fresh-user landing, returning-user dashboard */
.wrap{max-width:920px;margin-inline:auto}
.app-controls-inner{max-width:920px;margin-inline:auto}
#landingHome{display:none}
body.landing-mode #landingHome{display:block}
body.landing-mode #homeView>.hero,
body.landing-mode #rmToday,
body.landing-mode .rm-short,
body.landing-mode #rmLibrary{display:none}
body.landing-mode.landing-start #rmLibrary{display:block}
.ld-wrap{max-width:920px;margin:0 auto;padding:18px 18px 8px}
.ld-hero{background:linear-gradient(150deg,var(--navy2),var(--navy) 62%);color:#f4efe2;
 border-radius:28px;padding:34px 28px 30px;box-shadow:var(--shadow);position:relative;overflow:hidden}
.ld-hero::after{content:"";position:absolute;left:-58px;bottom:-58px;width:180px;height:180px;
 border:30px solid rgba(232,163,23,.16);border-radius:50%;pointer-events:none}
.ld-badge{display:inline-block;background:rgba(232,163,23,.18);color:#ffd27a;border:1px solid rgba(232,163,23,.45);
 border-radius:999px;padding:3px 14px;font-weight:900;font-size:.88rem}
.ld-hero h1{font-family:"Dastkhat","Vazirmatn",Tahoma,sans-serif;font-size:clamp(2rem,6vw,3.1rem);
 line-height:1.5;margin:14px 0 8px;color:#fff;max-width:15em;text-wrap:balance}
.ld-hero .ld-sub{color:#c9d4e4;font-size:1.05rem;line-height:2;margin:0;max-width:38em;position:relative;z-index:1}
.ld-actions{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-top:22px;position:relative;z-index:1}
.ld-start{background:var(--amber);color:#0d2138;border:0;border-radius:16px;min-height:58px;
 padding:12px 34px;font:inherit;font-weight:900;font-size:1.12rem;cursor:pointer;
 box-shadow:0 4px 0 #c77400,0 14px 28px rgba(232,163,23,.30)}
.ld-start:active{transform:translateY(2px);box-shadow:0 2px 0 #c77400}
.ld-sample-link{background:none;border:0;color:#ffd27a;font:inherit;font-weight:900;cursor:pointer;
 min-height:48px;padding:8px 6px;text-decoration:underline;text-underline-offset:5px}
.ld-route{display:flex;align-items:center;gap:0;margin-top:28px;position:relative;z-index:1;max-width:520px}
.ld-route span{flex:0 0 auto;background:rgba(255,255,255,.10);border:1.5px solid rgba(255,255,255,.28);
 color:#f4efe2;border-radius:999px;padding:2px 16px;font-weight:900;direction:ltr}
.ld-route i{flex:1;height:2px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.45) 0 6px,transparent 6px 12px)}
.ld-sec{margin-top:34px}
.ld-sec h2{font-family:"Dastkhat","Vazirmatn",Tahoma,sans-serif;font-size:1.7rem;line-height:1.5;margin:0 0 4px}
.ld-sec .ld-sec-sub{color:var(--muted);margin:0 0 16px;line-height:1.95}
.ld-careers{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.ld-career{text-align:right;background:var(--surface);border:1.5px solid var(--line);border-radius:18px;
 padding:16px;color:var(--ink);font:inherit;cursor:pointer;display:grid;gap:2px;min-height:104px;align-content:start}
.ld-career:hover{border-color:var(--teal)}
.ld-career b{font-size:1.02rem;line-height:1.7}
.ld-career .de{color:var(--teal);font-weight:800;font-size:.88rem;direction:ltr;text-align:right}
.ld-career small{color:var(--muted);font-weight:700;line-height:1.8}
.ld-benefits{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.ld-benefit{background:var(--surface);border:1px solid var(--line);border-radius:20px;padding:20px;box-shadow:var(--shadow)}
.ld-benefit .ld-num{display:inline-grid;place-items:center;width:38px;height:38px;border-radius:12px;
 background:var(--amber-soft);color:var(--amber-ink);font-weight:900;margin-bottom:10px}
.ld-benefit b{display:block;font-size:1.05rem;margin-bottom:6px;line-height:1.8}
.ld-benefit p{margin:0;color:var(--muted);line-height:1.95;font-size:.96rem}
.ld-sample{background:var(--surface);border:1.5px solid var(--line);border-inline-start:6px solid var(--teal);
 border-radius:20px;padding:22px;box-shadow:var(--shadow)}
.ld-sample .ld-q{font-size:1.25rem;font-weight:900;margin:0 0 4px;line-height:1.9}
.ld-sample .ld-q .de{direction:ltr;unicode-bidi:isolate;color:var(--teal)}
.ld-opts{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
.ld-opt{flex:1;min-width:92px;min-height:56px;border-radius:14px;border:1.5px solid var(--line);
 background:var(--surface2);color:var(--ink);font:inherit;font-weight:900;font-size:1.1rem;cursor:pointer;direction:ltr}
.ld-opt.right{border-color:#1c9d63;background:rgba(28,157,99,.14)}
.ld-opt.wrong{border-color:#d64545;background:rgba(214,69,69,.12)}
.ld-opt:disabled{cursor:default;opacity:.92}
.ld-feed{margin-top:16px;line-height:1.95;font-weight:800}
.ld-feed:empty{display:none}
.ld-retry{margin-top:10px;background:none;border:0;color:var(--teal);font:inherit;font-weight:900;
 cursor:pointer;min-height:44px;padding:6px 2px;text-decoration:underline;text-underline-offset:5px}
.ld-plans{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ld-plan{background:var(--surface);border:1.5px solid var(--line);border-radius:20px;padding:22px}
.ld-plan.paid{border-color:var(--amber);background:linear-gradient(180deg,var(--amber-soft),var(--surface) 55%)}
.ld-plan h3{margin:0 0 10px;font-size:1.15rem}
.ld-plan ul{margin:0;padding-inline-start:20px;line-height:2.05;color:var(--muted);font-weight:700}
.ld-plan .ld-plan-note{margin:12px 0 0;line-height:1.95;font-weight:800}
.ld-plan .btn{width:100%;margin-top:16px}
.ld-foot{color:var(--muted);text-align:center;line-height:1.95;margin:30px 0 6px;font-size:.94rem}
@media(max-width:760px){.ld-careers{grid-template-columns:repeat(2,1fr)}.ld-benefits{grid-template-columns:1fr}}
@media(max-width:520px){
 .ld-wrap{padding:14px 14px 4px}
 .ld-hero{padding:26px 20px 24px;border-radius:24px}
 .ld-hero h1{font-size:1.92rem}
 .ld-start{width:100%}
 .ld-sample-link{width:100%;text-align:center}
 .ld-careers{grid-template-columns:1fr 1fr;gap:10px}
 .ld-career{min-height:96px;padding:13px}
 .ld-plans{grid-template-columns:1fr}
}
@media(max-width:360px){.ld-careers{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.ld-start,.ld-career{transition:none}}
</style>
"""

JS = """
<script>
/* landing-home-v1 logic: fresh user sees landing, returning user sees today */
(function(){
  function parse(key){try{var v=JSON.parse(localStorage.getItem(key)||"null");return v&&typeof v==="object"?v:null;}catch(e){return null;}}
  function count(o){return o?Object.keys(o).length:0;}
  function hasProgress(){
    var p=parse("almani-today-profile-v1");
    if(p&&p.jobId) return true;
    try{ if(localStorage.getItem("almani-session-token")) return true; }catch(e){}
    try{ if((+localStorage.getItem("premium-until")||0)>Date.now()) return true; }catch(e){}
    if(typeof state!=="undefined"&&state){
      if(count(state.correct)||count(state.known)||count(state.srs)||
         count(state.grammarCorrect)||count(state.careerCorrect)||
         count(state.writingCorrect)||count(state.jobsCorrect)||
         (state.xp>0)||(state.streak>0)||state.lastPlayDay||state.dailyDoneDay) return true;
      if(state.roadmap&&state.roadmap.units&&count(state.roadmap.units)) return true;
    }
    if(count(parse("course-correct"))||count(parse("career-word-known-v1"))) return true;
    return false;
  }
  function fa(n){return typeof faNum==="function"?faNum(n):String(n);}
  function esc(x){return String(x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;");}

  var home=document.getElementById("homeView");
  if(!home) return;
  var sec=document.createElement("div");
  sec.id="landingHome";
  sec.innerHTML=
   '<div class="ld-wrap">'
  +'<section class="ld-hero" aria-label="شروع یادگیری">'
  +'<span class="ld-badge">آلمانی شغلی از A1 تا B2</span>'
  +'<h1>آلمانیِ شغل خودت را یاد بگیر، نه آلمانیِ همه را</h1>'
  +'<p class="ld-sub">مسیرت را انتخاب کن؛ واژه، جمله، نقش‌بازی و تمرین همان شغل را قدم‌به‌قدم یاد می‌گیری و هر روز دقیقاً می‌دانی چه کار کنی.</p>'
  +'<div class="ld-actions"><button class="ld-start" id="ldStart" type="button">شروع یادگیری</button>'
  +'<button class="ld-sample-link" id="ldToSample" type="button">اول یک نمونه تمرین ببین</button></div>'
  +'<div class="ld-route" aria-hidden="true"><span>A1</span><i></i><span>A2</span><i></i><span>B1</span><i></i><span>B2</span></div>'
  +'</section>'

  +'<section class="ld-sec" aria-label="مسیرهای شغلی"><h2>مسیر شغل تو اینجاست</h2>'
  +'<p class="ld-sec-sub">نه مسیر شغلی برابر، به‌علاوه مسیر عمومی و مسیر دانشجویی. روی هر مسیر بزن و داخلش را ببین.</p>'
  +'<div class="ld-careers" id="ldCareers"></div></section>'

  +'<section class="ld-sec" aria-label="چرا این اپ"><h2>سه چیزی که هر روز به کارت می‌آید</h2>'
  +'<div class="ld-benefits">'
  +'<div class="ld-benefit"><span class="ld-num">۱</span><b>آلمانیِ همان شغل</b><p>واژه، جمله و نقش‌بازی از موقعیت‌های واقعی کارت می‌آید؛ نه مثال‌های پراکنده از همه‌جا.</p></div>'
  +'<div class="ld-benefit"><span class="ld-num">۲</span><b>برنامه امروز، سه کار روشن</b><p>سطح و وقت روزانه‌ات را می‌گویی و هر روز سه کار مشخص داری؛ لازم نیست همه بخش‌های اپ را بگردی.</p></div>'
  +'<div class="ld-benefit"><span class="ld-num">۳</span><b>مروری که فراموشی را می‌گیرد</b><p>آنچه بلدی از چرخه نزدیک بیرون می‌رود و آنچه هنوز نمی‌دانی سر موعد برمی‌گردد. پیشرفت و مرور همیشه رایگان است.</p></div>'
  +'</div></section>'

  +'<section class="ld-sec" id="ldSampleSec" aria-label="نمونه تمرین"><h2>همین حالا یک تمرین بزن</h2>'
  +'<p class="ld-sec-sub">حرف تعریف درست کدام است؟</p>'
  +'<div class="ld-sample"><p class="ld-q"><span class="de">___ Termin</span> یعنی «قرار»</p>'
  +'<div class="ld-opts" role="group" aria-label="گزینه‌های حرف تعریف">'
  +'<button class="ld-opt" type="button" data-ld-opt="der">der</button>'
  +'<button class="ld-opt" type="button" data-ld-opt="die">die</button>'
  +'<button class="ld-opt" type="button" data-ld-opt="das">das</button></div>'
  +'<p class="ld-feed" id="ldFeed" aria-live="polite"></p>'
  +'<button class="ld-retry hidden" id="ldRetry" type="button">دوباره امتحان کن</button>'
  +'</div></section>'

  +'<section class="ld-sec" aria-label="رایگان و اشتراک"><h2>رایگان شروع کن، بعد تصمیم بگیر</h2>'
  +'<div class="ld-plans">'
  +'<div class="ld-plan"><h3>رایگان</h3><ul>'
  +'<li>شروع همه مسیرهای شغلی و مسیر کامل</li>'
  +'<li>برنامه امروز و نمونه تمرین هر بخش</li>'
  +'<li>پیشرفت، جعبه اشتباهات و مرور، همیشه رایگان</li></ul>'
  +'<p class="ld-plan-note">بدون پرداخت شروع می‌کنی و پیشرفتت قفل نمی‌شود.</p></div>'
  +'<div class="ld-plan paid"><h3>دسترسی کامل</h3><ul>'
  +'<li>ادامه عمق مسیرها تا B2</li>'
  +'<li>هفته آزمایشی رایگان روی حساب</li>'
  +'<li>دسترسی ۳۰ یا ۹۰ روزه، بدون تمدید خودکار</li></ul>'
  +'<p class="ld-plan-note">پرداخت هنوز فعال نیست؛ تا درگاه واقعی آماده نشود، اینجا قیمتی اعلام نمی‌شود.</p>'
  +'<button class="btn btn-amber" id="ldPremium" type="button">دیدن حساب و اشتراک</button></div>'
  +'</div></section>'
  +'<p class="ld-foot">پیشرفت روی همین دستگاه ذخیره می‌شود؛ با حساب کاربری روی همه دستگاه‌هایت می‌ماند.</p>'
  +'</div>';
  home.insertBefore(sec, home.firstChild);

  var grid=document.getElementById("ldCareers");
  if(grid&&typeof CAREER_TRACKS!=="undefined"){
    CAREER_TRACKS.forEach(function(m,i){
      var b=document.createElement("button");
      b.className="ld-career"; b.type="button";
      b.innerHTML="<b>"+esc(m[1])+"</b><span class='de'>"+esc(m[2])+"</span>"
        +"<small>"+fa(m[4].length)+" واژه · "+fa(m[6].length)+" تمرین</small>";
      b.onclick=function(){
        if(typeof renderCareers==="function")renderCareers();
        if(typeof showOnly==="function")showOnly("careerView");
        if(typeof openCareer==="function")openCareer(i);
        window.scrollTo(0,0);
      };
      grid.appendChild(b);
    });
  }

  document.getElementById("ldStart").onclick=function(){
    document.body.classList.add("landing-start");
    var lib=document.getElementById("rmLibrary"); if(lib)lib.open=true;
    var card=document.getElementById("todayPlanCard");
    if(card){
      card.scrollIntoView({behavior:"smooth",block:"start"});
      setTimeout(function(){
        var first=card.querySelector(".onboard-opt");
        if(first)first.focus({preventScroll:true});
      },450);
    }
  };
  document.getElementById("ldToSample").onclick=function(){
    var s2=document.getElementById("ldSampleSec");
    if(s2)s2.scrollIntoView({behavior:"smooth",block:"start"});
  };
  document.getElementById("ldPremium").onclick=function(){
    if(typeof openPremium==="function")openPremium("");
  };

  var feed=document.getElementById("ldFeed"), retry=document.getElementById("ldRetry");
  var opts=Array.prototype.slice.call(sec.querySelectorAll("[data-ld-opt]"));
  opts.forEach(function(b){
    b.onclick=function(){
      var ok=b.getAttribute("data-ld-opt")==="der";
      opts.forEach(function(x){
        x.disabled=true;
        if(x.getAttribute("data-ld-opt")==="der")x.classList.add("right");
        else if(x===b)x.classList.add("wrong");
      });
      feed.textContent=ok
        ?"درست است: der Termin. در اپ، هر واژه با حرف تعریف و جمله کاری‌اش یاد گرفته می‌شود."
        :"نه؛ درستش der Termin است. در اپ، اشتباهت وارد جعبه مرور می‌شود تا سر موعد برگردد.";
      retry.classList.remove("hidden");
    };
  });
  retry.onclick=function(){
    opts.forEach(function(x){x.disabled=false;x.classList.remove("right","wrong");});
    feed.textContent=""; retry.classList.add("hidden");
  };

  function apply(){
    var fresh=!hasProgress();
    document.body.classList.toggle("landing-mode",fresh);
    if(!fresh)document.body.classList.remove("landing-start");
    return fresh;
  }
  apply();
  var nav=document.getElementById("navHome");
  if(nav)nav.addEventListener("click",function(){setTimeout(apply,0);});
  setInterval(function(){
    if(document.body.classList.contains("landing-mode")&&hasProgress())apply();
  },700);
  window.__landingApply=apply;
})();
</script>
"""

must("</body>", CSS + JS + "</body>", "landing css+js")

p.write_text(s, encoding="utf-8")
print("applied landing-home-v1, size", len(s))
