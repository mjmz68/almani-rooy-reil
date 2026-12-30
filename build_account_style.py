#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Restyle account + subscription page in the home visual language.

Mohammad Javad: «این قسمت هنوز قالب رنگبندیش قدیمیه. مث صفحه اول شکیل
نیست با کادر و رنگبندی جذاب». The account card was already navy, but the
subscription half was a plain white card: beige steps, a trial button that
lost its amber to the generic .p0-actions rule, no access-status label,
double-framed FAQ. This adds one scoped style block (warm cards, fixed
radius, navy/teal/amber, chunky amber primary, clear status label) and a
status banner in both openPremium renders. No logic or wording changes
beyond the status label; payment stays inactive, no price invented.
"""
import pathlib, sys

p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "account-style-v1" in s:
    print("already applied"); raise SystemExit

def must(old, new, label, count=1):
    global s
    if s.count(old) < count:
        print("NOT FOUND:", label, s.count(old)); sys.exit(1)
    s = s.replace(old, new, count)

CSS = """
<style>
/* account-style-v1: account + subscription in the home visual language */
#accountView .account-card{border-radius:24px;padding:22px 20px;
 background:linear-gradient(150deg,var(--navy) 0%,var(--navy2) 68%,#0e5566 125%);
 border:1.5px solid rgba(242,182,60,.35);box-shadow:0 16px 36px rgba(13,33,56,.30)}
#accountView .account-avatar{background:rgba(242,182,60,.16);border-color:var(--amber);color:#ffd27a;border-radius:18px}
#accountView .account-chips span{border-radius:999px;padding:6px 13px}
#accountView .account-chips span:nth-child(1){background:rgba(242,182,60,.18);border-color:rgba(242,182,60,.55);color:#ffe1a1}
#accountView .account-chips span:nth-child(2){background:rgba(53,182,194,.18);border-color:rgba(53,182,194,.55);color:#bdeef5}
#accountView .account-input{border-radius:16px;min-height:56px}
#accountView .account-btn{min-height:56px;border-radius:16px;font-size:1.05rem;
 background:linear-gradient(180deg,#ffc53d,var(--amber));color:#231600;
 box-shadow:0 4px 0 #c77400,0 12px 24px rgba(232,163,23,.30)}
#accountView .account-btn:active{transform:translateY(2px);box-shadow:0 2px 0 #c77400}
#accountView .account-btn.ghost,#accountView .account-btn.account-btn-ghost{background:var(--teal-soft);color:var(--teal-ink);
 border:1.5px solid var(--teal-line);box-shadow:0 4px 0 var(--teal-line)}
#accountView .account-section-head{margin-top:26px}
#accountView .account-section-head h2{border-inline-start:5px solid var(--amber);
 padding-inline-start:12px;border-radius:4px}
#accountView #premiumDetail .p0-card,#accountView #premiumDetail .detail-box{
 background:var(--surface);border:1.5px solid var(--line);border-radius:24px;
 border-inline-start:5px solid var(--teal);padding:20px;margin-top:14px;
 box-shadow:0 8px 22px rgba(90,64,20,.10);color:var(--ink)}
#accountView .access-status{display:block;border-radius:16px;
 padding:13px 15px;margin:0 0 16px;font-weight:900;line-height:1.9;
 background:var(--amber-soft);border:1.5px solid var(--amber-line);color:var(--amber-ink)}
#accountView .access-status::before{content:"";display:inline-block;vertical-align:middle;margin-inline-end:9px;width:12px;height:12px;
 border-radius:50%;background:var(--amber);box-shadow:0 0 0 4px rgba(232,163,23,.25)}
#accountView .access-status.on{background:var(--teal-soft);border-color:var(--teal-line);color:var(--teal-ink)}
#accountView .access-status.on::before{background:var(--teal);box-shadow:0 0 0 4px rgba(14,124,134,.22)}
#accountView #premiumDetail h2{margin:0 0 8px;line-height:1.6}
#accountView #premiumDetail h3{margin:22px 0 10px;padding-inline-start:10px;
 border-inline-start:4px solid var(--amber);border-radius:3px;line-height:1.7}
