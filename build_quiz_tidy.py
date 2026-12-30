#!/usr/bin/env python3
"""Tidy quiz cards: equal full-width options, isolated Latin runs, stable bidi.
Fixes ragged shrink-fit option pills and broken mixed Persian/German lines
in queue (بسته تازه), batch (جعبه‌ابزار) and podcast quizzes."""
import sys

path = sys.argv[1]
s = open(path, encoding='utf-8').read()
orig = s

CSS = """
/* quiz-tidy-v1: مرتب‌سازی نوشته‌های تمرین */
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
.qz-card{padding:16px!important;margin:12px 0!important;max-width:100%}
.qz-q{display:flex;gap:9px;align-items:flex-start;line-height:1.9;font-size:1.02rem;margin:0 0 12px}
.qz-num{flex:0 0 auto;display:grid;place-items:center;min-width:30px;height:30px;padding:0 6px;
  border-radius:999px;background:var(--navy);color:#fff;font-weight:900;font-size:.92rem;line-height:1;margin-top:3px}
.qz-qtext{flex:1;min-width:0;overflow-wrap:break-word}
.qz-qtext .ltr,.qz-opt .ltr{direction:ltr;unicode-bidi:isolate}
.qz-opts{display:grid;gap:8px}
.qz-opt{display:block;width:100%;max-width:100%;text-align:start;white-space:normal;
  border:1.5px solid var(--amber-line,#e0a83c);background:var(--amber-soft,#fdf0d3);color:var(--amber-ink);
  border-radius:16px;padding:11px 14px;min-height:52px;font:inherit;font-weight:800;line-height:1.75;
  overflow-wrap:break-word;cursor:pointer}
.qz-opt:active{transform:translateY(1px)}
.qz-feed{min-height:1.9em;margin:8px 0 0;line-height:1.9}
#queueBody .phrase-card,#batchBody .phrase-card{max-width:100%;overflow-wrap:break-word}
#queueBody button,#batchBody button{max-width:100%}
"""

HELPER = """<script>
/* mix-text-v1: جداسازی جهت تکه‌های لاتین در متن مخلوط فارسی/آلمانی */
window.mixText=function(s){
  var e=String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
  return e.replace(/[«„"']?[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß0-9]*(?:[ .,!?;:'’()\\/-][A-Za-zÄÖÜäöüß0-9]+)*[»"']?/g,
    function(m){return "<span class='ltr' dir='ltr'>"+m+"</span>";});
};
</script>
"""

def rep(old, new, count=1):
    global s
    assert old in s, 'anchor missing: ' + old[:90]
    s = s.replace(old, new, count)

if 'quiz-tidy-v1' not in s:
    rep('</style>', CSS + '</style>', 1)
if 'mix-text-v1' not in s:
    rep('</head>', HELPER + '</head>', 1)

# --- queue quiz (بسته تازه) ---
rep(
  """return "<div class='phrase-card' style='padding:14px;margin:10px 0'><b>"+fa(qi+1)+". "+esc(q[0])+"</b>"+
  q[1].map(function(opt,oi){return "<div><button class='chip' data-qq='"+qi+"' data-qo='"+oi+"' style='margin:4px 0'>"+esc(opt)+"</button></div>";}).join("")+
  "<p class='mini' id='qFeed"+qi+"'></p></div>";""",
  """return "<div class='phrase-card qz-card'><div class='qz-q'><span class='qz-num'>"+fa(qi+1)+"</span><b class='qz-qtext'>"+mixText(q[0])+"</b></div><div class='qz-opts'>"+
  q[1].map(function(opt,oi){return "<button type='button' class='qz-opt' dir='auto' data-qq='"+qi+"' data-qo='"+oi+"'>"+mixText(opt)+"</button>";}).join("")+
  "</div><p class='mini qz-feed' id='qFeed"+qi+"'></p></div>";""")

# --- batch quiz (جعبه‌ابزار) ---
rep(
  """return "<div class='phrase-card' style='padding:14px;margin:10px 0'><b>"+fa(qi+1)+". "+esc(q[0])+"</b>"+
  q[1].map(function(o,oi){return "<button class='chip' style='display:block;width:100%;text-align:right;margin:6px 0' data-bq='"+qi+"-"+oi+"'>"+esc(o)+"</button>";}).join("")+
  "<p class='mini' id='bfb-"+qi+"'></p></div>";""",
  """return "<div class='phrase-card qz-card'><div class='qz-q'><span class='qz-num'>"+fa(qi+1)+"</span><b class='qz-qtext'>"+mixText(q[0])+"</b></div><div class='qz-opts'>"+
  q[1].map(function(o,oi){return "<button type='button' class='qz-opt' dir='auto' data-bq='"+qi+"-"+oi+"'>"+mixText(o)+"</button>";}).join("")+
  "</div><p class='mini qz-feed' id='bfb-"+qi+"'></p></div>";""")

# --- podcast quiz (درک مطلب) ---
rep(
  """return "<div class='phrase-card' style='padding:14px;margin:10px 0'><b>"+fa(qi+1)+". "+esc(q[0])+"</b>"+
    q[1].map(function(o,oi){return "<button class='chip' style='display:block;width:100%;text-align:right;margin:6px 0;padding:10px' data-podq='"+qi+"-"+oi+"'>"+esc(o)+"</button>";}).join("")+
    "<p class='mini' id='podfb-"+qi+"'></p></div>";""",
  """return "<div class='phrase-card qz-card'><div class='qz-q'><span class='qz-num'>"+fa(qi+1)+"</span><b class='qz-qtext'>"+mixText(q[0])+"</b></div><div class='qz-opts'>"+
    q[1].map(function(o,oi){return "<button type='button' class='qz-opt' dir='auto' data-podq='"+qi+"-"+oi+"'>"+mixText(o)+"</button>";}).join("")+
    "</div><p class='mini qz-feed' id='podfb-"+qi+"'></p></div>";""")

assert s != orig
open(path, 'w', encoding='utf-8').write(s)
print('patched', path, len(orig), '->', len(s))
