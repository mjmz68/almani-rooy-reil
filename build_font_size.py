#!/usr/bin/env python3
"""Lesson font-size setting: 4 sizes, persisted, applied to lesson/course/
grammar/career/writing/news reading text. Content/progress untouched."""
import pathlib, sys
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "font-size-v1" in s:
    print("already applied"); sys.exit(0)

def rep(old, new, n=1):
    global s
    assert s.count(old) >= n, f"not found: {old[:90]!r} count={s.count(old)}"
    s = s.replace(old, new, n)

# early apply (no flash) inside existing head theme script
rep('''}catch(e){}
</script>''',
'''  var savedFs = parseFloat(localStorage.getItem("almani-lesson-font-v1"));
  if([0.9,1,1.15,1.3].indexOf(savedFs) >= 0){
    document.documentElement.style.setProperty("--lesson-fs", savedFs);
  }
}catch(e){}
</script>''')

css = """
/* font-size-v1: اندازه متن درس */
:root{--lesson-fs:1}
.font-size-bar{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:14px 0 4px;
  background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:8px 10px}
.font-size-bar .fs-label{font-weight:900;font-size:.92rem;white-space:nowrap}
.font-size-bar .fs-opts{display:flex;gap:6px;flex:1;min-width:0}
.font-size-bar button{flex:1;min-width:0;min-height:44px;border:1.5px solid var(--line);
  background:var(--surface2);color:var(--ink);border-radius:12px;padding:6px 2px;
  font-weight:800;font-size:.9rem;white-space:nowrap;cursor:pointer}
.font-size-bar button[aria-pressed="true"]{background:var(--tab-sel-bg);color:var(--tab-sel-ink);border-color:var(--tab-sel-bg)}
.font-size-bar button:focus-visible{outline:3px solid var(--amber);outline-offset:2px}
@media(max-width:420px){.font-size-bar .fs-label{width:100%}.font-size-bar button{font-size:.86rem}}
/* scaled reading text (navigation/buttons/headings stay fixed) */
.lesson-head p{font-size:calc(1rem * var(--lesson-fs));line-height:1.85}
.phrase .de{font-size:calc(1.14rem * var(--lesson-fs));line-height:1.7}
.phrase .fa{font-size:calc(1rem * var(--lesson-fs));line-height:1.85}
.tip{font-size:calc(1rem * var(--lesson-fs));line-height:1.85}
.face .meaning{font-size:calc(1.5rem * var(--lesson-fs))}
.face .example{font-size:calc(.98rem * var(--lesson-fs));line-height:1.8}
.face .plural{font-size:calc(1rem * var(--lesson-fs))}
.ex .ex-q{font-size:calc(1.05rem * var(--lesson-fs));line-height:1.8}
.ex .ex-q .de{font-size:calc(1.12rem * var(--lesson-fs))}
.opt{font-size:calc(1rem * var(--lesson-fs));line-height:1.8}
.feedback{font-size:calc(1rem * var(--lesson-fs));line-height:1.85}
.detail-box p,.detail-box li,.detail-box td{font-size:calc(1rem * var(--lesson-fs));line-height:1.85}
.career-panel p,.career-panel li{font-size:calc(1rem * var(--lesson-fs));line-height:1.85}
.role-line{font-size:calc(1rem * var(--lesson-fs));line-height:1.8}
.cw-card .cw-meaning{font-size:calc(1.05rem * var(--lesson-fs))}
.news-text{font-size:calc(1.05rem * var(--lesson-fs));line-height:1.9}
.news-title-de{font-size:calc(1.15rem * var(--lesson-fs))}
.vocab-chip{font-size:calc(.95rem * var(--lesson-fs))}
.template-box,.write-area{font-size:calc(1rem * var(--lesson-fs))}
.chapter-card .de{font-size:calc(1rem * var(--lesson-fs))}
"""
rep("/* qa-fix-v1 */", css + "\n/* qa-fix-v1 */")

js = """
/* font-size-v1: کنترل اندازه متن درس، ذخیره روی همین مرورگر */
(function(){
  var SIZES=[{v:0.9,label:"کوچک"},{v:1,label:"معمولی"},{v:1.15,label:"بزرگ"},{v:1.3,label:"خیلی بزرگ"}];
  var KEY="almani-lesson-font-v1";
  function current(){
    var v=parseFloat(localStorage.getItem(KEY));
    return SIZES.some(function(x){return x.v===v;}) ? v : 1;
  }
  function apply(v,save){
    document.documentElement.style.setProperty("--lesson-fs",v);
    if(save){ try{ localStorage.setItem(KEY,String(v)); }catch(e){} }
    document.querySelectorAll(".font-size-bar button[data-fs]").forEach(function(b){
      b.setAttribute("aria-pressed", parseFloat(b.getAttribute("data-fs"))===v ? "true" : "false");
    });
  }
  function bar(){
    var d=document.createElement("div");
    d.className="font-size-bar";
    d.setAttribute("role","group");
    d.setAttribute("aria-label","تنظیم اندازه متن درس");
    d.innerHTML='<span class="fs-label">اندازه متن درس</span><span class="fs-opts">'+
      SIZES.map(function(x){
        return '<button type="button" data-fs="'+x.v+'" aria-pressed="false" aria-label="متن '+x.label+'">'+x.label+'</button>';
      }).join("")+'</span>';
    d.querySelectorAll("button[data-fs]").forEach(function(b){
      b.addEventListener("click",function(){ apply(parseFloat(b.getAttribute("data-fs")),true); });
    });
    return d;
  }
  ["lessonView","courseView","grammarView","careerView","writingView","newsView"].forEach(function(id){
    var view=document.getElementById(id);
    if(!view) return;
    var head=view.querySelector(".lesson-head");
    if(head && head.parentNode) head.parentNode.insertBefore(bar(), head.nextSibling);
  });
  apply(current(),false);
})();
"""
# insert before closing body script end: anchor on theme toggle listener block start
rep('$("themeToggle").addEventListener("click",function(){',
    js + '\n$("themeToggle").addEventListener("click",function(){')

p.write_text(s, encoding="utf-8")
print("patched", len(s))