#accountView .p0-step{background:var(--surface2);border:1.5px solid var(--line);
 border-inline-start:5px solid var(--teal);border-radius:16px;padding:13px 15px}
#accountView .p0-step:nth-child(2){border-inline-start-color:var(--amber)}
#accountView .p0-step:nth-child(3){border-inline-start-color:var(--navy2)}
#accountView .p0-sample{background:var(--navy-soft);border:1.5px solid var(--teal-line);
 border-radius:16px;padding:14px;font-weight:700}
#accountView .p0-table{border-collapse:separate;border-spacing:0;overflow:hidden;
 border:1.5px solid var(--line);border-radius:16px;font-size:.94rem}
#accountView .p0-table th{background:var(--navy);color:#fff;padding:11px 10px;text-align:right}
#accountView .p0-table td{padding:10px;border-bottom:1px solid var(--line);vertical-align:top}
#accountView .p0-table tbody tr:nth-child(even) td{background:var(--surface2)}
#accountView .p0-table tbody tr:last-child td{border-bottom:0}
#accountView .p0-actions{display:grid;gap:10px;margin-top:18px}
#accountView .p0-actions .btn-amber{width:100%;min-height:58px;border-radius:16px;
 font-size:1rem;font-weight:900;padding:14px 10px;background:linear-gradient(180deg,#ffc53d,var(--amber));
 color:#231600;border:0;box-shadow:0 4px 0 #c77400,0 12px 24px rgba(232,163,23,.30)}
#accountView .p0-actions .btn-amber:active{transform:translateY(2px);box-shadow:0 2px 0 #c77400}
#accountView .p0-actions .ctl{width:100%;min-height:52px;border-radius:16px}
#accountView #trialBtn{width:100%;min-height:58px;border-radius:16px;font-size:1.08rem}
#accountView details.fold{border:1.5px solid var(--line);border-radius:16px;
 background:var(--surface2);padding:4px 15px;margin:10px 0}
#accountView details.fold summary{min-height:50px;font-weight:900;background:transparent;border:0;padding:6px 2px}
#accountView .feedback.show.ok{border-radius:16px;padding:13px 15px;font-weight:900;
 background:var(--teal-soft);border:1.5px solid var(--teal-line);color:var(--teal-ink)}
</style>
</head>"""
must("</head>", CSS, "head close")

# Status banner in the live (window) render, right inside the card.
must(''' "<section class='p0-card'>"+(note?"<p><b>"+esc(note)+"</b></p>":"")+''',
''' "<section class='p0-card'>"+(note?"<p><b>"+esc(note)+"</b></p>":"")+
 (active?"<p class='access-status on'>وضعیت دسترسی: کامل و فعال تا "+new Date(premiumUntil()).toLocaleDateString("fa-IR")+"</p>"
        :"<p class='access-status'>وضعیت دسترسی: رایگان — هفتهٔ آزمایشی و دسترسی ۳۰ یا ۹۰ روزه پایین همین کارت است.</p>")+''',
     "status banner window render")

# Same banner in the base render (overridden later, kept consistent).
must('''  $("premiumDetail").innerHTML="<section class='detail-box'>"+(note?"<p><b>"+esc(note)+"</b></p>":"")+''',
'''  $("premiumDetail").innerHTML="<section class='detail-box'>"+(note?"<p><b>"+esc(note)+"</b></p>":"")+
  (active?"<p class='access-status on'>وضعیت دسترسی: کامل و فعال تا "+new Date(premiumUntil()).toLocaleDateString("fa-IR")+"</p>"
         :"<p class='access-status'>وضعیت دسترسی: رایگان — هفتهٔ آزمایشی و دسترسی ۳۰ یا ۹۰ روزه پایین همین کارت است.</p>")+''',
     "status banner base render")

p.write_text(s, encoding="utf-8")
print("applied, new size", len(s.encode("utf-8")))
