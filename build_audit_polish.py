#!/usr/bin/env python3
"""Audit polish v1 (2026-12-29): light-theme palette, Lucide icons (ISC),
article colours, vocab cards, overflow/table/tab fixes, bidi phrase fix.
Idempotent: re-running is a no-op."""
import pathlib

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
MARK = "/* audit-polish-v1 */"
if MARK in s:
    print("already applied")
    raise SystemExit

# --- bidi: latin phrase must keep internal punctuation / blanks / dashes ---
old_re = '    "("+LATIN+"(?:[ ]"+LATIN+")*:?)" +'
new_re = '''    "("+LATIN+"(?:(?:[ ]*(?:[,.;:?!…\\/()«»„“”'’-]|[–—]|___)+[ ]*|[ ]+)"+LATIN+")*(?:[.,!?…](?=$|[ ]))?)" +'''
assert old_re in s, "bidi regex anchor not found"
s = s.replace(old_re, new_re, 1)

CSS = """
/* audit-polish-v1 */
/* ---- light theme: distinct roles, not one cream ---- */
:root{--bg:#edf2f7;--surface:#ffffff;--surface2:#e6eff7;--ink:#0f2233;--muted:#49657c;--line:#c9d9e8;--navy:#0c2a44;--navy2:#155e8a;--amber:#f59e0b;--amber-ink:#8a4d00;--amber-soft:#fef0c7;--teal:#0e7490;--chip:#dcebf5;--shadow:0 10px 28px rgba(12,42,68,.13);--tab-sel-bg:#0c2a44;--tab-sel-ink:#fff}
body{background:radial-gradient(560px 300px at 110% -60px,rgba(14,116,144,.16),transparent 60%),radial-gradient(520px 300px at -10% 120px,rgba(245,158,11,.14),transparent 60%),var(--bg)}
:root[data-theme="dark"] body{background:var(--bg)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) body{background:var(--bg)}}
.lesson-head,.today-card{background:linear-gradient(150deg,#155e8a,#0c2a44 58%,#0e7490 135%)}
.hub-item{background:var(--surface);border:1.5px solid var(--line);border-inline-start:5px solid var(--teal);box-shadow:0 6px 18px rgba(12,42,68,.08)}
.hub-item b{color:var(--navy)}
:root[data-theme="dark"] .hub-item b{color:var(--ink)}
.btn-amber,.today-start{background:linear-gradient(135deg,#fbbf24,#f59e0b);color:#231600}
.bar>i,.today-progress i{background:linear-gradient(90deg,var(--teal),var(--amber))}
.levels span.on,.chip[aria-pressed="true"],.cw-chip.active{background:var(--teal);border-color:var(--teal);color:#fff}
.gs-card{background:linear-gradient(155deg,#0e7490,#0c2a44 72%);border:1px solid rgba(255,255,255,.22)}
.gs-tag{background:var(--amber);color:#231600}
.bottom-nav-inner{background:color-mix(in srgb,var(--surface) 96%,transparent);border:1.5px solid var(--line)}
.bnav.active{background:linear-gradient(135deg,#155e8a,#0c2a44);color:#fff}
.bnav.active svg{stroke:#fbbf24}
:root[data-theme="dark"] .bnav.active{background:var(--amber);color:#231600}
:root[data-theme="dark"] .bnav.active svg{stroke:#231600}
/* ---- overflow guards ---- */
html,body{overflow-x:clip}
img,svg,video{max-width:100%}
.wrap,.p0-card,.phrase-card,.detail-box,.gs-card,.write-card,.progress-card,.tools-card,.grammar-card,.career-card,.news-card{max-width:100%;box-sizing:border-box;overflow-wrap:break-word}
.de{overflow-wrap:anywhere}
table{display:table;width:100%;max-width:100%;table-layout:fixed;border-collapse:collapse;font-size:.82rem;line-height:1.55;direction:ltr;text-align:left}
td:first-child{width:auto!important}
td,th{padding:7px 4px;overflow-wrap:break-word;word-break:normal;hyphens:none;vertical-align:top;font-size:.82rem!important;line-height:1.55;text-align:left}
pre{white-space:pre-wrap;overflow-wrap:anywhere}
/* ---- details summary: clear button, not dashed empty box ---- */
details,details.gs-details{border:1.5px solid var(--line);background:var(--surface);border-radius:16px;padding:8px 12px}
details>summary,details.gs-details>summary{display:flex;align-items:center;justify-content:space-between;gap:10px;background:var(--surface2);border:1.5px solid var(--line);border-radius:12px;padding:10px 14px;font-weight:900;color:var(--navy);min-height:48px;list-style:none}
:root[data-theme="dark"] details>summary{color:var(--ink)}
details>summary::-webkit-details-marker{display:none}
details>summary::after{content:"";flex:0 0 auto;width:9px;height:9px;border-inline-end:2.5px solid var(--teal);border-bottom:2.5px solid var(--teal);transform:rotate(45deg);transition:transform .2s;margin-inline-end:4px}
details[open]>summary::after{transform:rotate(225deg)}
details[open]>summary{margin-bottom:10px}
/* ---- tabs: no clipped label ---- */
.tabs .tab,.career-tabs button{padding-inline:4px;font-size:.92rem;white-space:normal;line-height:1.45;min-width:0;overflow-wrap:break-word}
/* ---- German options left-aligned LTR ---- */
.opt .de{display:block;text-align:left}
.opt{text-align:inherit}
/* ---- vocab cards + article colours (both themes) ---- */
.phrase-card{background:var(--surface);border:1.5px solid var(--line);border-radius:16px;box-shadow:0 5px 16px rgba(12,42,68,.07)}
.art{font-weight:900}
.art-der{color:#1d4ed8}.art-die{color:#be185d}.art-das{color:#047857}
:root[data-theme="dark"] .art-der{color:#7db4ff}
:root[data-theme="dark"] .art-die{color:#ff8fbf}
:root[data-theme="dark"] .art-das{color:#4ade9e}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .art-der{color:#7db4ff}:root:not([data-theme="light"]) .art-die{color:#ff8fbf}:root:not([data-theme="light"]) .art-das{color:#4ade9e}}
.phrase-card .art-pill{display:inline-block;padding:0 9px;border-radius:999px;line-height:1.7}
.phrase-card .art-pill.art-der{background:#dbeafe}.phrase-card .art-pill.art-die{background:#fce7f3}.phrase-card .art-pill.art-das{background:#d1fae5}
:root[data-theme="dark"] .phrase-card .art-pill.art-der{background:#1e3a5f}
:root[data-theme="dark"] .phrase-card .art-pill.art-die{background:#4a1f38}
:root[data-theme="dark"] .phrase-card .art-pill.art-das{background:#123c2c}
button[data-dspeak],.btn-listen{background:#e0f2f7!important;border:1.5px solid #7fc4d8!important;color:#0b556e!important;font-weight:900}
button[data-dsave],.btn-save{background:#fef0c7!important;border:1.5px solid #f0c35c!important;color:#8a4d00!important;font-weight:900}
:root[data-theme="dark"] button[data-dspeak],:root[data-theme="dark"] .btn-listen{background:#123a4a!important;color:#9fdcf2!important;border-color:#2b6b84!important}
:root[data-theme="dark"] button[data-dsave],:root[data-theme="dark"] .btn-save{background:#3a2d10!important;color:#ffd27a!important;border-color:#8a6a1f!important}
/* ---- lucide icons ---- */
.ico{display:inline-flex;align-items:center;justify-content:center;flex:0 0 auto;vertical-align:-3px}
.ico svg{width:19px;height:19px;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
button .ico{margin-inline-end:6px}
.hub-ico{display:inline-grid;place-items:center;width:38px;height:38px;border-radius:12px;background:linear-gradient(135deg,var(--teal),var(--navy2));color:#fff;margin-bottom:8px}
.hub-ico svg{width:21px;height:21px;stroke:#fff;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.bnav svg{stroke-width:2}

.legal-links{display:flex;gap:10px;flex-wrap:wrap;margin:22px 0 8px}
.legal-links button{flex:1;min-height:48px;border-radius:14px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink);font:inherit;font-weight:900;cursor:pointer}
.legal-modal{position:fixed;inset:0;z-index:200;background:rgba(8,20,32,.55);display:none;align-items:flex-end;justify-content:center}
.legal-modal.open{display:flex}
.legal-box{background:var(--surface);color:var(--ink);width:min(640px,100%);max-height:88vh;overflow:auto;border-radius:22px 22px 0 0;padding:22px 20px 30px;line-height:1.95}
.legal-box h3{margin:0 0 10px;font-size:1.3rem}
.legal-box h4{margin:18px 0 6px;color:var(--teal)}
.legal-box ul{margin:6px 0;padding-inline-start:20px}
.legal-close{float:left;width:44px;height:44px;border-radius:12px;border:1.5px solid var(--line);background:var(--surface2);color:var(--ink);font-size:1.05rem;cursor:pointer}
"""

