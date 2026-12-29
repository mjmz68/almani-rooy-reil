#!/usr/bin/env python3
"""Redesign the home progress card to match the approved app style.
Display only: ids and logic untouched."""
import pathlib, re

p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")

if "progress-style-v2" in s:
    raise SystemExit("already applied")

star = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679'
        'a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878'
        'l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56'
        'l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 '
        '1.597-1.16z"/></svg>')
flame = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3'
         '-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 '
         '1-3a2.5 2.5 0 0 0 2.5 2.5z"/></svg>')
target = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
          '<circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1" fill="currentColor"/></svg>')

old_pills = """      <div class="xp-row">
        <div class="xp-pill">امتیاز XP<br><b id="statXp">۰</b></div>
        <div class="xp-pill">روزهای پشت سر هم<br><b id="statStreak">۰ روز</b></div>
        <div class="xp-pill">چالش امروز<br><b id="statDaily">انجام نشده</b></div>
      </div>"""
new_pills = f"""      <div class="xp-row">
        <div class="xp-pill xp-amber"><span class="xp-ico">{star}</span><span class="xp-label">امتیاز <bdi dir="ltr">XP</bdi></span><b id="statXp">۰</b></div>
        <div class="xp-pill xp-teal"><span class="xp-ico">{flame}</span><span class="xp-label">روزهای پشت سر هم</span><b id="statStreak">۰ روز</b></div>
        <div class="xp-pill xp-navy"><span class="xp-ico">{target}</span><span class="xp-label">چالش امروز</span><b id="statDaily">انجام نشده</b></div>
      </div>"""
assert old_pills in s
s = s.replace(old_pills, new_pills, 1)

# ring percent as HTML overlay (SVG text did not render)
s = s.replace('<svg class="ring" viewBox="0 0 64 64" aria-hidden="true">',
              '<span class="ring-wrap"><svg class="ring" viewBox="0 0 64 64" aria-hidden="true">', 1)
s = re.sub(r'<text id="progressRingTxt"[^>]*>۰٪</text></svg>',
           '</svg><span id="progressRingTxt">۰٪</span></span>', s, count=1)

# gradient ring
old_ring = '<svg class="ring" viewBox="0 0 64 64" aria-hidden="true">'
new_ring = ('<svg class="ring" viewBox="0 0 64 64" aria-hidden="true">'
            '<defs><linearGradient id="progGrad" x1="0" y1="1" x2="1" y2="0">'
            '<stop offset="0" stop-color="#0e7490"/><stop offset="1" stop-color="#f5a623"/>'
            '</linearGradient></defs>')
assert old_ring in s
s = s.replace(old_ring, new_ring, 1)

css = """
/* progress-style-v2: progress card matches approved style */
#homeView .progress-card{padding:18px;border-radius:24px}
#homeView .progress-head{gap:12px}
#homeView .progress-head .ring{width:58px;height:58px;flex:0 0 58px}
#homeView .ring-bg{stroke:var(--surface2)}
#homeView .ring-fg{stroke:url(#progGrad)}
#homeView .ring-wrap{position:relative;flex:0 0 58px;width:58px;height:58px;display:block}
#homeView #progressRingTxt{position:absolute;inset:0;display:grid;place-items:center;font-size:.92rem;font-weight:900;color:var(--ink)}
#homeView .progress-head strong{font-size:1.45rem;line-height:1.4}
#homeView #progressPct{margin-inline-start:auto;background:var(--amber-soft);color:var(--amber-ink);
border:1.5px solid #ecd9a8;border-radius:999px;padding:2px 14px;font-weight:900;font-size:.95rem;white-space:nowrap}
#homeView .progress-card .bar{display:block!important;height:14px;margin:14px 0 10px;
background:var(--surface2);border:1px solid var(--line);border-radius:999px;overflow:hidden}
#homeView .progress-card .bar>i{background:linear-gradient(90deg,var(--teal),var(--amber));
border-radius:999px;min-width:0}
#homeView .progress-stats{display:flex!important;gap:6px 16px;flex-wrap:wrap;font-size:.88rem;margin:0 0 4px}
#homeView .xp-row{gap:10px;margin-top:12px}
#homeView .xp-pill{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:3px;
border-radius:18px;padding:14px 6px 12px;text-align:center;border:1.5px solid transparent}
#homeView .xp-ico{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;margin-bottom:2px}
#homeView .xp-ico svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:2;
stroke-linecap:round;stroke-linejoin:round}
#homeView .xp-label{font-size:.82rem;font-weight:700;line-height:1.55;min-height:2.5em;
display:flex;align-items:center;justify-content:center}
#homeView .xp-pill b{font-size:1.3rem;font-weight:900;line-height:1.5;white-space:nowrap}
#homeView .xp-amber{background:#fdf0d3;border-color:#f0dcab;color:#8a5a00}
#homeView .xp-amber .xp-ico{background:#f5a623;color:#fff}
#homeView .xp-amber b{color:#7a4d00}
#homeView .xp-teal{background:#e0f2f4;border-color:#bfe3e8;color:#0b5a66}
#homeView .xp-teal .xp-ico{background:#0e7490;color:#fff}
#homeView .xp-teal b{color:#084a57}
#homeView .xp-navy{background:#e4ecf5;border-color:#c6d6e8;color:#24466b}
#homeView .xp-navy .xp-ico{background:#155e8a;color:#fff}
#homeView .xp-navy b{color:#123a5c;font-size:1rem;white-space:nowrap}
:root[data-theme="dark"] #homeView #progressPct{border-color:#5a4718}
:root[data-theme="dark"] #homeView .xp-amber{background:#33270e;border-color:#5a4718;color:#ffd27a}
:root[data-theme="dark"] #homeView .xp-amber b{color:#ffd27a}
:root[data-theme="dark"] #homeView .xp-teal{background:#0b2e38;border-color:#175263;color:#8fe0ea}
:root[data-theme="dark"] #homeView .xp-teal b{color:#8fe0ea}
:root[data-theme="dark"] #homeView .xp-navy{background:#122c47;border-color:#24466b;color:#a9c8e8}
:root[data-theme="dark"] #homeView .xp-navy b{color:#cfe2f5}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) #homeView #progressPct{border-color:#5a4718}
:root:not([data-theme="light"]) #homeView .xp-amber{background:#33270e;border-color:#5a4718;color:#ffd27a}
:root:not([data-theme="light"]) #homeView .xp-amber b{color:#ffd27a}
:root:not([data-theme="light"]) #homeView .xp-teal{background:#0b2e38;border-color:#175263;color:#8fe0ea}
:root:not([data-theme="light"]) #homeView .xp-teal b{color:#8fe0ea}
:root:not([data-theme="light"]) #homeView .xp-navy{background:#122c47;border-color:#24466b;color:#a9c8e8}
:root:not([data-theme="light"]) #homeView .xp-navy b{color:#cfe2f5}}
"""
anchor = "</style>\n</head>"
assert anchor in s
s = s.replace(anchor, css + anchor, 1)

p.write_text(s, encoding="utf-8")
print("ok", len(s))
