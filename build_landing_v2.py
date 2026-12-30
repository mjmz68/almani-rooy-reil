#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Landing v2: principles adapted from a Persian education-site style study
(modiresabz.com, visual principles only): big centred headline with one
coloured phrase, real-number proof strip right after the hero, uniform
rounded cards, horizontal rail with next-card peek, rationed accent colour,
sticky header (already present). No text, image or brand identity copied;
palette stays navy/teal/amber on warm cream. No discount pressure, no fake
testimonials, no fake price. Returning-user dashboard untouched.
"""
import pathlib, sys

p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "landing-home-v2" in s:
    print("already applied"); raise SystemExit
if "landing-home-v1" not in s:
    print("v1 missing"); sys.exit(1)

CSS_JS = """
<style>
/* landing-home-v2: centred headline, proof strip, career rail */
.ld-hero{text-align:center;padding:38px 28px 32px}
.ld-hero h1{margin-inline:auto}
.ld-hero h1 .ld-hl{color:#ffd27a}
.ld-hero .ld-sub{margin-inline:auto}
.ld-actions{justify-content:center}
.ld-route{margin-inline:auto}
.ld-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:16px}
.ld-stat{background:var(--teal-soft,var(--surface2));border:1px solid var(--line);
 border-radius:18px;padding:16px 10px;text-align:center}
.ld-stat b{display:block;font-size:1.55rem;line-height:1.4;color:var(--navy-ink,var(--ink))}
.ld-stat span{color:var(--muted);font-weight:800;font-size:.88rem;line-height:1.8}
html[data-theme="dark"] .ld-stat b{color:#ffd27a}
.ld-sec h2{text-align:center}
.ld-sec .ld-sec-sub{text-align:center;max-width:36em;margin-inline:auto}
.ld-careers{display:flex;overflow-x:auto;gap:12px;padding:4px 2px 14px;
 scroll-snap-type:x proximity;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.ld-careers::-webkit-scrollbar{display:none}
.ld-career{flex:0 0 31%;scroll-snap-align:start;border-radius:20px;min-height:118px;
 box-shadow:var(--shadow)}
.ld-rail-hint{text-align:center;color:var(--muted);font-weight:800;font-size:.88rem;margin:0}
@media(max-width:760px){.ld-career{flex-basis:46%}}
@media(max-width:520px){
 .ld-hero{padding:28px 18px 26px}
 .ld-hero h1{font-size:2rem}
 .ld-stats{grid-template-columns:1fr 1fr}
 .ld-career{flex-basis:72%;min-height:112px}
}
@media(prefers-reduced-motion:reduce){.ld-careers{scroll-behavior:auto}}
</style>
<script>
/* landing-home-v2 logic: highlight phrase + real proof numbers */
(function(){
  var sec=document.getElementById("landingHome");
  if(!sec) return;
  var h1=sec.querySelector(".ld-hero h1");
  if(h1 && !h1.querySelector(".ld-hl")){
    h1.innerHTML='آلمانیِ <span class="ld-hl">شغل خودت</span> را یاد بگیر، نه آلمانیِ همه را';
  }
  function fa(n){return typeof faNum==="function"?faNum(n):String(n);}
  var hero=sec.querySelector(".ld-hero");
  if(hero && !document.getElementById("ldStats") && typeof CAREER_TRACKS!=="undefined"){
    var words=0, ex=0;
    CAREER_TRACKS.forEach(function(m){words+=m[4].length; ex+=m[6].length;});
    var d=document.createElement("div");
    d.className="ld-stats"; d.id="ldStats";
    d.setAttribute("aria-label","محتوای واقعی اپ");
    d.innerHTML=
      '<div class="ld-stat"><b>'+fa(CAREER_TRACKS.length)+'</b><span>مسیر یادگیری</span></div>'
     +'<div class="ld-stat"><b>'+fa(words)+'</b><span>واژه شغلی با مثال</span></div>'
     +'<div class="ld-stat"><b>'+fa(ex)+'</b><span>تمرین مسیرهای شغلی</span></div>'
     +'<div class="ld-stat"><b dir="ltr">A1–B2</b><span>مسیر کامل سطح‌ها</span></div>';
    hero.parentNode.insertBefore(d, hero.nextSibling);
  }
  var grid=document.getElementById("ldCareers");
  if(grid && !document.getElementById("ldRailHint")){
    var hint=document.createElement("p");
    hint.className="ld-rail-hint"; hint.id="ldRailHint";
    hint.textContent="برای دیدن همه مسیرها، کارت‌ها را بکش";
    grid.parentNode.insertBefore(hint, grid.nextSibling);
  }
})();
</script>
"""

if s.count("</body>") < 1:
    print("no body"); sys.exit(1)
s = s.replace("</body>", CSS_JS + "</body>", 1)
p.write_text(s, encoding="utf-8")
print("applied landing-home-v2, size", len(s))
