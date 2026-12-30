#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unify account + subscription into one page under the avatar button.

Before: bottom-nav «اشتراک» opened a parallel premiumView while the header
avatar opened a separate accountView, and the premium page repeated account
sync text. After: one accountView with two clear sections, «حساب من» and
«دسترسی و اشتراک من»; every subscription entry (bottom nav, home button,
locked course/news items, trial claim, station card) lands on that same
section. Access status, trial week, 30/90-day no-auto-renew and inactive
payment wording stay as they were; no price is invented.
"""
import pathlib, sys

p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "account-unify-v1" in s:
    print("already applied"); raise SystemExit

def must(old, new, label, count=1):
    global s
    if s.count(old) < count:
        print("NOT FOUND:", label, s.count(old)); sys.exit(1)
    s = s.replace(old, new, count)

# 1) CSS: section heading + scroll offset for the subscription anchor
CSS = """
<style>
/* account-unify-v1 */
#subscriptionSection{scroll-margin-top:84px;margin-top:22px}
.account-section-head{margin:0 2px 4px}
.account-section-head h2{margin:0;font-size:1.18rem;line-height:1.5}
.account-section-head p{margin:4px 0 0;color:var(--muted);line-height:1.9}
#subscriptionSection .p0-card,#subscriptionSection .detail-box{margin-top:10px}
</style>
</head>"""
must("</head>", CSS, "head close")

# 2) Account card becomes section one: «حساب من»
must('<section class="account-card" id="accountCard" aria-label="حساب کاربری">',
     '<section class="account-card" id="accountCard" aria-label="حساب من">', "account aria")
must('<div><h2>حساب کاربری تو</h2>',
     '<div><h2>حساب من</h2>', "account heading")
must('در کارت «حساب کاربری تو» دکمه', 'در بخش «حساب من» دکمه', "privacy wording")

# 3) Page title + subscription section inside the same view, after the card.
#    The account view ends with card close + wrap/view close before grammarView.
must('''  <div class="account-body" id="accountBody"></div>
</section>
</div></div>
<div id="grammarView"''',
'''  <div class="account-body" id="accountBody"></div>
</section>
<section id="subscriptionSection" aria-label="دسترسی و اشتراک من">
  <div class="account-section-head">
    <h2>دسترسی و اشتراک من</h2>
    <p>وضعیت دسترسی، هفتهٔ آزمایشی و دسترسی ۳۰ یا ۹۰ روزه؛ همه در همین صفحه، کنار حسابت.</p>
  </div>
  <div id="premiumDetail"></div>
</section>
</div></div>
<div id="grammarView"''', "subscription section")

# 4) Remove the parallel premium view entirely
must('<div id="premiumView" class="hidden"><div class="wrap" style="padding-top:10px">'
     '<button class="back-btn" id="premiumBack">\u2192 برگشت</button>'
     '<div class="lesson-head"><h2>اشتراک و بخش رایگان</h2>'
     '<div class="de">Kostenlos &amp; Premium</div></div>'
     '<div id="premiumDetail"></div></div></div>\n',
     '', "premiumView removal")

# 5) showOnly: no premiumView; account page lights the subscription nav item
must('"courseView","premiumView","newsView"', '"courseView","newsView"', "showOnly list")
must('premiumView:"navPremium",', 'accountView:"navPremium",', "navMap")

# 6) Both openPremium definitions land on the unified page + subscription
#    section. stayTop renders the section without scrolling (avatar entry).
must('''function openPremium(note){
  showOnly("premiumView");''',
'''function openPremium(note,stayTop){
  showOnly("accountView");''', "openPremium base")
must('''  var tb=$("trialBtn"); if(tb)tb.addEventListener("click",function(){if(window.__claimTrial)window.__claimTrial();});
}''',
'''  var tb=$("trialBtn"); if(tb)tb.addEventListener("click",function(){if(window.__claimTrial)window.__claimTrial();});
  if(!stayTop)setTimeout(function(){var el=document.getElementById("subscriptionSection");if(el)el.scrollIntoView({block:"start"});},0);
}''', "openPremium base scroll")
must('''window.openPremium=function(note){
 showOnly("premiumView");''',
'''window.openPremium=function(note,stayTop){
 showOnly("accountView");''', "openPremium p0")
must(''' var fs=$("p0FreeStart");if(fs)fs.onclick=function(){showOnly("homeView");if(typeof continueLearning==="function")continueLearning();};
};''',
''' var fs=$("p0FreeStart");if(fs)fs.onclick=function(){showOnly("homeView");if(typeof continueLearning==="function")continueLearning();};
 if(!stayTop)setTimeout(function(){var el=document.getElementById("subscriptionSection");if(el)el.scrollIntoView({block:"start"});},0);
};''', "openPremium p0 scroll")

# 7) Drop the duplicated account-sync block inside the subscription render;
#    that now lives in «حساب من» directly above it.
must(''' "<h3>حساب کاربری و همگام‌سازی</h3><p class='p0-sub'>پیشرفت اول روی همین مرورگر ذخیره می‌شود و پشتیبان دانلود/بازیابی داری. با ورود ایمیلی، پیشرفتت روی سرور هم همگام می‌شود تا روی دستگاه دیگر هم باشد. پرداخت هنوز فعال نیست و تا فعال شدنش هیچ مبلغی گرفته نمی‌شود.</p>"+\n''',
     '', "duplicated account block")

# 8) premiumBack handler belonged to the removed parallel page
must('$("premiumBack").addEventListener("click",function(){showOnly("homeView");updateProgress();});',
     '', "premiumBack handler")

# 9) Avatar entry: same page, top (account section), subscription rendered
must('if(open)open.addEventListener("click",function(){showOnly("accountView");});',
     'if(open)open.addEventListener("click",function(){'
     'if(typeof openPremium==="function")openPremium("",true);else showOnly("accountView");});',
     "avatar entry")
must('aria-label="حساب کاربری"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/>',
     'aria-label="حساب و اشتراک من"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/>',
     "avatar label")

# 10) Station «دسترسی» card gets an entry to the same section
must("""  '<div class="ps-result">هنوز دکمهٔ خریدی در کار نیست؛ وقتی پرداخت داخلی آماده شد، همین‌جا با شرایط روشن اعلام می‌شود. تا آن روز هیچ وعدهٔ پولی نمی‌دهیم.</div>');""",
"""  '<div class="ps-result">هنوز دکمهٔ خریدی در کار نیست؛ وقتی پرداخت داخلی آماده شد، با شرایط روشن اعلام می‌شود. تا آن روز هیچ وعدهٔ پولی نمی‌دهیم.</div>'
  +'<div class="ps-row"><button class="ps-btn teal" type="button" id="psAccessBtn">دیدن دسترسی و اشتراک من</button></div>');""",
     "station access entry")
must(''' $("psBody").innerHTML=h;
 renderForms();''',
''' $("psBody").innerHTML=h;
 var psAccess=$("psAccessBtn");if(psAccess)psAccess.onclick=function(){closeStation();openPremium("");};
 renderForms();''', "station access wiring")

p.write_text(s, encoding="utf-8")
print("applied, new size", len(s.encode("utf-8")))
