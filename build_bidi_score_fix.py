#!/usr/bin/env python3
"""bidi-score-fix-v1: Persian score inside LTR .play-q rendered reversed
("از ۵ ۲"), and multi-digit Persian numerals wrapped in dir=rtl <bdi>
rendered digit-reversed ("۱۰" as "۰۱"). Fix both; content/progress untouched."""
import pathlib, sys
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "bidi-score-fix-v1" in s:
    print("already applied"); sys.exit(0)

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"{old[:90]!r} count={s.count(old)}"
    s = s.replace(old, new, n)

# 1) score line: Persian text must be RTL, not inherit .play-q ltr
rep("""    '<div class="play-q">'+faNum(playScore)+" از "+faNum(playItems.length)+'</div>'+""",
    """    '<div class="play-q play-score" dir="rtl">'+faNum(playScore)+" از "+faNum(playItems.length)+'</div>'+""")
rep(".play-q{font-size:1.7rem;font-weight:900;direction:ltr;margin:14px 0 4px;line-height:1.5}",
    ".play-q{font-size:1.7rem;font-weight:900;direction:ltr;margin:14px 0 4px;line-height:1.5}\n"
    "/* bidi-score-fix-v1 */\n.play-score{direction:rtl}")

# 2) numerals: isolate LTR so digit order is preserved (۱۰ not ۰۱);
#    position in the RTL sentence is still handled by isolation.
rep('''      b.setAttribute("dir", m[1] ? "ltr" : (/[\\u06F0-\\u06F9]/.test(tok)?"rtl":"ltr"));''',
    '''      b.setAttribute("dir", "ltr"); // bidi-score-fix-v1: digit order */''')

# 3) let the fixer process the RTL score (play-q skip is for German words)
rep('''         el.classList.contains("cw-word")||el.classList.contains("play-q")||''',
    '''         el.classList.contains("cw-word")||(el.classList.contains("play-q")&&!el.classList.contains("play-score"))||''')

p.write_text(s, encoding="utf-8")
print("ok", len(s))
