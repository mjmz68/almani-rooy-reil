#!/usr/bin/env python3
"""Style v2: bring every remaining old-looking component in light mode up to
the approved sample (warm cream, warm white cards, navy/teal/amber, chunky
amber primary, light-teal secondary, fixed radius, Lucide icons).
v1 only set tokens + a few components; list cards, chips, secondary buttons,
inputs, tables, tabs and modals stayed plain/monochrome (Mohammad Javad,
2026-12-30: «در حالت روز هنوز خیلی قسمت ها با طراحی قدیمی نشون داده میشن»).
Appearance only; no content/logic/auth/lock changes. Idempotent."""
import pathlib, sys

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
if "style-sample-v2" in s:
    print("already applied"); sys.exit(0)

CSS = """
/* style-sample-v2: every component, not just tokens */
:root{--teal-soft:#e0f2f7;--teal-ink:#0b556e;--teal-line:#a8d8e8;
--amber-line:#f0d9a0;--navy-soft:#e3ebf4}
:root[data-theme="dark"]{--teal-soft:#0d3448;--teal-ink:#9fdcf2;--teal-line:#1d5a73;
--amber-line:#8a6a1f;--navy-soft:#16324f}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
--teal-soft:#0d3448;--teal-ink:#9fdcf2;--teal-line:#1d5a73;
--amber-line:#8a6a1f;--navy-soft:#16324f}}
/* ---- list / content cards: warm white, accent edge, real shadow ---- */
.chapter-card,.module-btn,.career-card,.news-item,.lesson-card,.job-card,
.src-card,.p0-card,.vocab-card,.cw-card,.phrase-card,.grammar-card,
.write-card,.tools-card,.detail-box,.hub-item,.rm-unit,.progress-card,
.skill-box,.voice-box,.chapter-box,.template-box,.phrase,.example-line,
.today-task,.ladder-step,.story-choice,.ex-q,.play-stage,.card-stage{
background:var(--surface);border:1.5px solid var(--line);border-radius:20px;
box-shadow:0 6px 18px rgba(90,64,20,.08);color:var(--ink)}
.chapter-card,.module-btn,.career-card,.news-item,.lesson-card,.job-card,
.src-card,.vocab-card,.hub-item{
border-inline-start:5px solid var(--teal)}
.chapter-card:nth-child(3n),.module-btn:nth-child(3n),.career-card:nth-child(3n),
.news-item:nth-child(3n),.lesson-card:nth-child(3n),.job-card:nth-child(3n),
.src-card:nth-child(3n),.vocab-card:nth-child(3n),.hub-item:nth-child(3n){border-inline-start-color:var(--amber)}
.chapter-card:nth-child(3n+2),.module-btn:nth-child(3n+2),.career-card:nth-child(3n+2),
.news-item:nth-child(3n+2),.lesson-card:nth-child(3n+2),.job-card:nth-child(3n+2),
.src-card:nth-child(3n+2),.vocab-card:nth-child(3n+2),.hub-item:nth-child(3n+2){border-inline-start-color:var(--navy2)}
button.chapter-card,button.module-btn,button.news-item,button.job-card,
button.hub-item,button.lesson-card{cursor:pointer;font:inherit;text-align:right}
button.chapter-card:active,button.module-btn:active,button.news-item:active,
button.hub-item:active{transform:translateY(2px)}
/* hub icons rotate identity colours */
.hub-ico{background:linear-gradient(150deg,#0e7490,#0c2a44);color:#fff;border-radius:14px}
.hub-item:nth-child(3n) .hub-ico{background:linear-gradient(150deg,#f5a623,#c77400)}
.hub-item:nth-child(3n+2) .hub-ico{background:linear-gradient(150deg,#155e8a,#0c2a44)}
.lesson-ico{background:var(--amber-soft);color:var(--amber-ink);border-radius:14px}
/* ---- chips & tags: pill, amber/teal identity, never grey ---- */
.chip,.cw-chip,.ladder-chip,.mission-chip,.vocab-chip,.rm-chip,.level-tag,
.news-cat,.role-tag,.tag-book,.tag-native,.gs-tag,.ladder-tag,.badge,
.career-stats span,.today-meta span,.lesson-meta span,.src-lv,.ladder-lv{
border-radius:999px;background:var(--amber-soft);color:var(--amber-ink);
border:1.5px solid var(--amber-line);font-weight:800;padding:4px 12px}
.chip:nth-child(even),.cw-chip:nth-child(even),.ladder-chip:nth-child(even),
.vocab-chip:nth-child(even){background:var(--teal-soft);color:var(--teal-ink);
border-color:var(--teal-line)}
.lv-A1{background:#dcfce7;color:#166534;border-color:#86efac}
.lv-A2{background:var(--teal-soft);color:var(--teal-ink);border-color:var(--teal-line)}
.lv-B1{background:var(--amber-soft);color:var(--amber-ink);border-color:var(--amber-line)}
.lv-B2{background:#ffe4e6;color:#9f1239;border-color:#fda4af}
.lv-C1{background:var(--navy-soft);color:var(--navy2);border-color:var(--teal-line)}
:root[data-theme="dark"] .lv-A1{background:#14532d;color:#86efac;border-color:#166534}
:root[data-theme="dark"] .lv-B2{background:#4c0519;color:#fda4af;border-color:#881337}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .lv-A1{
background:#14532d;color:#86efac;border-color:#166534}
:root:not([data-theme="light"]) .lv-B2{background:#4c0519;color:#fda4af;border-color:#881337}}
/* ---- buttons: secondary = light teal chunky, ghost = warm white ---- */
.btn:not(.btn-amber),.back-btn,.pill-btn,.reset-btn,.detail-back,.ctl,
.chapter-nav button,.ex-pager button,.cw-nav button,.ladder-actions button,
.story-actions button,.mission-actions button,.p0-actions button,
.account-btn-ghost,.btn-listen,.btn-save,.vocab-save,.ladder-save,.cw-tools button{
background:var(--teal-soft);border:1.5px solid var(--teal-line);color:var(--teal-ink);
border-radius:16px;font-weight:900;box-shadow:0 3px 0 var(--teal-line);
transition:transform .08s,box-shadow .08s;min-height:48px}
.btn:not(.btn-amber):active,.back-btn:active,.pill-btn:active,.ctl:active,
.chapter-nav button:active,.ex-pager button:active{transform:translateY(2px);
box-shadow:0 1px 0 var(--teal-line)}
.btn-ghost,.rm-short button,.home-shortcuts button,.legal-close{
background:var(--surface);border:1.5px solid var(--line);color:var(--ink);
border-radius:16px;font-weight:900;box-shadow:0 3px 0 var(--line);min-height:48px}
.rm-short button:nth-child(odd),.home-shortcuts button:nth-child(odd){
background:var(--amber-soft);border-color:var(--amber-line);color:var(--amber-ink);
box-shadow:0 3px 0 var(--amber-line)}
/* tabs & segmented controls */
.tabs button,.tab,.sub-tabs button,.level-tabs button,.career-tabs button,
.telc-nav button,.fs-opts button,.rm-mins button,.cw-modes button,
.play-modes button,.role-filter button,.ladder-chips button,.story-picker button{
background:var(--surface);border:1.5px solid var(--line);color:var(--ink);
border-radius:14px;font-weight:800;min-height:44px;padding:8px 14px}
.tabs button.active,.tab.active,.sub-tabs button.active,.level-tabs button.active,
.career-tabs button.active,.telc-nav button.active,.fs-opts button.sel,
.fs-opts button.active,.rm-mins button.sel,.rm-mins button.active,
.cw-modes button.active,.play-modes button.active,.role-filter button.active,
.ladder-chips button.active,.story-picker button.active,.tabs .sel{
background:linear-gradient(150deg,#155e8a,#0c2a44);color:#fff;border-color:#0c2a44;
box-shadow:0 3px 0 #071a2c}
/* answer / option buttons */
.opt,.telc-opt,.ladder-opt,.story-choice,.token,.onboard-opt{
background:var(--surface);border:1.5px solid var(--line);color:var(--ink);
border-radius:16px;font-weight:800;box-shadow:0 3px 0 var(--line);min-height:52px}
.opt:active,.telc-opt:active,.ladder-opt:active,.story-choice:active,
.token:active{transform:translateY(2px);box-shadow:0 1px 0 var(--line)}
.opt.correct,.telc-opt.correct,.ladder-opt.correct,.feedback.ok{
background:#dcfce7;border-color:#22c55e;color:#14532d;box-shadow:0 3px 0 #22c55e}
.opt.wrong,.telc-opt.wrong,.ladder-opt.wrong,.feedback.err{
background:#ffe4e6;border-color:#f43f5e;color:#881337;box-shadow:0 3px 0 #f43f5e}
:root[data-theme="dark"] .opt.correct,:root[data-theme="dark"] .feedback.ok{
background:#14532d;color:#bbf7d0}
:root[data-theme="dark"] .opt.wrong,:root[data-theme="dark"] .feedback.err{
background:#4c0519;color:#fecdd3}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .opt.correct,
:root:not([data-theme="light"]) .feedback.ok{background:#14532d;color:#bbf7d0}
:root:not([data-theme="light"]) .opt.wrong,
:root:not([data-theme="light"]) .feedback.err{background:#4c0519;color:#fecdd3}}
.onboard-opt.selected,.token.sel,.opt.sel{
background:var(--amber-soft);border-color:var(--amber);color:var(--amber-ink);
box-shadow:0 3px 0 var(--amber)}
/* onboarding sits on the dark plan card: keep readable in light mode */
.today-card .onboard-opt,.gs-card .onboard-opt{
background:rgba(255,255,255,.10);border-color:rgba(255,255,255,.35);color:#fff;
box-shadow:none}
.today-card .onboard-opt small,.gs-card .onboard-opt small{color:#cfe3ef}
.today-card .onboard-opt.selected,.gs-card .onboard-opt.selected{
background:rgba(245,166,35,.25);border-color:var(--amber);color:#ffe9bd}
/* ---- inputs ---- */
input[type=text],input[type=search],input[type=email],select,textarea,
.account-input,.write-area,.telc-ta,.cw-search input{
background:var(--surface);border:1.5px solid var(--line);color:var(--ink);
border-radius:16px;min-height:52px;padding:12px 14px;font:inherit}
input:focus,select:focus,textarea:focus{outline:3px solid var(--teal-line);
border-color:var(--teal)}
input[type=checkbox],input[type=radio]{accent-color:var(--amber);
width:26px;height:26px}
/* ---- tables ---- */
table{border-collapse:separate;border-spacing:0;overflow:hidden;
border:1.5px solid var(--line);border-radius:16px;background:var(--surface)}
th{background:linear-gradient(150deg,#155e8a,#0c2a44);color:#fff;
padding:10px 8px;font-weight:900}
td{padding:9px 8px;border-top:1px solid var(--line);color:var(--ink)}
tr:nth-child(even) td{background:var(--surface2)}
/* ---- headings & section titles ---- */
h2,h3{color:var(--navy)}
:root[data-theme="dark"] h2,:root[data-theme="dark"] h3{color:var(--ink)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) h2,
:root:not([data-theme="light"]) h3{color:var(--ink)}}
.hero h1,.hero h2,.lesson-head h2,.rm-today h2,.gs-card h2,.today-card h2{color:#fff}
.section-sub,.mini,.hint,.sub{color:var(--muted)}
details{border-radius:20px}
details>summary{font-weight:900;color:var(--navy)}
:root[data-theme="dark"] details>summary{color:var(--ink)}
@media (prefers-color-scheme:dark){
:root:not([data-theme="light"]) details>summary{color:var(--ink)}}
/* ---- modal / legal ---- */
.legal-box{background:var(--surface);border-radius:24px;
border:1.5px solid var(--line);box-shadow:0 24px 60px rgba(12,42,68,.28)}
.legal-box h3{color:var(--teal-ink)}
/* ---- progress tracks ---- */
.bar,.today-progress,.rm-bar,.cw-progress,.story-progress,.ladder-prog,
.chapter-progress,.play-progress,.timerbar{
background:var(--surface2);border-radius:999px;overflow:hidden}
.bar>i,.today-progress i,.rm-bar i,.cw-progress i,.story-progress i,
.ladder-prog i,.chapter-progress i,.play-progress i{
background:linear-gradient(90deg,var(--teal),var(--amber));border-radius:999px}
.mission-card{background:linear-gradient(150deg,#0c2a44 0%,#0e4a63 55%,#0e7490 130%);
color:#fff;border:0;border-radius:24px;box-shadow:var(--shadow)}
.mission-card h2{color:#fff}
.mission-card .mission-chip{background:rgba(255,255,255,.14);color:#fff;
border-color:rgba(255,255,255,.35)}
.rm-today .rm-mins button{background:rgba(255,255,255,.10);color:#fff;
border-color:rgba(255,255,255,.35);box-shadow:none}
.rm-today .rm-mins button.sel{background:linear-gradient(180deg,#ffc53d,#f5a623);
color:#231600;border-color:#c77400;box-shadow:0 3px 0 #c77400}
.fs-opts{display:flex;flex-wrap:wrap;gap:8px}
.fs-opts button{padding:8px 10px;font-size:.92rem;flex:1 1 auto}
/* ---- bottom nav: label never clipped ---- */
.bnav{font-size:.74rem;padding:7px 1px 6px;min-width:0;white-space:nowrap}
.bnav span{white-space:nowrap}
.bottom-nav-inner{gap:2px;padding:6px}
"""

assert "</style>" in s
s = s.replace("</style>", CSS + "</style>", 1)
P.write_text(s, encoding="utf-8")
print("applied style-sample-v2")
