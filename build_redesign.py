#!/usr/bin/env python3
"""Redesign shell: bottom nav (5), compact hero, grouped home. IDs/content/progress preserved.
Principles (text-tested, not installed): craft-beautiful-frontend (Hick/Miller, one primary CTA,
progressive disclosure), mobile-app-ui-design (thumb zone, 8pt, 60/30/10), vercel web-design-guidelines (a11y/touch)."""
import re, sys
p='index.html'; s=open(p,encoding='utf-8').read()
ids_before=sorted(re.findall(r'id="([^"]+)"',s))
def sub(a,b,cnt=1):
    global s
    assert a in s, a[:80]
    s=s.replace(a,b,cnt)

# 1) top bar: brand + theme only; nav buttons move to bottom bar (same IDs)
m=re.search(r'<div class="ctl-group"><strong>آلمانی برای کار</strong>(.*?)</div><div class="ctl-group">',s,re.S)
navbtns=m.group(1)
sub(m.group(0),'<div class="ctl-group"><strong class="brand">آلمانی برای کار</strong><span class="brand-de">Deutsch für den Beruf</span></div><div class="ctl-group">')
# bottom nav: keep home/careers/course/premium; grammar/writing/jobs/pair go to practice hub (hidden originals, clicked by hub)
keep={}
for bid in ['navHome','navCareers','navCourse','navPremium','navGrammar','navWriting','navJobs','navPair']:
    mm=re.search(r'<button class="pill-btn" id="%s">[^<]*</button>'%bid,navbtns); keep[bid]=mm.group(0)
labels={'navHome':'خانه','navCareers':'شغل‌ها','navCourse':'مسیر کامل','navPremium':'اشتراک'}
bottom='<nav class="bottom-nav" aria-label="ناوبری اصلی">'
for bid in ['navHome','navCareers','navCourse']:
    bottom+=keep[bid].replace('class="pill-btn"','class="bnav"').replace('>'+re.search(r'>([^<]*)<',keep[bid]).group(1)+'<','>'+labels[bid]+'<')
bottom+='<button class="bnav" id="navPractice" type="button">تمرین‌ها</button>'
bottom+=keep['navPremium'].replace('class="pill-btn"','class="bnav"')
bottom+='</nav><div class="hidden" aria-hidden="true">'+keep['navGrammar']+keep['navWriting']+keep['navJobs']+keep['navPair']+'</div>'
sub('<!-- ===================== HOME ===================== -->',bottom+'\n<!-- ===================== HOME ===================== -->')

# 2) practice hub view + showOnly registration
hub='''<div id="practiceView" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="practiceBack">→ برگشت</button>
<div class="lesson-head"><h2>تمرین‌ها</h2><div class="de">Üben</div><p>هر روز یکی را انتخاب کن؛ لازم نیست همه را با هم انجام بدهی.</p></div>
<div class="hub-list">
<button class="hub-item" data-go="dailyBtn"><b>چالش ۵تایی امروز</b><span>پنج سؤال سریع آرتیکل</span></button>
<button class="hub-item" data-go="navGrammar"><b>گرامر کامل A1</b><span>۲۶ قاعده با تمرین فوری</span></button>
<button class="hub-item" data-go="navWriting"><b>نوشتن و ارتباط کاری</b><span>انگیزه‌نامه، ایمیل و نامه رسمی</span></button>
<button class="hub-item" data-go="navPair"><b>مکالمه دونفره</b><span>فعالیت تعاملی با هم‌تمرینی</span></button>
<button class="hub-item" data-go="navJobs"><b>نام مشاغل</b><span>فرم مردانه و زنانه با فلش‌کارت</span></button>
<button class="hub-item" data-go="reviewBtn"><b>مرور همهٔ واژه‌ها</b><span>فلش‌کارت درس‌های پایه</span></button>
</div></div></div>
'''
sub('<!-- ===================== LESSON ===================== -->',hub+'<!-- ===================== LESSON ===================== -->')
sub('"homeView","lessonView"','"homeView","practiceView","lessonView"')

# 3) hero: one primary + one secondary; other actions hidden (still bound)
sub('<p class="lead">مسیر شغلت را انتخاب کن: پرستاری و پزشکی، فناوری اطلاعات، طراحی طلا و جواهر، معماری و عمران، راه‌آهن یا خدمات و فروش. هر مسیر واژه، جمله کاری، نقش‌بازی، تمرین و نقشه راه تا B2 دارد؛ درس‌های پایه و گرامر A1 هم کنارشان است.</p>',
    '<p class="lead">آلمانیِ شغلت را قدم‌به‌قدم یاد بگیر؛ از A1 تا B2، با تمرین روزانه و مسیر مخصوص حرفه‌ات.</p>')
