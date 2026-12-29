#!/usr/bin/env python3
"""Apply the approved style sample (Babbel warmth + Duolingo chunky buttons,
our navy/teal/amber identity) across the whole app. Idempotent.
Sample: ~/workspace/your_files/german-train-app/style-sample/today-{light,dark}-390.png
Approved by Mohammad Javad 2026-12-30 («اره عالیه»). Appearance + two
plain-language labels only; no content/logic changes."""
import pathlib, sys

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
if "style-sample-v1" in s:
    print("already applied"); sys.exit(0)

CSS = """
/* style-sample-v1: approved sample tokens, whole app */
/* ---- light: warm cream bg, warm white cards ---- */
:root{--bg:#f6f1e7;--surface:#fffdf8;--surface2:#f3ecdd;--ink:#14303f;--muted:#5d6b66;
--line:#e7ddcb;--navy:#0c2a44;--navy2:#155e8a;--amber:#f5a623;--amber-ink:#8a4d00;
--amber-soft:#fdf0d3;--teal:#0e7490;--chip:#f3ecdd;--radius:20px;
--shadow:0 10px 28px rgba(90,64,20,.12);--tab-sel-bg:#0c2a44;--tab-sel-ink:#fff}
body{background:radial-gradient(560px 300px at 110% -60px,rgba(14,116,144,.10),transparent 60%),
radial-gradient(520px 300px at -10% 120px,rgba(245,166,35,.12),transparent 60%),var(--bg)}
/* ---- dark: deep navy, warm-leaning surfaces ---- */
:root[data-theme="dark"]{--bg:#07141f;--surface:#0e2233;--surface2:#0a1c2b;--ink:#eef3f6;
--muted:#a7b8c2;--line:#1d3a4f;--chip:#12314a;--shadow:0 10px 28px rgba(0,0,0,.4)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
--bg:#07141f;--surface:#0e2233;--surface2:#0a1c2b;--ink:#eef3f6;--muted:#a7b8c2;
--line:#1d3a4f;--chip:#12314a;--shadow:0 10px 28px rgba(0,0,0,.4)}
:root:not([data-theme="light"]) body{background:var(--bg)}}
:root[data-theme="dark"] body{background:var(--bg)}
/* ---- headers: navy -> teal gradient ---- */
.hero,.lesson-head,.today-card,.rm-today,.gs-card{
background:linear-gradient(150deg,#0c2a44 0%,#0e4a63 55%,#0e7490 130%)}
/* ---- primary button: big amber, chunky bottom shadow ---- */
.btn-amber,.today-start,.rm-big{background:linear-gradient(180deg,#ffc53d,#f5a623);color:#231600;
border:0;border-radius:18px;font-weight:900;box-shadow:0 5px 0 #c77400,0 12px 22px rgba(199,116,0,.25);
transition:transform .08s,box-shadow .08s}
.btn-amber:active,.today-start:active,.rm-big:active{transform:translateY(3px);
box-shadow:0 2px 0 #c77400,0 6px 14px rgba(199,116,0,.25)}
/* ---- secondary button: light teal ---- */
.ctl{background:#e0f2f7;border:1.5px solid #a8d8e8;color:#0b556e;border-radius:16px;
font-weight:900;box-shadow:0 3px 0 #a8d8e8;transition:transform .08s,box-shadow .08s}
.ctl:active{transform:translateY(2px);box-shadow:0 1px 0 #a8d8e8}
.ctl.know{background:var(--green);border-color:var(--green);color:#fff;box-shadow:0 3px 0 #14663d}
:root[data-theme="dark"] .ctl{background:#0d3448;border-color:#1d5a73;color:#9fdcf2;box-shadow:0 3px 0 #1d5a73}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .ctl{
background:#0d3448;border-color:#1d5a73;color:#9fdcf2;box-shadow:0 3px 0 #1d5a73}}
/* ---- progress: teal -> amber ---- */
.bar>i,.today-progress i,.rm-bar i{background:linear-gradient(90deg,var(--teal),var(--amber))}
.bar,.rm-bar{background:var(--surface2)}
/* ---- cards & chips: fixed radius/spacing ---- */
.phrase-card,.hub-item,.rm-unit,.rm-lib,.progress-card,.career-card,.tools-card,
.write-card,.grammar-card,details,details.gs-details{border-radius:20px}
.hub-item{border-inline-start:5px solid var(--teal);box-shadow:0 6px 18px rgba(90,64,20,.08)}
.chip,.cw-chip,.rm-chip{border-radius:999px}
.rm-chip{padding:6px 14px;font-weight:700}
.rm-cell{border-radius:18px;background:rgba(255,255,255,.08)}
.phrase-card .art-pill.art-der{color:#1d4ed8}.phrase-card .art-pill.art-die{color:#be185d}.phrase-card .art-pill.art-das{color:#047857}
/* path chip looks like a button (sample: dashed amber) */
.rm-chip.rm-path{background:var(--amber-soft);border:1.5px dashed #e0a83c;color:var(--amber-ink);
font:inherit;font-weight:900;cursor:pointer;min-height:44px;padding:8px 16px}
:root[data-theme="dark"] .rm-chip.rm-path{background:#2e2410;color:#ffd27a;border-color:#8a6a1f}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .rm-chip.rm-path{
background:#2e2410;color:#ffd27a;border-color:#8a6a1f}}
/* ---- bottom nav: navy active pill, both themes (sample) ---- */
.bottom-nav-inner{border-radius:24px;border:1.5px solid var(--line)}
.bnav.active{background:linear-gradient(150deg,#155e8a,#0c2a44);color:#fff;border-radius:18px}
.bnav.active svg{stroke:#ffc53d}
:root[data-theme="dark"] .bnav.active{background:linear-gradient(150deg,#155e8a,#0c2a44);color:#fff}
:root[data-theme="dark"] .bnav.active svg{stroke:#ffc53d}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .bnav.active{
background:linear-gradient(150deg,#155e8a,#0c2a44);color:#fff}
:root:not([data-theme="light"]) .bnav.active svg{stroke:#ffc53d}}
"""

