#!/usr/bin/env python3
"""داستان شغلی تعاملی برای هر هفت مسیر + اتصال واژه ذخیره‌شده به جعبه مرور اصلی (SRS).
متن‌ها اصل و سطح A2 هستند؛ فقط مکانیک داستان شاخه‌ای اقتباس شده، هیچ متنی کپی نشده.
"""
from pathlib import Path
import re
P = Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
if "story-v2" in s:
    print("already applied"); raise SystemExit

def rep(old, new, n=1):
    global s
    assert old in s, old[:100]
    s = s.replace(old, new, n)

# --- اتصال به مرور اصلی: واژه‌های داستان (state.srs با متادیتای story) در صف مرور نوشتاری بیایند ---
rep("""function srsDueItems(){
  var now=Date.now(), out=[];
  LESSONS.forEach(function(l){ l.vocab.forEach(function(v){
    var r=state.srs[v._id];
    if(r && r.due<=now) out.push(v);
  });});
  return out;
}""",
"""function srsDueItems(){
  var now=Date.now(), out=[];
  LESSONS.forEach(function(l){ l.vocab.forEach(function(v){
    var r=state.srs[v._id];
    if(r && r.due<=now) out.push(v);
  });});
  Object.keys(state.srs).forEach(function(id){
    var r=state.srs[id];
    if(r && r.story && r.due<=now){
      var parts=String(r.story.de).split(" ");
      var art=(parts.length>1 && /^(der|die|das)$/.test(parts[0]))?parts[0]:"";
      var word=art?parts.slice(1).join(" "):r.story.de;
      var v=[art,word,r.story.plural||"—",r.story.fa,r.story.example||r.story.de];
      v._id=id; out.push(v);
    }
  });
  return out;
}""")

# --- متن سربرگ بخش داستان: دیگر فقط راه‌آهن نیست ---
rep("داستان را بخوان، روی واژه‌های خط‌دار بزن تا معنی‌شان را ببینی، و مسیر داستان را خودت انتخاب کن. هر انتخاب، پایان را عوض می‌کند.",
    "برای هر مسیر شغلی یک داستان هست. داستان را بخوان، روی واژه‌های خط‌دار بزن تا معنی‌شان را ببینی، و مسیر داستان را خودت انتخاب کن. هر انتخاب، پایان را عوض می‌کند. واژه‌ای که ذخیره کنی وارد جعبهٔ مرور اصلی می‌شود.")
rep('aria-label="داستان تعاملی راه‌آهن"', 'aria-label="داستان تعاملی شغلی"')

CSS = """
/* story-v2-css */
.story-picker{display:flex;flex-wrap:nowrap;gap:8px;margin:4px 0 12px;overflow-x:auto;padding-bottom:6px;scrollbar-width:none}
.story-picker .mission-chip{flex:0 0 auto}
.story-picker .mission-chip small{display:block;font-size:.72rem;font-weight:700;opacity:.75}
"""
rep("</style>", CSS + "</style>")

# --- جایگزینی اسکریپت داستان نمونه با نسخه هفت‌مسیره ---
start = s.index("/* story-v1:")
script_start = s.rindex("<script>", 0, start)
script_end = s.index("</script>", start) + len("</script>")
new_js = Path(__file__).with_name("story_all.js").read_text(encoding="utf-8")
s = s[:script_start] + "<script>\n" + new_js + "\n</script>" + s[script_end:]
P.write_text(s, encoding="utf-8")
print("stories-all applied", len(s))