ha=re.search(r'<div class="hero-actions">(.*?)</div>',s,re.S); acts=ha.group(1)
btns=dict(re.findall(r'(<button[^>]*id="(\w+)"[^>]*>[^<]*</button>)',acts))
btns={v:k for k,v in btns.items()}
new_acts=('<div class="hero-actions">'
  +btns['courseBtn'].replace('مسیر کامل A1 تا B2 و telc','ادامهٔ مسیر یادگیری')
  +btns['dailyBtn'].replace('btn-amber','btn-ghost')
  +'</div><div class="hidden" aria-hidden="true">'
  +''.join(v for k,v in btns.items() if k not in('courseBtn','dailyBtn'))+'</div>')
sub(ha.group(0),new_acts)
# career grid out of hero into home career section
sub('<div class="career-hero-grid" id="careerHeroGrid" aria-label="مسیرهای شغلی"></div>\n  </header>','</header>')
sub('<button class="ctl" id="careerOpen" type="button">دیدن مسیرهای شغلی</button>',
    '<div class="career-hero-grid" id="careerHeroGrid" aria-label="مسیرهای شغلی"></div><button class="ctl" id="careerOpen" type="button">همهٔ مسیرهای شغلی</button>')

# 4) tools card -> progressive disclosure
sub('<strong>واژه‌نامهٔ داخلی</strong>','<details class="fold"><summary>واژه‌نامهٔ داخلی</summary>')
sub('<strong>پشتیبان پیشرفت</strong>','</details><details class="fold"><summary>پشتیبان پیشرفت</summary>')
sub('<input type="file" id="importProgress" accept="application/json" hidden>\n    </section>',
    '<input type="file" id="importProgress" accept="application/json" hidden></details>\n    </section>')

# hero-level long list + progress before careers
sub('<span class="hero-level">هفت مسیر شغلی برابر · پزشکی، IT، جواهر، عمران، راه‌آهن، خدمات، چوب و نجاری</span>','<span class="hero-level">هفت مسیر شغلی برابر</span>')
import re as _re
_c=_re.search(r'(<section class="career-card".*?</section>)\s*(<section class="progress-card".*?</section>)',s,_re.S)
assert _c; s=s[:_c.start()]+_c.group(2)+'\n'+_c.group(1)+s[_c.end():]
# 5) CSS override + hub JS
css='''
/* ===== redesign: calm hierarchy, bottom nav, 8pt spacing ===== */
body{padding-bottom:calc(76px + env(safe-area-inset-bottom,0px))}
.wrap{max-width:760px;padding:0 16px 40px}
.app-controls-inner{max-width:760px;padding:10px 16px}
.brand{font-size:1.05rem}.app-controls-inner{flex-wrap:nowrap}@media(max-width:480px){.brand-de{display:none}}.brand-de{color:var(--muted);font-size:.85rem;direction:ltr}
.hero{border-radius:0 0 24px 24px;padding:24px 0 28px}
.hero h1{font-size:clamp(1.7rem,6vw,2.4rem);margin:8px 0 2px}
.hero p.lead{font-size:1rem;max-width:30rem}
.hero-actions{margin:20px 0 0;gap:12px}
.hero-actions .btn{min-height:52px;padding:12px 24px;border-radius:16px}
.progress-card,.career-card,.tools-card,.write-card,.grammar-card{box-shadow:none;border-radius:20px;padding:20px;margin:16px 0}
h2.section{font-size:1.2rem;margin:32px 0 4px}
.bottom-nav{position:fixed;inset-inline:0;bottom:0;z-index:60;display:flex;background:var(--surface);
 border-top:1px solid var(--line);padding:6px 8px calc(6px + env(safe-area-inset-bottom,0px))}
.bnav{flex:1;border:0;background:none;color:var(--muted);font-weight:800;font-size:.92rem;
 min-height:52px;border-radius:14px;padding:8px 2px}
.bnav:active{background:var(--chip);color:var(--ink)}
.hub-list{display:grid;gap:12px;margin-top:16px}
.hub-item{text-align:right;background:var(--surface);border:1px solid var(--line);border-radius:18px;
 padding:16px 20px;color:var(--ink);display:grid;gap:2px;min-height:64px}
.hub-item b{font-size:1.05rem}.hub-item span{color:var(--muted);font-size:.9rem}
.fold{border-top:1px solid var(--line);padding:12px 0}
.fold summary{font-weight:800;cursor:pointer;min-height:44px;display:flex;align-items:center}
button:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid var(--amber);outline-offset:2px}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
'''
sub('</style>',css+'</style>')
js='''<script>
document.getElementById("navPractice").addEventListener("click",function(){showOnly("practiceView")});
document.getElementById("practiceBack").addEventListener("click",function(){showOnly("homeView")});
document.querySelectorAll(".hub-item").forEach(function(b){b.addEventListener("click",function(){document.getElementById(b.dataset.go).click()})});
</script>
</body>'''
sub('</body>',js)
ids_after=sorted(re.findall(r'id="([^"]+)"',s))
assert set(ids_before)<=set(ids_after), set(ids_before)-set(ids_after)
open(p,'w',encoding='utf-8').write(s)
print('ok ids',len(ids_before),'->',len(ids_after),'size',len(s))
