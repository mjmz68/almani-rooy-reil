#!/usr/bin/env python3
"""Design fixes v3 (2026-12-30, Mohammad Javad's six points):
1 desktop nav as sticky top bar under header + safe page end
2 fresh-user landing decluttered; dashboard sections only after path/account
3 career detail: no zero-chapter chip, tidy count titles, equal tabs,
  one back button, German subtitle aligned under Persian title
4 career carousel prev/next buttons on desktop/tablet, exact card cut
5 today-plan form: 11 options in a symmetric grid
6 'در حال تکمیل' badge from real word count (<=30 words = bare minimum)
"""
import pathlib

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
orig = s

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, f"count {c} != {n} for: {old[:90]!r}"
    s = s.replace(old, new)

WIP = """(m[4].length<=30?" <span class='wip-badge'>در حال تکمیل</span>":"")"""

# --- 3+6: career detail head: badge + hide zero chapters ---
rep(
    '''"<section><div class='career-head'><h3>"+m[1]+"</h3><div class='de'>"+m[2]+"</div><p>"+m[3]+"</p><div class='career-stats'><span>"+faNum(chapters.length)+" فصل</span><span>"+faNum(m[4].length)+" واژه</span>''',
    '''"<section><div class='career-head'><h3>"+m[1]+''' + WIP + '''+"</h3><div class='de' dir='ltr'>"+m[2]+"</div><p>"+m[3]+"</p><div class='career-stats'>"+(chapters.length?"<span>"+faNum(chapters.length)+" فصل</span>":"")+"<span>"+faNum(m[4].length)+" واژه</span>''',
)

# --- 3: count titles without asymmetric parentheses ---
rep('''return "<h4>"+title+" ("+faNum(items.length)+")</h4>"+''',
    '''return "<h4>"+title+" · "+faNum(items.length)+" واژه</h4>"+''')
rep('''panel("<h4>فصل‌های تخصصی ("+faNum(chapters.length)+")</h4>''',
    '''panel("<h4>فصل‌های تخصصی · "+faNum(chapters.length)+" فصل</h4>''')
rep('''panel("<h4>جمله‌های کاری ("+faNum(m[5].length)+")</h4>''',
    '''panel("<h4>جمله‌های کاری · "+faNum(m[5].length)+" جمله</h4>''')

# --- 6: badge in career list + home hero grid ---
rep('''b.innerHTML="<b>"+m[1]+" "+(n===m[6].length?"✓":"")+"</b>''',
    '''b.innerHTML="<b>"+m[1]+''' + WIP + '''+" "+(n===m[6].length?"✓":"")+"</b>''')
rep('''b.innerHTML=m[1]+"<span class='de'>"+m[2]+"</span><span>"+faNum(m[4].length)+" واژه''',
    '''b.innerHTML=m[1]+''' + WIP + '''+"<span class='de'>"+m[2]+"</span><span>"+faNum(m[4].length)+" واژه''')

# --- 6: badge on landing carousel cards ---
rep('''b.innerHTML="<b>"+esc(m[1])+"</b><span class='de'>"+esc(m[2])+"</span>"''',
    '''b.innerHTML="<b>"+esc(m[1])+(m[4].length<=30?" <span class='wip-badge'>در حال تکمیل</span>":"")+"</b><span class='de'>"+esc(m[2])+"</span>"''')

# --- 6: badge in today-plan form options ---
rep('''return [m[0],m[1],m[0]==="general"?"آلمانی عمومی برای کار و زندگی روزمره، بدون واژه تخصصی یک شغل خاص":m[0]==="student"?"دانشگاه، خوابگاه، استاد و امتحان در آلمان":m[2]];})},''',
    '''return [m[0],m[1],m[0]==="general"?"آلمانی عمومی برای کار و زندگی روزمره، بدون واژه تخصصی یک شغل خاص":m[0]==="student"?"دانشگاه، خوابگاه، استاد و امتحان در آلمان":m[2],m[4].length<=30?1:0];})},''')
rep('''data-onboard="'+esc2(o[0])+'">'+esc2(o[1])+'<small>'+esc2(o[2])+'</small></button>''',
    '''data-onboard="'+esc2(o[0])+'">'+esc2(o[1])+(o[3]?' <span class="wip-badge">در حال تکمیل</span>':'')+'<small>'+esc2(o[2])+'</small></button>''')