JS = r"""
<script>
/* audit-polish-v1: Lucide icons (ISC, lucide.dev), article colours, vocab buttons */
(function(){
"use strict";
var ICONS = __ICONS__;
function ico(name){ return '<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24">'+(ICONS[name]||"")+'</svg></span>'; }
var NAV={navHome:"home",navCareers:"briefcase-business",navCourse:"route",navPractice:"target",navPremium:"crown"};
Object.keys(NAV).forEach(function(id){
  var b=document.getElementById(id); if(!b) return;
  var svg=b.querySelector("svg"); if(svg) svg.innerHTML=ICONS[NAV[id]];
});
var EMOJI={"🔊":"volume-2","🐢":"turtle","▶":"play","✓":"check","✅":"circle-check","❌":"circle-x","🔒":"lock","🎤":"mic","⏱":"timer","⏱️":"timer","👁":"eye","👁️":"eye","🙈":"eye-off","＋":"plus","🔥":"flame","⭐":"star","🏆":"trophy","⚡":"zap","💡":"lightbulb","🎧":"headphones","🔖":"bookmark","📌":"bookmark"};
var HUB={queueHub:"sparkles",smartHub:"route",batchHub:"layers",missionHub:"target",storyHub:"book-open",ladderHub:"layers",p0HubSpeak:"mic",telcHub:"graduation-cap",dictHub:"languages"};
var HUBGO={newsOpen:"newspaper",dailyBtn:"zap",navGrammar:"book-open",navWriting:"pen-line",navPair:"users",navJobs:"briefcase-business",reviewBtn:"rotate-ccw"};
if(window.ICON_MOON!==undefined){
  window.ICON_MOON='<svg viewBox="0 0 24 24">'+ICONS.moon+'</svg>';
  window.ICON_SUN='<svg viewBox="0 0 24 24">'+ICONS.sun+'</svg>';
  if(window.renderThemeToggle) try{ window.renderThemeToggle(); }catch(e){}
}
function decorate(root){
  root.querySelectorAll(".back-btn:not([data-ico-done])").forEach(function(b){
    b.dataset.icoDone="1";
    b.innerHTML=ico("arrow-right")+"<span>"+b.textContent.replace(/^\s*→\s*/,"").trim()+"</span>";
  });
  root.querySelectorAll("button:not([data-emo-done])").forEach(function(b){
    if(b.closest(".bottom-nav")) return;
    var walker=document.createTreeWalker(b,NodeFilter.SHOW_TEXT),nodes=[],n;
    while((n=walker.nextNode())) nodes.push(n);
    var changed=false;
    nodes.forEach(function(node){
      var text=node.nodeValue, html=null;
      Object.keys(EMOJI).forEach(function(e){
        if(text.indexOf(e)>-1){
          if(html===null) html=text.replace(/&/g,"&amp;").replace(/</g,"&lt;");
          html=html.split(e).join(ico(EMOJI[e])); changed=true;
        }
      });
      if(html!==null){
        var span=document.createElement("span"); span.innerHTML=html;
        node.parentNode.replaceChild(span,node);
      }
    });
    if(changed) b.dataset.emoDone="1";
    var bt=(b.textContent||"").trim();
    if(/^گوش کن|آهسته گوش کن|شنیدن|تلفظ/.test(bt) && !b.dataset.dsave) b.classList.add("btn-listen");
    if(/ذخیره در مرور/.test(bt)) b.classList.add("btn-save");
  });
  root.querySelectorAll(".hub-item:not([data-hub-ico])").forEach(function(b){
    var name=HUB[b.id]||HUBGO[b.dataset.go]; if(!name) return;
    b.dataset.hubIco="1";
    var s=document.createElement("span"); s.className="hub-ico"; s.setAttribute("aria-hidden","true");
    s.innerHTML='<svg viewBox="0 0 24 24">'+ICONS[name]+'</svg>';
    b.insertBefore(s,b.firstChild);
  });
  ["batchBody","queueBody"].forEach(function(id){
    var body=document.getElementById(id); if(!body) return;
    var card=body.querySelector(".gs-card");
    if(card){
      var wrap=card.parentElement, prev=wrap.previousElementSibling;
      if(prev && prev.tagName==="P" && prev.previousElementSibling && prev.previousElementSibling.tagName==="H3"){
        prev.before(wrap);
      }
    }
  });
}
var ART=/\b(der|die|das|Der|Die|Das)(?=\s+[A-ZÄÖÜ])/g;
function colorArticles(root){
  var walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){
    var p=n.parentElement;
    if(!p||["SCRIPT","STYLE","TEXTAREA","INPUT","SELECT","OPTION","SVG"].indexOf(p.tagName)>-1) return NodeFilter.FILTER_REJECT;
    if(p.closest(".art")) return NodeFilter.FILTER_REJECT;
    return NodeFilter.FILTER_ACCEPT;
  }});
  var nodes=[],n;
  while((n=walker.nextNode())){ if(ART.test(n.nodeValue)) nodes.push(n); ART.lastIndex=0; }
  nodes.forEach(function(node){
    var text=node.nodeValue, frag=document.createDocumentFragment(), last=0, m;
    ART.lastIndex=0;
    while((m=ART.exec(text))){
      if(m.index>last) frag.appendChild(document.createTextNode(text.slice(last,m.index)));
      var sp=document.createElement("span");
      sp.className="art art-"+m[1].toLowerCase()+((m.index===0||/^\s*$/.test(text.slice(0,m.index))||/[/·]\s*$/.test(text.slice(0,m.index)))?" art-pill":""); sp.textContent=m[1];
      frag.appendChild(sp);
      last=m.index+m[1].length;
    }
    if(last<text.length) frag.appendChild(document.createTextNode(text.slice(last)));
    node.parentNode.replaceChild(frag,node);
  });
}

/* privacy + licences pages (Cafe Bazaar / Myket readiness) */
var LEGAL={
privacy:{title:"حریم خصوصی",body:
"<p>این صفحه ساده و دقیق می‌گوید چه داده‌ای گرفته می‌شود و چه داده‌ای گرفته نمی‌شود.</p>"
+"<h4>چه داده‌ای گرفته می‌شود؟</h4><ul>"
+"<li><b>ایمیل، فقط برای ورود:</b> اگر وارد حساب شوی، ایمیلت برای فرستادن کد ورود شش‌رقمی استفاده می‌شود. رمز عبور ساخته یا ذخیره نمی‌شود.</li>"
+"<li><b>پیشرفت یادگیری:</b> درس‌های انجام‌شده، واژه‌های ذخیره‌شده، مرور و امتیازت اول روی همین مرورگر/گوشی ذخیره می‌شود. اگر وارد حساب شده باشی، همین پیشرفت برای همگام‌سازی روی سرور ما هم نگه داشته می‌شود تا روی دستگاه دیگر هم داشته باشیش.</li>"
+"<li><b>نشست ورود:</b> برای اینکه وارد بمانی، یک نشانه ورود روی دستگاهت نگه داشته می‌شود.</li></ul>"
+"<h4>چه داده‌ای گرفته نمی‌شود؟</h4><ul>"
+"<li>مخاطبین، مکان، فایل‌ها، پیامک و عکس‌هایت گرفته نمی‌شود.</li>"
+"<li>اطلاعات کارت بانکی داخل اپ گرفته یا ذخیره نمی‌شود؛ پرداخت هنوز فعال نیست.</li>"
+"<li>میکروفون فقط وقتی خودت دکمه ضبط را بزنی و اجازه بدهی فعال می‌شود و صدایت روی سرور ما ذخیره نمی‌شود.</li>"
+"<li>داده‌ات فروخته نمی‌شود و برای تبلیغات استفاده نمی‌شود.</li></ul>"
+"<h4>حذف حساب و داده</h4><p>اگر وارد حساب شده‌ای، در کارت «حساب کاربری تو» دکمه «حذف حساب و داده‌های سرور» هست؛ با آن حسابت و داده سرور پاک می‌شود. پیشرفت روی همین مرورگر می‌ماند تا خودت پاکش کنی؛ از بخش پشتیبان هم می‌توانی قبل از حذف، نسخه‌ای از پیشرفتت بگیری.</p>"
+"<h4>تماس</h4><p>برای پرسش درباره حریم خصوصی، از ایمیل پشتیبانی درج‌شده در صفحه رسمی اپ در فروشگاه یا سایت majidizahed.cv پیام بده.</p>"},
licenses:{title:"منابع و مجوزها",body:
"<p>متن درس‌ها، مثال‌ها، تمرین‌ها و داستان‌های این اپ برای همین اپ نوشته شده‌اند و اصل‌اند. منابع بیرونی فقط برای تعیین سرفصل، سطح‌بندی و قالب تمرین بررسی شده‌اند؛ متن کتاب یا سایت دیگری کپی نشده است.</p>"
+"<h4>آزمون‌ها</h4><p>بخش telc یک شبیه‌ساز تمرینی غیررسمی است و وابسته به مؤسسه telc یا Goethe نیست؛ سؤال‌هایش اصل و ساخته همین اپ‌اند.</p>"
+"<h4>فونت‌ها</h4><ul><li>وزیرمتن (Vazirmatn) — مجوز SIL Open Font License 1.1</li><li>دستخط (Dastkhat) — مجوز SIL Open Font License 1.1</li></ul>"
+"<h4>آیکون‌ها</h4><p>آیکون‌های رابط از مجموعه Lucide هستند — مجوز ISC. آیکون‌ها داخل خود اپ جاسازی شده‌اند و از سرور بیرونی بارگذاری نمی‌شوند.</p>"
+"<h4>دسترسی‌ها</h4><p>اپ فقط به اینترنت نیاز دارد (برای ورود با ایمیل و همگام‌سازی پیشرفت). دسترسی دیگری گرفته نمی‌شود؛ میکروفون فقط با زدن دکمه ضبط و اجازه خودت.</p>"}
};
function openLegal(key){
  var m=document.getElementById("legalModal");
  if(!m){
    m=document.createElement("div"); m.id="legalModal"; m.className="legal-modal";
    m.innerHTML='<div class="legal-box" role="dialog" aria-modal="true"><button type="button" class="legal-close" aria-label="بستن">✕</button><h3 id="legalTitle"></h3><div id="legalBody"></div></div>';
    document.body.appendChild(m);
    m.addEventListener("click",function(e){ if(e.target===m||e.target.closest(".legal-close")) m.classList.remove("open"); });
  }
  document.getElementById("legalTitle").textContent=LEGAL[key].title;
  document.getElementById("legalBody").innerHTML=LEGAL[key].body;
  m.classList.add("open");
}
function legalButtons(){
  var home=document.getElementById("homeView");
  if(home && !document.getElementById("legalLinks")){
    var d=document.createElement("div"); d.id="legalLinks"; d.className="legal-links";
    d.innerHTML='<button type="button" data-legal="privacy">حریم خصوصی</button><button type="button" data-legal="licenses">منابع و مجوزها</button>';
    (home.querySelector(".wrap")||home).appendChild(d);
  }
  var pd=document.getElementById("premiumDetail");
  if(pd && pd.innerHTML && !pd.querySelector("[data-legal]")){
    var d2=document.createElement("div"); d2.className="legal-links";
    d2.innerHTML='<button type="button" data-legal="privacy">حریم خصوصی</button><button type="button" data-legal="licenses">منابع و مجوزها</button>';
    pd.appendChild(d2);
  }
}
document.addEventListener("click",function(e){
  var b=e.target.closest("[data-legal]"); if(b) openLegal(b.dataset.legal);
});

var busy=false;
function run(){
  if(busy) return; busy=true;
  try{ decorate(document.body); colorArticles(document.body); legalButtons(); }catch(e){}
  busy=false;
}
run();
var pending=false;
new MutationObserver(function(){
  if(busy||pending) return; pending=true;
  requestAnimationFrame(function(){ pending=false; run(); });
}).observe(document.body,{childList:true,subtree:true});
})();
</script>
"""
JS = JS.replace("__ICONS__", '{"home": "<svg class=\\"lucide lucide-home\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8\\" /> <path d=\\"M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z\\" />", "briefcase-business": "<svg class=\\"lucide lucide-briefcase-business\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M12 12h.01\\" /> <path d=\\"M16 6V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2\\" /> <path d=\\"M22 13a18.15 18.15 0 0 1-20 0\\" /> <rect width=\\"20\\" height=\\"14\\" x=\\"2\\" y=\\"6\\" rx=\\"2\\" />", "route": "<svg class=\\"lucide lucide-route\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M9 5h8.5a1 1 0 0 1 0 7h-11a1 1 0 0 0 0 7H15\\" /> <circle cx=\\"18\\" cy=\\"19\\" r=\\"3\\" /> <circle cx=\\"6\\" cy=\\"5\\" r=\\"3\\" />", "target": "<svg class=\\"lucide lucide-target\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <circle cx=\\"12\\" cy=\\"12\\" r=\\"10\\" /> <circle cx=\\"12\\" cy=\\"12\\" r=\\"6\\" /> <circle cx=\\"12\\" cy=\\"12\\" r=\\"2\\" />", "crown": "<svg class=\\"lucide lucide-crown\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M11.562 3.266a.5.5 0 0 1 .876 0L15.39 8.87a1 1 0 0 0 1.516.294L21.183 5.5a.5.5 0 0 1 .798.519l-2.834 10.246a1 1 0 0 1-.956.734H5.81a1 1 0 0 1-.957-.734L2.02 6.02a.5.5 0 0 1 .798-.519l4.276 3.664a1 1 0 0 0 1.516-.294z\\" /> <path d=\\"M5 21h14\\" />", "moon": "<svg class=\\"lucide lucide-moon\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M20.985 12.486a9 9 0 1 1-9.473-9.472c.405-.022.617.46.402.803a6 6 0 0 0 8.268 8.268c.344-.215.825-.004.803.401\\" />", "sun": "<svg class=\\"lucide lucide-sun\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <circle cx=\\"12\\" cy=\\"12\\" r=\\"4\\" /> <path d=\\"M12 2v2\\" /> <path d=\\"M12 20v2\\" /> <path d=\\"m4.93 4.93 1.41 1.41\\" /> <path d=\\"m17.66 17.66 1.41 1.41\\" /> <path d=\\"M2 12h2\\" /> <path d=\\"M20 12h2\\" /> <path d=\\"m6.34 17.66-1.41 1.41\\" /> <path d=\\"m19.07 4.93-1.41 1.41\\" />", "volume-2": "<svg class=\\"lucide lucide-volume-2\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M11 4.702a.705.705 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298z\\" /> <path d=\\"M16 9a5 5 0 0 1 0 6\\" /> <path d=\\"M19.364 18.364a9 9 0 0 0 0-12.728\\" />", "bookmark-plus": "<svg class=\\"lucide lucide-bookmark-plus\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M12 7v6\\" /> <path d=\\"M15 10H9\\" /> <path d=\\"M17 3a2 2 0 0 1 2 2v15a1 1 0 0 1-1.496.868l-4.512-2.578a2 2 0 0 0-1.984 0l-4.512 2.578A1 1 0 0 1 5 20V5a2 2 0 0 1 2-2z\\" />", "play": "<svg class=\\"lucide lucide-play\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M5 5a2 2 0 0 1 3.008-1.728l11.997 6.998a2 2 0 0 1 .003 3.458l-12 7A2 2 0 0 1 5 19z\\" />", "check": "<svg class=\\"lucide lucide-check\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M20 6 9 17l-5-5\\" />", "x": "<svg class=\\"lucide lucide-x\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M18 6 6 18\\" /> <path d=\\"m6 6 12 12\\" />", "arrow-right": "<svg class=\\"lucide lucide-arrow-right\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M5 12h14\\" /> <path d=\\"m12 5 7 7-7 7\\" />", "chevron-down": "<svg class=\\"lucide lucide-chevron-down\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"m6 9 6 6 6-6\\" />", "lock": "<svg class=\\"lucide lucide-lock\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <rect width=\\"18\\" height=\\"11\\" x=\\"3\\" y=\\"11\\" rx=\\"2\\" ry=\\"2\\" /> <path d=\\"M7 11V7a5 5 0 0 1 10 0v4\\" />", "mic": "<svg class=\\"lucide lucide-mic\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M12 19v3\\" /> <path d=\\"M19 10v2a7 7 0 0 1-14 0v-2\\" /> <rect x=\\"9\\" y=\\"2\\" width=\\"6\\" height=\\"13\\" rx=\\"3\\" />", "timer": "<svg class=\\"lucide lucide-timer\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <line x1=\\"10\\" x2=\\"14\\" y1=\\"2\\" y2=\\"2\\" /> <line x1=\\"12\\" x2=\\"15\\" y1=\\"14\\" y2=\\"11\\" /> <circle cx=\\"12\\" cy=\\"14\\" r=\\"8\\" />", "eye": "<svg class=\\"lucide lucide-eye\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0\\" /> <circle cx=\\"12\\" cy=\\"12\\" r=\\"3\\" />", "eye-off": "<svg class=\\"lucide lucide-eye-off\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M10.733 5.076a10.744 10.744 0 0 1 11.205 6.575 1 1 0 0 1 0 .696 10.8 10.8 0 0 1-1.444 2.49\\" /> <path d=\\"M14.084 14.158a3 3 0 0 1-4.242-4.242\\" /> <path d=\\"M17.479 17.499a10.75 10.75 0 0 1-15.417-5.151 1 1 0 0 1 0-.696 10.75 10.75 0 0 1 4.446-5.143\\" /> <path d=\\"m2 2 20 20\\" />", "turtle": "<svg class=\\"lucide lucide-turtle\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"m12 10 2 4v3a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1v-3a8 8 0 1 0-16 0v3a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1v-3l2-4z\\" /> <path d=\\"M4.82 7.9 8 10\\" /> <path d=\\"M15.18 7.9 12 10\\" /> <path d=\\"M16.93 10H20a2 2 0 0 1 0 4H2\\" />", "flame": "<svg class=\\"lucide lucide-flame\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M12 3q1 4 4 6.5t3 5.5a1 1 0 0 1-14 0 5 5 0 0 1 1-3 1 1 0 0 0 5 0c0-2-1.5-3-1.5-5q0-2 2.5-4\\" />", "star": "<svg class=\\"lucide lucide-star\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.12 2.12 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.12 2.12 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.12 2.12 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.12 2.12 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.12 2.12 0 0 0 1.597-1.16z\\" />", "sparkles": "<svg class=\\"lucide lucide-sparkles\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M11.017 2.814a1 1 0 0 1 1.966 0l1.051 5.558a2 2 0 0 0 1.594 1.594l5.558 1.051a1 1 0 0 1 0 1.966l-5.558 1.051a2 2 0 0 0-1.594 1.594l-1.051 5.558a1 1 0 0 1-1.966 0l-1.051-5.558a2 2 0 0 0-1.594-1.594l-5.558-1.051a1 1 0 0 1 0-1.966l5.558-1.051a2 2 0 0 0 1.594-1.594z\\" /> <path d=\\"M20 2v4\\" /> <path d=\\"M22 4h-4\\" /> <circle cx=\\"4\\" cy=\\"20\\" r=\\"2\\" />", "book-open": "<svg class=\\"lucide lucide-book-open\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M12 5v16\\" /> <path d=\\"M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z\\" />", "graduation-cap": "<svg class=\\"lucide lucide-graduation-cap\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z\\" /> <path d=\\"M22 10v6\\" /> <path d=\\"M6 12.5V16a6 3 0 0 0 12 0v-3.5\\" />", "message-circle": "<svg class=\\"lucide lucide-message-circle\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719\\" />", "newspaper": "<svg class=\\"lucide lucide-newspaper\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M15 18h-5\\" /> <path d=\\"M18 14h-8\\" /> <path d=\\"M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-4 0v-9a2 2 0 0 1 2-2h2\\" /> <rect width=\\"8\\" height=\\"4\\" x=\\"10\\" y=\\"6\\" rx=\\"1\\" />", "headphones": "<svg class=\\"lucide lucide-headphones\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3\\" />", "bookmark": "<svg class=\\"lucide lucide-bookmark\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M17 3a2 2 0 0 1 2 2v15a1 1 0 0 1-1.496.868l-4.512-2.578a2 2 0 0 0-1.984 0l-4.512 2.578A1 1 0 0 1 5 20V5a2 2 0 0 1 2-2z\\" />", "rotate-ccw": "<svg class=\\"lucide lucide-rotate-ccw\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8\\" /> <path d=\\"M3 3v5h5\\" />", "shuffle": "<svg class=\\"lucide lucide-shuffle\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"m18 14 4 4-4 4\\" /> <path d=\\"m18 2 4 4-4 4\\" /> <path d=\\"M2 18h1.973a4 4 0 0 0 3.3-1.7l5.454-8.6a4 4 0 0 1 3.3-1.7H22\\" /> <path d=\\"M2 6h1.972a4 4 0 0 1 3.6 2.2\\" /> <path d=\\"M22 18h-6.041a4 4 0 0 1-3.3-1.8l-.359-.45\\" />", "lightbulb": "<svg class=\\"lucide lucide-lightbulb\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5\\" /> <path d=\\"M9 18h6\\" /> <path d=\\"M10 22h4\\" />", "trophy": "<svg class=\\"lucide lucide-trophy\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M10 14.66V17a1 1 0 0 1-1 1 2 2 0 0 0-2 2v2\\" /> <path d=\\"M14 14.66V17a1 1 0 0 0 1 1 2 2 0 0 1 2 2v2\\" /> <path d=\\"M17.916 10H19.5A2.5 2.5 0 0 0 22 7.5V5a1 1 0 0 0-1-1h-3\\" /> <path d=\\"M4 22h16\\" /> <path d=\\"M6 9a6 6 0 0 0 12 0V3a1 1 0 0 0-1-1H7a1 1 0 0 0-1 1z\\" /> <path d=\\"M6.084 10H4.5A2.5 2.5 0 0 1 2 7.5V5a1 1 0 0 1 1-1h3\\" />", "zap": "<svg class=\\"lucide lucide-zap\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M15.914 4a1.5 1.5 0 0 0-2.474-1.561l-9 9A1.5 1.5 0 0 0 5.5 14h4.002a.5.5 0 0 1 .471.666L8.086 20a1.5 1.5 0 0 0 2.475 1.56l9-9A1.5 1.5 0 0 0 18.5 10h-3.997a.5.5 0 0 1-.472-.667z\\" />", "layers": "<svg class=\\"lucide lucide-layers\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z\\" /> <path d=\\"M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 12\\" /> <path d=\\"M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 17\\" />", "languages": "<svg class=\\"lucide lucide-languages\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"m5 8 6 6\\" /> <path d=\\"m4 14 6-6 2-3\\" /> <path d=\\"M2 5h12\\" /> <path d=\\"M7 2h1\\" /> <path d=\\"m22 22-5-10-5 10\\" /> <path d=\\"M14 18h6\\" />", "pen-line": "<svg class=\\"lucide lucide-pen-line\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M13 21h8\\" /> <path d=\\"M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z\\" />", "users": "<svg class=\\"lucide lucide-users\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2\\" /> <path d=\\"M16 3.128a4 4 0 0 1 0 7.744\\" /> <path d=\\"M22 21v-2a4 4 0 0 0-3-3.87\\" /> <circle cx=\\"9\\" cy=\\"7\\" r=\\"4\\" />", "circle-check": "<svg class=\\"lucide lucide-circle-check\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <circle cx=\\"12\\" cy=\\"12\\" r=\\"10\\" /> <path d=\\"m16 9-5.5 5.5L8 12\\" />", "circle-x": "<svg class=\\"lucide lucide-circle-x\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <circle cx=\\"12\\" cy=\\"12\\" r=\\"10\\" /> <path d=\\"m15 9-6 6\\" /> <path d=\\"m9 9 6 6\\" />", "plus": "<svg class=\\"lucide lucide-plus\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M5 12h14\\" /> <path d=\\"M12 5v14\\" />", "calendar-check": "<svg class=\\"lucide lucide-calendar-check\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M8 2v3\\" /> <path d=\\"M16 2v3\\" /> <rect x=\\"3\\" y=\\"3\\" width=\\"18\\" height=\\"18\\" rx=\\"2\\" /> <path d=\\"M3 9h18\\" /> <path d=\\"m9 15 2 2 4-4\\" />", "dumbbell": "<svg class=\\"lucide lucide-dumbbell\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M17.596 12.768a2 2 0 1 0 2.829-2.829l-1.768-1.767a2 2 0 0 0 2.828-2.829l-2.828-2.828a2 2 0 0 0-2.829 2.828l-1.767-1.768a2 2 0 1 0-2.829 2.829z\\" /> <path d=\\"m2.5 21.5 1.4-1.4\\" /> <path d=\\"m20.1 3.9 1.4-1.4\\" /> <path d=\\"M5.343 21.485a2 2 0 1 0 2.829-2.828l1.767 1.768a2 2 0 1 0 2.829-2.829l-6.364-6.364a2 2 0 1 0-2.829 2.829l1.768 1.767a2 2 0 0 0-2.828 2.829z\\" /> <path d=\\"m9.6 14.4 4.8-4.8\\" />", "list-checks": "<svg class=\\"lucide lucide-list-checks\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M13 5h8\\" /> <path d=\\"M13 12h8\\" /> <path d=\\"M13 19h8\\" /> <path d=\\"m3 17 2 2 4-4\\" /> <path d=\\"m3 7 2 2 4-4\\" />", "wallet": "<svg class=\\"lucide lucide-wallet\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1\\" /> <path d=\\"M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4\\" />", "settings": "<svg class=\\"lucide lucide-settings\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"M9.671 4.136a2.34 2.34 0 0 1 4.659 0 2.34 2.34 0 0 0 3.319 1.915 2.34 2.34 0 0 1 2.33 4.033 2.34 2.34 0 0 0 0 3.831 2.34 2.34 0 0 1-2.33 4.033 2.34 2.34 0 0 0-3.319 1.915 2.34 2.34 0 0 1-4.659 0 2.34 2.34 0 0 0-3.32-1.915 2.34 2.34 0 0 1-2.33-4.033 2.34 2.34 0 0 0 0-3.831A2.34 2.34 0 0 1 6.35 6.051a2.34 2.34 0 0 0 3.319-1.915\\" /> <circle cx=\\"12\\" cy=\\"12\\" r=\\"3\\" />"}')

