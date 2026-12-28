#!/usr/bin/env python3
"""Apply approved design sample (frontend-design + impeccable + web-design-guidelines)
to whole app: warm paper/navy/amber identity, Dastkhat headings, greeting home,
navy today card, progress ring strip, news art card, career path list,
unified cards/buttons/tabs across all sections. Content/progress untouched."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
INDEX = ROOT / "index.html"
B64 = pathlib.Path("/tmp/designv2/dastkhat.b64").read_text().strip()

s = INDEX.read_text(encoding="utf-8")
orig_len = len(s)
assert "design-v2" not in s, "already applied"

def rep(old, new, count=1):
    global s
    assert old in s, f"NOT FOUND: {old[:90]!r}"
    s = s.replace(old, new, count)

# ---------- 1. Home hero -> greeting (ids/handlers preserved) ----------
rep('<span class="badge">آلمانی شغلی A1 تا B2</span>\n        <span class="hero-level">هفت مسیر شغلی برابر</span>',
    '<span class="badge">آلمانی شغلی A1 تا B2</span>\n        <span class="hero-level">هفت مسیر شغلی برابر</span>')
rep('<h1>آلمانی برای <span class="rail">کار</span></h1><div class="de" style="color:#bcd6e6">Deutsch für den Beruf</div>\n      <p class="lead">آلمانیِ شغلت را قدم‌به‌قدم یاد بگیر؛ از A1 تا B2، با تمرین روزانه و مسیر مخصوص حرفه‌ات.</p>',
    '<h1 id="greetTitle">سلام! امروز فقط سه کار داری.</h1>\n      <p class="lead">آلمانیِ شغلت را قدم‌به‌قدم یاد بگیر. <span class="de greet-de">Schritt für Schritt.</span></p>')

# brand mark (path sign) in top bar
rep('<div class="ctl-group"><strong class="brand">آلمانی برای کار</strong>',
    '<div class="ctl-group"><span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="M4 19c5-9 11-9 16-14"/><circle cx="4" cy="19" r="2"/><circle cx="20" cy="5" r="2"/></svg></span><strong class="brand">آلمانی برای کار</strong>')

# ---------- 2. Reorder home: today -> progress -> news ----------
today_start = s.index('<section class="today-card"')
news_start = s.index('<section class="news-card"')
prog_start = s.index('<section class="progress-card"')
career_start = s.index('<section class="career-card"')
today_block = s[today_start:news_start]
news_block = s[news_start:prog_start]
prog_block = s[prog_start:career_start]
s = s[:today_start] + today_block + prog_block + news_block + s[career_start:]

# progress ring inside progress card
rep('<div class="progress-head">\n        <strong>پیشرفت شما</strong>',
    '<div class="progress-head">\n        <svg class="ring" viewBox="0 0 64 64" aria-hidden="true"><circle class="ring-bg" cx="32" cy="32" r="27" fill="none" stroke-width="7"/><circle class="ring-fg" id="progressRing" cx="32" cy="32" r="27" fill="none" stroke-width="7" stroke-linecap="round" stroke-dasharray="169.6" stroke-dashoffset="169.6" transform="rotate(-90 32 32)"/><text id="progressRingTxt" x="32" y="37" text-anchor="middle">۰٪</text></svg>\n        <strong>پیشرفت شما</strong>')

# news art header + level chips
rep('<section class="news-card" aria-label="خبر امروز آلمانی"><h2 class="section" style="margin-top:0">خبر امروز آلمانی</h2>',
    '<section class="news-card" aria-label="خبر امروز آلمانی"><div class="news-art" aria-hidden="true"><svg viewBox="0 0 400 118" preserveAspectRatio="none"><path d="M0 92 C90 60 150 104 230 66 S350 30 400 44" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="3"/><circle cx="230" cy="66" r="7" fill="#e8a317"/><circle cx="60" cy="78" r="5" fill="#fff"/><circle cx="340" cy="40" r="5" fill="#fff"/></svg></div><div class="news-body"><h2 class="section" style="margin-top:0">خبر امروز آلمانی</h2>')
rep('<button class="ctl" id="newsOpen" type="button">خواندن خبر امروز</button></section>',
    '<div class="levels" aria-hidden="true"><span class="on">A1</span><span>A2</span><span>B1</span></div><button class="ctl" id="newsOpen" type="button">خواندن خبر امروز</button></div></section>')

# ring update in updateProgress
rep('$("progressBar").style.width = pct+"%";',
    '$("progressBar").style.width = pct+"%";\n  var _ring=$("progressRing"); if(_ring)_ring.style.strokeDashoffset=(169.6*(1-pct/100)).toFixed(1);\n  var _rt=$("progressRingTxt"); if(_rt)_rt.textContent=faNum(pct)+"٪";')

# ---------- 3. Design v2 CSS layer ----------
css = """
/* ===== design-v2: approved sample applied app-wide ===== */
@font-face{font-family:"Dastkhat";src:url(data:font/woff2;base64,__B64__) format("woff2");font-weight:700;font-display:swap}
:root{--bg:#f6f4ee;--surface:#fffdf8;--surface2:#f3efe4;--ink:#10233c;--muted:#5d6d84;--line:#e7e1d3;--navy:#0d2138;--navy2:#16324f;--amber:#e8a317;--amber-ink:#8a5f04;--amber-soft:#fbeecd;--teal:#0e7c86;--chip:#f0ead9;--shadow:0 10px 28px rgba(13,33,56,.10);--radius:20px;--ico-stroke:#16324f;--tab-sel-bg:#0d2138;--tab-sel-ink:#fff}
:root[data-theme="dark"]{--bg:#0b1a2a;--surface:#12293f;--surface2:#0f2336;--ink:#f0ead9;--muted:#a7b6c8;--line:#27435e;--navy:#081627;--navy2:#16324f;--amber:#f2b63c;--amber-ink:#ffd27a;--amber-soft:#3a2d10;--teal:#35b6c2;--chip:#1a3550;--shadow:0 10px 28px rgba(0,0,0,.35);--ico-stroke:#f2b63c;--tab-sel-bg:#f2b63c;--tab-sel-ink:#231600}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0b1a2a;--surface:#12293f;--surface2:#0f2336;--ink:#f0ead9;--muted:#a7b6c8;--line:#27435e;--navy:#081627;--navy2:#16324f;--amber:#f2b63c;--amber-ink:#ffd27a;--amber-soft:#3a2d10;--teal:#35b6c2;--chip:#1a3550;--shadow:0 10px 28px rgba(0,0,0,.35);--ico-stroke:#f2b63c;--tab-sel-bg:#f2b63c;--tab-sel-ink:#231600}}
body{line-height:1.75}
.wrap{max-width:820px;padding-inline:18px}
h1,h2.section,.lesson-head h2,.today-head h2,.brand,.progress-head strong,.hub-item b{font-family:"Dastkhat","Vazirmatn",Tahoma,sans-serif;letter-spacing:0}
h2.section{font-size:1.55rem;line-height:1.5}
button{min-height:44px}
button:focus-visible,input:focus-visible,summary:focus-visible,select:focus-visible{outline:3px solid var(--amber);outline-offset:2px}
/* top bar + brand mark */
.app-controls{background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line);box-shadow:none}
.app-controls-inner{max-width:820px}
.brand{font-size:1.25rem}
.brand-mark{width:42px;height:42px;border-radius:13px;background:var(--navy);display:inline-grid;place-items:center;flex:0 0 42px}
.brand-mark svg{width:24px;height:24px;stroke:var(--amber)}
.brand-de{color:var(--muted)}
.pill-btn{border-radius:999px;border:1px solid var(--line);background:var(--surface);min-height:44px}
/* greeting hero */
.hero{background:transparent;color:var(--ink);padding:26px 0 4px}
.hero .badge{background:var(--amber-soft);color:var(--amber-ink);border:1px solid var(--line)}
.hero-level{color:var(--muted)}
.hero h1{font-size:2.15rem;line-height:1.45;color:var(--ink);margin:.35em 0 .15em}
.hero p.lead{color:var(--muted);font-size:1.02rem}
.greet-de{color:var(--teal)}
.btn{border-radius:16px;min-height:52px;font-weight:800}
.btn-amber{background:var(--amber);color:#0d2138;box-shadow:0 8px 20px rgba(232,163,23,.28)}
.btn-ghost{background:var(--surface);color:var(--ink);border:1.5px solid var(--line)}
/* today plan: navy main card */
.today-card{background:linear-gradient(150deg,var(--navy2),var(--navy) 62%);color:#f4efe2;border:0;border-radius:24px;padding:22px 20px;box-shadow:var(--shadow);position:relative;overflow:hidden;margin:18px 0}
.today-card::after{content:"";position:absolute;left:-46px;top:-46px;width:150px;height:150px;border:26px solid rgba(232,163,23,.16);border-radius:50%;pointer-events:none}
.today-head h2{font-size:1.7rem;color:#f4efe2}
.today-meta{color:#c9d4e4}
.today-progress{background:rgba(255,255,255,.16)}
.today-progress i{background:var(--amber)}
.today-card .mini{color:#c9d4e4}
.today-task{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:16px;color:#f4efe2;position:relative;z-index:1}
.today-task p{color:#b9c7da}
.today-task input{width:26px;height:26px;accent-color:var(--amber)}
.today-min{color:var(--amber)}
.today-start{background:var(--amber);color:#0d2138;border:0;font-weight:800;border-radius:12px;padding-inline:18px}
.today-card .ctl#todayEdit{background:rgba(255,255,255,.1);color:#f4efe2;border:1px solid rgba(255,255,255,.25)}
.onboard-opt{background:rgba(255,255,255,.07);border:1.5px solid rgba(255,255,255,.16);color:#f4efe2;border-radius:16px;min-height:60px}
.onboard-opt small{color:#b9c7da}
.onboard-opt.selected{border-color:var(--amber);background:rgba(232,163,23,.18)}
.onboard-step{color:var(--amber)}
.today-card .feedback.ok{background:rgba(76,195,138,.18);color:#c9f2dc}
/* progress strip + ring */
.progress-card,.tools-card,.write-card,.grammar-card,.career-card,.news-card{background:var(--surface);border:1px solid var(--line);border-radius:24px;box-shadow:var(--shadow);padding:20px;margin:16px 0}
.progress-head{display:flex;align-items:center;gap:16px}
.progress-head strong{font-size:1.4rem}
.progress-head span{margin-inline-start:auto;color:var(--muted);font-weight:800}
.ring{width:64px;height:64px;flex:0 0 64px}
.ring-bg{stroke:var(--chip)}
.ring-fg{stroke:var(--amber);transition:stroke-dashoffset .5s}
.ring text{font-size:14px;font-weight:800;fill:var(--ink);font-family:"Vazirmatn",sans-serif}
.bar{background:var(--chip);border-radius:99px}
.bar>i{background:var(--amber)}
.xp-pill{background:var(--amber-soft);border:1px solid var(--line);border-radius:16px;color:var(--amber-ink)}
.xp-pill b{color:var(--amber-ink)}
/* news art card */
.news-card{padding:0;overflow:hidden}
.news-art{height:118px;background:linear-gradient(120deg,#123a5c,#0e7c86 72%);position:relative}
.news-art svg{position:absolute;inset:0;width:100%;height:100%}
.news-body{padding:16px 20px 20px}
.levels{display:flex;gap:7px;margin:10px 0 14px}
.levels span{font-size:.82rem;font-weight:800;border:1px solid var(--line);border-radius:999px;padding:3px 12px;color:var(--muted)}
.levels span.on{background:var(--navy);color:#fff;border-color:var(--navy)}
/* careers as dotted path */
.career-hero-grid{display:grid;grid-template-columns:1fr;gap:0;margin-top:8px}
.career-hero-btn{position:relative;text-align:right;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px 64px 14px 18px;margin:0 0 12px 0;min-height:64px;color:var(--ink);font:inherit;font-weight:800;display:grid;gap:1px}
.career-hero-btn span{color:var(--muted);font-weight:700;font-size:.88rem}
.career-hero-btn::before{content:"";position:absolute;inset-inline-start:15px;top:50%;translate:0 -50%;width:34px;height:34px;border-radius:50%;background:var(--surface2);border:2px solid var(--line)}
.career-hero-btn::after{content:"";position:absolute;inset-inline-start:31px;top:calc(50% + 20px);width:2px;height:calc(50% + 14px);background:repeating-linear-gradient(var(--line) 0 5px,transparent 5px 10px)}
.career-hero-btn:last-child::after{display:none}
.career-hero-btn.active-job{border-color:var(--amber);box-shadow:0 6px 18px rgba(232,163,23,.2)}
.career-hero-btn.active-job::before{background:var(--amber);border-color:var(--amber)}
/* unified controls across sections */
.ctl{border-radius:14px;border:1.5px solid var(--line);background:var(--surface2);color:var(--ink);font-weight:800;padding:10px 18px}
.ctl:active{transform:scale(.98)}
.tabs,.career-tabs{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:6px;box-shadow:var(--shadow)}
.tab,.career-tabs button{border-radius:13px;min-height:46px}
.tab[aria-selected="true"],.career-tabs button.active{background:var(--navy);color:#fff}
:root[data-theme="dark"] .tab[aria-selected="true"],:root[data-theme="dark"] .career-tabs button.active{background:var(--amber);color:#231600}
.lesson-head h2{font-size:1.9rem}
.lesson-card,.module-btn,.chapter-card,.hub-item,.detail-box,.career-panel,.career-head,.ex,.phrase,.face,.cw-face,.cw-card,.news-q,.vocab-chip,.chapter-box{border-radius:18px;border-color:var(--line)}
.lesson-card,.module-btn,.chapter-card,.hub-item{background:var(--surface);box-shadow:0 4px 16px rgba(13,33,56,.06)}
.lesson-dot,.station-dot{border-color:var(--line)}
.station.done .station-dot{background:var(--amber);border-color:var(--amber)}
.path::before{background:repeating-linear-gradient(var(--line) 0 6px,transparent 6px 12px)}
.opt{border-radius:14px;border:1.5px solid var(--line);background:var(--surface);min-height:50px}
.opt.correct{border-color:var(--green)}
.opt.wrong{border-color:var(--red)}
.chip,.cw-chip{border-radius:999px}
.chip[aria-pressed="true"],.cw-chip.active{background:var(--navy);color:#fff;border-color:var(--navy)}
input[type=search],input[type=text],select,textarea{border-radius:14px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink);min-height:48px}
.back-btn{border-radius:999px;border:1.5px solid var(--line);background:var(--surface);min-height:46px;padding-inline:18px;font-weight:800}
/* bottom nav: floating rounded bar like sample */
.bottom-nav{background:transparent;border-top:0;box-shadow:none;backdrop-filter:none;-webkit-backdrop-filter:none;padding:0 14px calc(12px + env(safe-area-inset-bottom,0px))}
.bottom-nav-inner{max-width:640px;background:color-mix(in srgb,var(--surface) 96%,transparent);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border:1px solid var(--line);border-radius:24px;box-shadow:0 14px 34px rgba(13,33,56,.18);padding:8px;gap:4px}
.bnav{border-radius:17px;min-height:58px}
.bnav.active{background:var(--navy);color:#fff}
.bnav.active svg{stroke:var(--amber)}
:root[data-theme="dark"] .bnav.active{background:var(--amber);color:#231600}
:root[data-theme="dark"] .bnav.active svg{stroke:#231600}
body{padding-bottom:calc(104px + env(safe-area-inset-bottom,0px))}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""
css = css.replace("__B64__", B64)
rep("</style>", css + "\n</style>")

# ---------- 4. Greeting by hour + active career marking ----------
snippet = """
<script>
/* design-v2: greeting + active career on path (read-only, progress untouched) */
(function(){
  try{
    var h=new Date().getHours();
    var g=h<5?"شب بخیر!":h<12?"صبح بخیر!":h<17?"روز بخیر!":"عصر بخیر!";
    var t=document.getElementById("greetTitle");
    if(t)t.textContent=g+" امروز فقط سه کار داری.";
    var p=JSON.parse(localStorage.getItem("almani-today-profile-v1")||"null");
    if(p&&p.jobId&&typeof CAREER_TRACKS!=="undefined"){
      var idx=-1; CAREER_TRACKS.forEach(function(m,i){if(m[0]===p.jobId)idx=i;});
      var grid=document.getElementById("careerHeroGrid");
      if(grid&&idx>=0&&grid.children[idx])grid.children[idx].classList.add("active-job");
    }
  }catch(e){}
})();
</script>
</body>"""
rep("</body>", snippet)

INDEX.write_text(s, encoding="utf-8")
print(f"OK {orig_len} -> {len(s)} chars")
