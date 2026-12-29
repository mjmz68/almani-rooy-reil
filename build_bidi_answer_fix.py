#!/usr/bin/env python3
"""Fix bidi number/label rendering and answer-colour leakage (2026-12-30).

- Numeric fractions shown as isolated LTR "۰/۳۰۰" so order is unambiguous.
- "تمرین‌ها (۲۰)" -> "تمرین‌ها: ۲۰ تمرین"; pager/mission chips likewise.
- XP label no longer glued/reversed.
- Sprachbausteine titles/instructions in content-data.js reworded.
- Options: first click locks the exercise; colours only after answering;
  previously-solved exercises no longer render pre-coloured.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
idx = ROOT / "index.html"
s = idx.read_text(encoding="utf-8")
orig = s
def rep(old, new, cnt=1):
    global s
    if old not in s:
        print("MISS:", old[:90]); return
    s = s.replace(old, new, cnt)

# --- CSS helpers + answered lock style (inject before </style> first occurrence end of head style) ---
css = """
/* bidi-answer-fix-v1 */
.num{direction:ltr;unicode-bidi:isolate;display:inline-block}
.ex.answered .opt,.news-q.answered .opt{cursor:default}
.opt:disabled{opacity:1}
"""
if "bidi-answer-fix-v1" not in s:
    s = s.replace("</style>", css + "</style>", 1)

# --- progress stats: isolated fraction ---
rep('<span>تمرین درست: <b id="statEx">۰ از ۰</b></span>',
    '<span>تمرین درست: <b class="num" id="statEx">۰/۰</b></span>')
rep('<span>واژهٔ بلدم: <b id="statWords">۰ از ۰</b></span>',
    '<span>واژهٔ بلدم: <b class="num" id="statWords">۰/۰</b></span>')
rep('<span>درس کامل‌شده: <b id="statLessons">۰ از ۰</b></span>',
    '<span>درس کامل‌شده: <b class="num" id="statLessons">۰/۰</b></span>')
for a,b in [("faNum(ex)+\" از \"+faNum(TOTAL_EX)","faNum(ex)+\"/\"+faNum(TOTAL_EX)"),
            ("faNum(words)+\" از \"+faNum(TOTAL_WORDS)","faNum(words)+\"/\"+faNum(TOTAL_WORDS)"),
            ("faNum(done)+\" از \"+faNum(LESSONS.length)","faNum(done)+\"/\"+faNum(LESSONS.length)")]:
    rep(a,b)
# XP label glued/reversed -> plain Persian label
rep('<span class="xp-label">امتیاز <bdi dir="ltr">XP</bdi></span>',
    '<span class="xp-label">امتیاز</span>')
# percent chip: single unambiguous form
rep('$("progressPct").textContent = faNum(pct)+" درصد";',
    '$("progressPct").textContent = faNum(pct)+"٪";')
rep('<span id="progressPct">۰ درصد</span>','<span id="progressPct">۰٪</span>')

# --- exercise count headings: no parentheses around number ---
s = s.replace('"<h4>تمرین‌ها ("+faNum(m[6].length)+")</h4>"',
              '"<h4>تمرین‌ها: <bdi class=\'num\'>"+faNum(m[6].length)+"</bdi> تمرین</h4>"')
s = s.replace('"<h4>تمرین‌ها ("+faNum(it.exercises.length)+")</h4>"',
              '"<h4>تمرین‌ها: <bdi class=\'num\'>"+faNum(it.exercises.length)+"</bdi> تمرین</h4>"')

# --- pager info ---
rep('pager.querySelector(".ex-page-info").textContent="تمرین "+faNum(page*per+1)+" تا "+faNum(Math.min(items.length,(page+1)*per))+" از "+faNum(items.length);',
    'pager.querySelector(".ex-page-info").innerHTML="تمرین‌های <bdi class=\'num\'>"+faNum(page*per+1)+" تا "+faNum(Math.min(items.length,(page+1)*per))+"</bdi> از مجموع <bdi class=\'num\'>"+faNum(items.length)+"</bdi>";')

# --- mission chips ---
rep('<span>قدم "+fa(Math.min(doneCount+ (st.completed?0:1),steps.length))+" از "+fa(steps.length)+"</span>',
    '<span>قدم <bdi class=\'num\'>"+fa(Math.min(doneCount+ (st.completed?0:1),steps.length))+"/"+fa(steps.length)+"</bdi></span>')
rep('"<span>مرور خطا: "+fa(due)+"</span>"',
    '"<span>مرور خطا: <bdi class=\'num\'>"+fa(due)+"</bdi></span>"')
rep('" · قدم "+fa(idx+1)+" از "+fa(steps.length)+": "',
    '" · قدم <bdi class=\'num\'>"+fa(idx+1)+"/"+fa(steps.length)+"</bdi>: "')

# --- nav position fractions (lesson/grammar/course/writing/pair) ---
s = re.sub(r"(<span class='nav-pos'>\"\+faNum\([^)]*\)\+)\" از \"(\+faNum\([^)]*\)\+\"</span>)",
           lambda m: m.group(1) + '"/"' + m.group(2), s)
s = s.replace("<span class='nav-pos'>", "<span class='nav-pos num'>")
s = s.replace('<span class="nav-pos">', '<span class="nav-pos num">')

# --- previously solved lesson exercise: no pre-coloured answer ---
rep("""    if(state.correct[correctKey(state.lesson,j)]){
      div.querySelector('[data-opt="'+ex.answer+'"]').classList.add("correct");
      fb.className="feedback show ok";
      fb.textContent="این تمرین را قبلاً درست حل کرده‌ای. "+ex.why;
    }""",
"""    if(state.correct[correctKey(state.lesson,j)]){
      fb.className="feedback show ok";
      fb.textContent="این تمرین را قبلاً درست حل کرده‌ای؛ برای دیدن پاسخ دوباره انتخاب کن.";
    }""")

# --- ladder native quiz: no pre-colour from stored answer ---
s = s.replace('if(answered!=null){if(oi===rightIdx)cls+=" right";else if(oi===answered)cls+=" wrong";}',
              '/* colours only after a fresh click */')
s = s.replace('h+="<div class=\\"ladder-fb\\">"+(answered===rightIdx?"درست است؛ این همان جملهٔ گفتاری است.":"نه؛ نسخهٔ طبیعی با سبز مشخص شده.")+"</div>";',
              'h+="<div class=\\"ladder-fb\\">قبلاً جواب داده‌ای؛ برای دیدن رنگ پاسخ دوباره انتخاب کن.</div>";')

# --- block title direction: German titles LTR ---
rep('var t=bl.t,d=bl.data,head=bl.title?"<h4>"+esc(bl.title)+"</h4>":"";',
    'var t=bl.t,d=bl.data,head=bl.title?(/[\\u0600-\\u06FF]/.test(bl.title)?"<h4>"+esc(bl.title)+"</h4>":"<h4 dir=\'ltr\' style=\'text-align:left\'>"+esc(bl.title)+"</h4>"):"";')

# --- global answer lock: first click only, colours after answering ---
lock = """
<script>
/* bidi-answer-fix-v1: lock quiz options after first answer */
(function(){
  document.addEventListener("click",function(ev){
    var btn=ev.target.closest?ev.target.closest("button.opt,button.ladder-opt"):null;
    if(!btn)return;
    var box=btn.closest(".ex,.news-q,.ladder-q,.listen-opts");
    if(!box)return;
    if(box.dataset.answered){ev.preventDefault();ev.stopPropagation();return;}
    box.dataset.answered="1";box.classList.add("answered");
    setTimeout(function(){
      box.querySelectorAll("button.opt,button.ladder-opt").forEach(function(b){b.disabled=true;});
    },0);
  },true);
})();
</script>
"""
if "lock quiz options after first answer" not in s:
    s = s.replace("</body>", lock + "</body>", 1)


# --- slash fractions in Persian sentences read reversed: reword ---
s = s.replace("۳۰/۹۰ روزه", "۳۰ یا ۹۰ روزه")
rep("واحد فعلی: '+esc(u.level)+' · '+esc(u.title)",
    "واحد فعلی: <bdi class=num>'+esc(u.level)+'</bdi> · '+esc(u.title)")

idx.write_text(s, encoding="utf-8")
print("index changed:", s != orig, len(orig), "->", len(s))

# --- content-data.js wording ---
cd = ROOT / "content-data.js"
c = cd.read_text(encoding="utf-8"); corig = c
for n in "۱۲۳۴":
    c = c.replace(f"ساختار زبان مجموعه Sprachbausteine {n}",
                  f"ساختار زبان، مجموعهٔ {n} (Sprachbausteine)")
c = c.replace("برای هر جای خالی (۱–۱۰) گزینه درست را انتخاب کنید. (Sprachbausteine Teil 1)",
              "برای هر جای خالی از ۱ تا ۱۰ گزینهٔ درست را انتخاب کنید. این بخش اول Sprachbausteine است.")
c = c.replace("برای هر جای خالی (۱–۱۰) گزینه درست را انتخاب کنید. (Sprachbausteine Teil 2)",
              "برای هر جای خالی از ۱ تا ۱۰ گزینهٔ درست را انتخاب کنید. این بخش دوم Sprachbausteine است.")
cd.write_text(c, encoding="utf-8")
print("content changed:", c != corig)
