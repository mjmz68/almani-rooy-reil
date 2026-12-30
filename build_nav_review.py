#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bottom nav: subscription out, review in.

Mohammad Javad: subscription does not belong among the five daily learning
destinations; it lives under the account button. The fifth slot becomes
«مرور»: due spaced review first, flashcards when nothing is due.
Subscription stays visible via a small home banner for free users only
(hidden for users with active access) plus the existing locked-lesson
routes into the account subscription section.
"""
import pathlib, sys

p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "nav-review-v1" in s:
    print("already applied"); raise SystemExit

def must(old, new, label, count=1):
    global s
    if s.count(old) < count:
        print("NOT FOUND:", label, s.count(old)); sys.exit(1)
    s = s.replace(old, new, count)

# 1) bottom-nav button: اشتراک -> مرور
must(
 '<button class="bnav" id="navPremium" type="button" aria-label="اشتراک"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m4 18-1-9 5 4 4-7 4 7 5-4-1 9Z"/><path d="M5 21h14"/></svg><span>اشتراک</span></button>',
 '<button class="bnav" id="navReview" type="button" aria-label="مرور"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg><span>مرور</span></button>',
 "nav button")

# 2) icon map
must('navPremium:"crown"', 'navReview:"rotate-ccw"', "icon map")

# 3) account view no longer lights a bottom-nav slot
must('accountView:"navPremium"', 'accountView:""', "nav map")

# 4) handler: due review first, flashcards otherwise
must(
 '$("premiumOpen").addEventListener("click",function(){openPremium("");});$("navPremium").addEventListener("click",function(){openPremium("");});',
 '$("premiumOpen").addEventListener("click",function(){openPremium("");});'
 '$("navReview").addEventListener("click",function(){'
 'var due=(typeof srsDueItems==="function")?srsDueItems().length:0;'
 'if(due>0){showOnly("homeView");updateProgress();'
 'var b=$("srsStart");if(b){b.scrollIntoView({behavior:"instant",block:"center"});b.click();}}'
 'else{openReview();}'
 'document.querySelectorAll(".bnav").forEach(function(x){var on=x.id==="navReview";x.classList.toggle("active",on);if(on)x.setAttribute("aria-current","page");else x.removeAttribute("aria-current");});'
 '});',
 "nav handler")

# 5) small home banner for free users, after today's plan card
must(
 '<section class="today-card" id="todayPlanCard" aria-label="برنامه امروز من"><div id="todayPlanBody"></div></section>',
 '<section class="today-card" id="todayPlanCard" aria-label="برنامه امروز من"><div id="todayPlanBody"></div></section>\n'
 '<section class="home-premium-banner hidden" id="homePremiumBanner" aria-label="دسترسی کامل">'
 '<div><strong>ادامهٔ مسیر با دسترسی کامل</strong>'
 '<p class="mini">هفتهٔ آزمایشی رایگان و دسترسی ۳۰ یا ۹۰ روزه، بدون تمدید خودکار. پیشرفت و مرور همیشه رایگان می‌ماند.</p></div>'
 '<button class="btn btn-amber" id="homePremiumBtn" type="button">دیدن اشتراک</button></section>',
 "home banner")

CSS = """
<style>
/* nav-review-v1: home subscription banner, free users only */
.home-premium-banner{display:flex;align-items:center;gap:14px;justify-content:space-between;
 background:linear-gradient(135deg,var(--navy,#12263a),var(--teal,#0e7490));color:#fff;
 border-radius:24px;padding:18px 20px;margin:14px 0;box-shadow:0 14px 34px rgba(13,33,56,.18)}
.home-premium-banner strong{font-size:1.05rem}
.home-premium-banner .mini{color:rgba(255,255,255,.85);margin:4px 0 0}
.home-premium-banner .btn{flex:0 0 auto}
@media(max-width:480px){.home-premium-banner{flex-direction:column;align-items:stretch;text-align:center}}
</style>
"""
must("</body>", CSS + """
<script>
/* nav-review-v1: banner only for free users; premium users see no sales banner */
(function(){
 function render(){
  var banner=document.getElementById("homePremiumBanner");
  var active=(typeof isPremium==="function")&&isPremium();
  if(banner)banner.classList.toggle("hidden",!!active);
  var po=document.getElementById("premiumOpen");
  if(po)po.classList.toggle("hidden",!!active);
 }
 var btn=document.getElementById("homePremiumBtn");
 if(btn)btn.addEventListener("click",function(){if(typeof openPremium==="function")openPremium("");});
 render();
 var home=document.getElementById("navHome");
 if(home)home.addEventListener("click",function(){setTimeout(render,0);});
 window.__renderHomePremiumBanner=render;
})();
</script>
</body>""", "banner css+js")

p.write_text(s, encoding="utf-8")
print("applied nav-review-v1, size", len(s))