assert "</style>" in s
s = s.replace("</style>", CSS + "</style>", 1)

# ---- plain-language labels on Today card ----
old = """+'<span class="rm-chip">زنجیره: '+fa(state.streak||0)+' روز</span>"""
new = """+'<span class="rm-chip">روزهای پشت سر هم: '+fa(state.streak||0)+' روز</span>"""
assert old in s; s = s.replace(old, new)

old = """+'<div class="rm-cell"><b>مرور سررسیدشده</b><p>'+(due?fa(due)+' واژه و خطا امروز برگشته‌اند؛ اول همین‌ها.':'امروز موعدی نداری؛ خطاهای تازه خودکار اینجا برمی‌گردند.')+'</p>'"""
new = """+'<div class="rm-cell"><b>مرور امروز</b><p>'+(due?fa(due)+' واژه و جمله برای مرور آماده است؛ همان‌هایی که داری فراموش می‌کنی، خودشان برمی‌گردند.':'امروز چیزی برای مرور نداری؛ همان‌هایی که داری فراموش می‌کنی، خودشان برمی‌گردند.')+'</p>'"""
assert old in s; s = s.replace(old, new)

# path chip: button-like, goes to careers
old = """+(job?'<span class="rm-chip">لایه شغلی تو: '+esc(job)+'</span>':'<span class="rm-chip">شغلت را در برنامه امروز انتخاب کن تا مثال‌ها شغلی شوند</span>')"""
new = """+(job?'<button class="rm-chip rm-path" id="rmPath" type="button">مسیر تو: '+esc(job)+'</button>':'<button class="rm-chip rm-path" id="rmPath" type="button">مسیرت را انتخاب کن تا مثال‌ها برای تو شوند</button>')"""
assert old in s; s = s.replace(old, new)

old = """ $("rmContinue").onclick=function(){goNode(u.nodes[0][1]);};"""
new = """ $("rmContinue").onclick=function(){goNode(u.nodes[0][1]);};
 var rp=$("rmPath"); if(rp)rp.onclick=function(){var b=$("navCareers"); if(b)b.click();};"""
assert old in s; s = s.replace(old, new)

P.write_text(s, encoding="utf-8")
print("applied style-sample-v1")
