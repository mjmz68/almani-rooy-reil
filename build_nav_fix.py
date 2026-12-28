#!/usr/bin/env python3
"""nav-fix-v1: previous section closes, new section opens at top instantly.
- No smooth scrolling anywhere (html + all scrollIntoView/scrollTo).
- Opening a detail hides its list/grid; a back-to-list button is prepended.
- showOnly resets details/grids and jumps to top instantly.
Content, IDs and progress keys untouched. Idempotent.
"""
import pathlib, sys

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
orig = s

def rep(old, new, count=1):
    global s
    if new in s and old in new:  # new contains old: already applied
        print("already:", old[:60]); return
    n = s.count(old)
    if n == 0 and new in s:
        print("already:", old[:60]); return
    assert n == count, f"expected {count} of {old[:80]!r}, found {n}"
    s = s.replace(old, new)

# 1) global smooth scroll off
rep("html{scroll-behavior:smooth}", "html{scroll-behavior:auto}")

# 2) helper injected before showOnly
helper = """/* nav-fix-v1: بخش قبلی بسته می‌شود، بخش جدید از بالا و فوری باز می‌شود */
function jumpTop(){ window.scrollTo({top:0,left:0,behavior:"instant"}); }
function focusDetail(detailId,listId){
  var d=$(detailId), l=listId?$(listId):null;
  if(l) l.classList.add("hidden");
  if(d){
    d.classList.remove("hidden");
    if(!d.querySelector(":scope > .detail-back")){
      var b=document.createElement("button");
      b.type="button"; b.className="back-btn detail-back"; b.textContent="→ برگشت به فهرست";
      b.onclick=function(){ d.innerHTML=""; if(l) l.classList.remove("hidden"); jumpTop(); };
      d.insertBefore(b,d.firstChild);
    }
  }
  jumpTop();
}
function resetDetails(){
  [["grammarDetail","grammarGrid"],["careerDetail","careerGrid"],["writingDetail","writingGrid"],
   ["pairDetail","pairGrid"],["courseDetail","courseSections"],["newsDetail","newsList"]].forEach(function(p){
    var d=$(p[0]), l=$(p[1]);
    if(d) d.innerHTML="";
    if(l) l.classList.remove("hidden");
  });
}
function showOnly(id){"""
rep("function showOnly(id){", helper)

# 3) showOnly: reset + instant top (was window.scrollTo(0,0) under smooth html)
rep('''  document.querySelectorAll(".bnav").forEach(function(b){var on=b.id===navMap[id];b.classList.toggle("active",on);if(on)b.setAttribute("aria-current","page");else b.removeAttribute("aria-current");});
  window.scrollTo(0,0);''',
'''  document.querySelectorAll(".bnav").forEach(function(b){var on=b.id===navMap[id];b.classList.toggle("active",on);if(on)b.setAttribute("aria-current","page");else b.removeAttribute("aria-current");});
  resetDetails();
  jumpTop();''')

# 4) detail openers: hide list, open at top instantly
rep('$("grammarDetail").scrollIntoView({behavior:"smooth",block:"start"});',
    'focusDetail("grammarDetail","grammarGrid");')
rep('$("careerDetail").scrollIntoView({behavior:"smooth",block:"start"});',
    'focusDetail("careerDetail","careerGrid");')
rep('$("writingDetail").scrollIntoView({behavior:"smooth",block:"start"});',
    'focusDetail("writingDetail","writingGrid");')
rep('$("pairDetail").scrollIntoView({behavior:"smooth",block:"start"});',
    'focusDetail("pairDetail","pairGrid");')
rep('$("courseDetail").scrollIntoView({behavior:"smooth",block:"start"});',
    'focusDetail("courseDetail","courseSections");')
rep('$("newsDetail").scrollIntoView({behavior:"smooth"});',
    'focusDetail("newsDetail","newsList");')

# 5) remaining smooth scrolls -> instant (same-section moves)
rep('st.scrollIntoView({behavior:"smooth",block:"start"})',
    'st.scrollIntoView({behavior:"instant",block:"start"})')
rep('pager.scrollIntoView({behavior:"smooth",block:"start"})',
    'pager.scrollIntoView({behavior:"instant",block:"start"})')
rep('$("careerPanel").scrollIntoView({behavior:"smooth",block:"start"});',
    '$("careerPanel").scrollIntoView({behavior:"instant",block:"start"});')
rep('b.scrollIntoView({behavior:"smooth",block:"center"})',
    'b.scrollIntoView({behavior:"instant",block:"center"})')
rep('window.scrollTo({top:0,behavior:"smooth"})',
    'window.scrollTo({top:0,behavior:"instant"})')

# 6) lesson tab switch: previous tab already hidden; land at top instantly
rep('''    if(state.reviewAll && t.getAttribute("data-tab")!=="cards"){ openLesson(0); }
    setTab(t.getAttribute("data-tab"));''',
'''    if(state.reviewAll && t.getAttribute("data-tab")!=="cards"){ openLesson(0); }
    setTab(t.getAttribute("data-tab"));
    if(typeof jumpTop==="function") jumpTop();''')

# 7) back-to-list button spacing
rep(".back-btn{background:none;border:0;color:var(--teal);font-weight:800;padding:10px 4px;font-size:1rem}",
    ".back-btn{background:none;border:0;color:var(--teal);font-weight:800;padding:10px 4px;font-size:1rem}\n.detail-back{margin:0 0 12px}")

assert "smooth" not in s.replace("prefers-reduced-motion",""), \
    [l for l in s.splitlines() if "smooth" in l][:5]
if s != orig:
    P.write_text(s, encoding="utf-8")
    print("patched", len(orig), "->", len(s))
else:
    print("no change (already applied)")