BLOCK = """
<style>
/* design-fixes-v3: Mohammad Javad's six design points */
.wip-badge{display:inline-block;vertical-align:middle;background:var(--amber-soft,#fdf0d5);
 color:var(--amber-ink,#8a5a00);border:1px solid var(--amber-line,#e8c877);border-radius:999px;
 padding:1px 10px;font-size:.74rem;font-weight:900;line-height:1.9;white-space:nowrap}
html[data-theme="dark"] .wip-badge{background:rgba(232,163,23,.16);color:#ffd27a;border-color:rgba(232,163,23,.45)}

/* 2) fresh user: landing only; dashboard waits for path/account.
      After «شروع یادگیری» only the today-plan form shows. */
body.landing-mode #homeView>.wrap{display:none}
body.landing-mode.landing-start #homeView>.wrap{display:block}
body.landing-mode.landing-start #homeView>.wrap>*:not(#todayPlanCard){display:none!important}
#landingHome section[aria-label="چرا این اپ"],
#landingHome section[aria-label="رایگان و اشتراک"]{display:none}

/* 3) career detail pattern, all paths */
.career-head .de,.lesson-head .de{direction:ltr;text-align:right;unicode-bidi:isolate}
.career-tabs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));overflow:visible;
 top:calc(var(--app-header-h,58px) + 8px)}
.career-tabs:has(>button:nth-child(5)){grid-template-columns:repeat(5,minmax(0,1fr))}
.career-tabs button{min-width:0;padding-inline:6px}
@media(max-width:560px){.career-tabs button{font-size:.82rem;padding:9px 2px;line-height:1.45}}
/* one back button at a time: detail open -> only «برگشت به فهرست» */
#grammarView .wrap:has(>#grammarDetail:not(:empty))>#grammarBack,
#careerView .wrap:has(>#careerDetail:not(:empty))>#careerBack,
#writingView .wrap:has(>#writingDetail:not(:empty))>#writingBack,
#courseView .wrap:has(>#courseDetail:not(:empty))>#courseBack,
#newsView .wrap:has(>#newsDetail:not(:empty))>#newsBack{display:none}

/* 4) career carousel: exact card cut + prev/next on wider screens */
.ld-rail-nav{display:none}
@media(min-width:761px){
 .ld-careers{padding-inline:0;scroll-padding-inline:0}
 .ld-career{flex-basis:calc((100% - 12px)/2)}
 .ld-rail-hint{display:none}
 .ld-rail-nav{display:flex;justify-content:space-between;align-items:center;margin:0 0 10px}
 .ld-rail-btn{display:inline-flex;align-items:center;gap:6px;min-height:46px;padding:8px 20px;
  border-radius:999px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink);
  font:inherit;font-weight:900;cursor:pointer;box-shadow:var(--shadow)}
 .ld-rail-btn:hover:not(:disabled){border-color:var(--teal)}
 .ld-rail-btn:disabled{opacity:.38;cursor:default;box-shadow:none}
}
@media(min-width:900px){.ld-career{flex-basis:calc((100% - 24px)/3)}}

/* 5) today-plan form: 11 options, symmetric grid */
@media(min-width:900px){
 .onboard-options:has(>.onboard-opt:nth-child(11)){grid-template-columns:repeat(6,minmax(0,1fr))}
 .onboard-options:has(>.onboard-opt:nth-child(11))>.onboard-opt{grid-column:span 2}
 .onboard-options:has(>.onboard-opt:nth-child(11))>.onboard-opt:nth-last-child(-n+2){grid-column:span 3}
}
@media(min-width:521px) and (max-width:899px){
 .onboard-options:has(>.onboard-opt:nth-child(11):last-child)>.onboard-opt:last-child{grid-column:1/-1}
}

/* 1) desktop: nav becomes a sticky top bar under the header, never floating
      over content; page end keeps a safe space. Mobile keeps bottom nav. */
@media(min-width:900px){
 body{padding-bottom:48px}
 .bottom-nav{position:sticky;top:var(--app-header-h,58px);bottom:auto;z-index:49;
  background:color-mix(in srgb,var(--bg) 94%,transparent);
  backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
  border-bottom:1px solid var(--line);padding:6px 14px}
 .bottom-nav-inner{max-width:920px;background:transparent;border:0;box-shadow:none;
  backdrop-filter:none;-webkit-backdrop-filter:none;padding:0;gap:6px;border-radius:0}
 .bnav{flex-direction:row;min-height:46px;border-radius:999px;padding:8px 10px;font-size:.95rem;gap:8px}
 .bnav svg{width:20px;height:20px;flex-basis:20px}
 .career-tabs{top:calc(var(--app-header-h,58px) + 66px)}
 [id]{scroll-margin-top:calc(var(--app-header-h,58px) + 70px)}
}
@media(max-width:899px){[id]{scroll-margin-top:calc(var(--app-header-h,58px) + 12px)}}
</style>
<script>
/* design-fixes-v3 logic: header height var + carousel prev/next */
(function(){
  var controls=document.querySelector(".app-controls");
  function setHeaderH(){
    if(controls)document.documentElement.style.setProperty(
      "--app-header-h",controls.offsetHeight+"px");
  }
  setHeaderH();
  window.addEventListener("resize",setHeaderH);
  if(window.ResizeObserver&&controls)new ResizeObserver(setHeaderH).observe(controls);

  var rail=document.getElementById("ldCareers");
  if(!rail||document.getElementById("ldRailNav"))return;
  var nav=document.createElement("div");
  nav.className="ld-rail-nav";nav.id="ldRailNav";
  nav.innerHTML='<button class="ld-rail-btn" id="ldRailPrev" type="button" aria-label="مسیرهای قبلی">'
    +'<span aria-hidden="true">→</span> قبلی</button>'
    +'<button class="ld-rail-btn" id="ldRailNext" type="button" aria-label="مسیرهای بعدی">'
    +'بعدی <span aria-hidden="true">←</span></button>';
  rail.parentNode.insertBefore(nav,rail);
  var prev=document.getElementById("ldRailPrev"),next=document.getElementById("ldRailNext");
  var reduce=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function page(dir){
    rail.scrollBy({left:dir*rail.clientWidth,behavior:reduce?"auto":"smooth"});
  }
  /* RTL rail: next cards lie to the left, so «بعدی» scrolls left */
  next.onclick=function(){page(-1);};
  prev.onclick=function(){page(1);};
  function sync(){
    var max=rail.scrollWidth-rail.clientWidth,pos=Math.abs(rail.scrollLeft);
    prev.disabled=pos<=2;
    next.disabled=pos>=max-2;
  }
  rail.addEventListener("scroll",sync,{passive:true});
  window.addEventListener("resize",sync);
  sync();
})();
</script>
"""

assert "design-fixes-v3" not in s
assert s.count("</body>") == 1
s = s.replace("</body>", BLOCK + "\n</body>")
assert s != orig
P.write_text(s, encoding="utf-8")
print("ok", len(orig), "->", len(s))