# subscription wording: fixed-term access, no auto-renew promise
s = s.replace(
  "<h3>اشتراک</h3><p>ادامه همه مسیرها، مجموعه‌های کامل telc B2 و ابزار عمیق با اشتراک باز می‌شود؛ بدون تمدید خودکار و بدون قفل‌شدن پیشرفت قبلی. پرداخت آنلاین به‌زودی فعال می‌شود و قیمت نهایی همان‌جا شفاف نمایش داده خواهد شد.</p>",
  "<h3>دسترسی ۳۰ یا ۹۰ روزه</h3><p>ادامه همه مسیرها، مجموعه‌های کامل telc B2 و ابزار عمیق با «دسترسی ۳۰ روزه» یا «دسترسی ۹۰ روزه» باز می‌شود. تمدید خودکار نیست: بعد از پایان مدت، اگر خواستی خودت دوباره دسترسی می‌گیری و پیشرفتت قفل یا حذف نمی‌شود. پرداخت هنوز فعال نیست؛ وقتی فعال شود قیمت نهایی پیش از پرداخت شفاف نمایش داده می‌شود.</p>", 1)


# premium page (landing renderer): fixed-term access wording + truthful account text
for old,new in [
 ("رایگان و اشتراک، شفاف","رایگان و دسترسی ۳۰/۹۰ روزه، شفاف"),
 ("<th>اشتراک</th>","<th>دسترسی کامل</th>"),
 ("پرداخت آنلاین و قیمت نهایی هنوز فعال نیست؛ عددی حدس زده نمی‌شود",
  "دسترسی ۳۰ یا ۹۰ روزه؛ تمدید خودکار نیست و پرداخت هنوز فعال نیست"),
 ("فعلاً پیشرفت روی همین مرورگر ذخیره می‌شود و پشتیبان دانلود/بازیابی داری. همگام‌سازی واقعی میان گوشی و دستگاه دیگر، حساب امن و حق دسترسی اشتراک به بک‌اند، پایگاه داده و درگاه پرداخت نیاز دارد؛ تا آن‌ها ساخته نشوند، ورود جعلی یا همگام‌سازی ادعایی نمی‌گذاریم.",
  "پیشرفت اول روی همین مرورگر ذخیره می‌شود و پشتیبان دانلود/بازیابی داری. با ورود ایمیلی، پیشرفتت روی سرور هم همگام می‌شود تا روی دستگاه دیگر هم باشد. پرداخت هنوز فعال نیست و تا فعال شدنش هیچ مبلغی گرفته نمی‌شود."),
 ("اگر اشتراک تمام شود پیشرفت پاک می‌شود؟","اگر مدت دسترسی تمام شود پیشرفت پاک می‌شود؟"),
 ("ادامه با اشتراک باز می‌شود","ادامه با دسترسی ۳۰/۹۰ روزه باز می‌شود"),
 ("ادامه با اشتراک. پیشرفت","ادامه با دسترسی ۳۰/۹۰ روزه. پیشرفت"),
 ("بعد با اشتراک ادامه بده","بعد با دسترسی ۳۰/۹۰ روزه ادامه بده"),
 ("آرشیو خبرها با اشتراک یا ۷ روز آزمایشی باز می‌شود","آرشیو خبرها با دسترسی کامل یا ۷ روز آزمایشی باز می‌شود"),
 ("آرشیو — با اشتراک یا آزمایشی باز می‌شود","آرشیو — با دسترسی کامل یا آزمایشی باز می‌شود"),
]:
    s = s.replace(old,new)

assert "</style>" in s and "</body>" in s
s = s.replace("</style>", CSS + "</style>", 1)
s = s.replace("</body>", JS + "</body>", 1)
P.write_text(s, encoding="utf-8")
print("audit-polish-v1 applied, size", len(s))
