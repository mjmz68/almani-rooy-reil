#!/usr/bin/env python3
"""QA fix v1: continue->next lesson, exercise pagination, career tabs wrap,
challenge scroll/visibility, course sections collapsed, bidi colon+digits."""
import pathlib, sys
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "qa-fix-v1" in s:
    print("already applied"); sys.exit(0)

def rep(old, new, n=1):
    global s
    assert s.count(old) >= n, f"not found: {old[:90]!r} count={s.count(old)}"
    s = s.replace(old, new, n)

# ---------- CSS ----------
css = """
/* qa-fix-v1 */
.career-tabs{display:grid;grid-template-columns:repeat(3,1fr);overflow:visible}
.career-tabs button{padding:10px 4px;font-size:.94rem;white-space:nowrap}
.sub-tabs{display:grid;grid-template-columns:repeat(4,1fr);overflow:visible}
.sub-tabs button{padding:9px 2px;font-size:.92rem;white-space:nowrap}
.ex-pager{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:12px 0;padding:8px;background:var(--surface);border:1px solid var(--line);border-radius:16px}
.ex-pager .ctl{min-height:44px;padding:8px 14px}
.ex-pager .ex-page-info{font-weight:800;font-size:.92rem;text-align:center}
.course-toggle{margin-top:10px}
#playStage,#careerPanel,#courseDetail{scroll-margin-top:76px}
@media(max-width:420px){.career-tabs button{font-size:.88rem}.sub-tabs button{font-size:.86rem}}
"""
rep("/* bidi-fix-v1 */", css + "\n/* bidi-fix-v1 */")

# ---------- generic exercise pagination (global, hoisted) ----------
pager_fn = """
/* qa-fix-v1: show exercises 6 at a time instead of one long stack */
function paginateExercises(container){
  if(!container) return;
  var items=Array.prototype.slice.call(container.querySelectorAll(":scope > .ex"));
  if(items.length<=6) return;
  var page=0, per=6, pages=Math.ceil(items.length/per);
  var pager=document.createElement("div"); pager.className="ex-pager";
  pager.innerHTML='<button class="ctl" type="button" data-ex-prev>→ قبلی</button><span class="ex-page-info"></span><button class="ctl" type="button" data-ex-next>بعدی ←</button>';
  items[0].parentNode.insertBefore(pager,items[0]);
  function draw(scroll){
    items.forEach(function(el,i){ el.style.display=(i>=page*per&&i<(page+1)*per)?"":"none"; });
    pager.querySelector(".ex-page-info").textContent="تمرین "+faNum(page*per+1)+" تا "+faNum(Math.min(items.length,(page+1)*per))+" از "+faNum(items.length);
    pager.querySelector("[data-ex-prev]").disabled=page===0;
    pager.querySelector("[data-ex-next]").disabled=page===pages-1;
    if(scroll) pager.scrollIntoView({behavior:"smooth",block:"start"});
  }
  pager.querySelector("[data-ex-prev]").onclick=function(){ if(page>0){page--;draw(true);} };
  pager.querySelector("[data-ex-next]").onclick=function(){ if(page<pages-1){page++;draw(true);} };
  draw(false);
}
"""
rep("function exerciseHtml(kind,id,exercises){", pager_fn + "\nfunction exerciseHtml(kind,id,exercises){")

# lesson exercises paginate
rep("    box.appendChild(div);\n  });\n  updateScore();\n}",
    "    box.appendChild(div);\n  });\n  paginateExercises(box);\n  updateScore();\n}")
# career exercises paginate
rep('else if(tab==="ex"){panel("<h4>تمرین‌ها ("+faNum(m[6].length)+")</h4>"+exerciseHtml("career",m[0],m[6]));bindModuleExercises("career",CAREER_TRACKS);}',
    'else if(tab==="ex"){panel("<h4>تمرین‌ها ("+faNum(m[6].length)+")</h4>"+exerciseHtml("career",m[0],m[6]));bindModuleExercises("career",CAREER_TRACKS);paginateExercises($("careerPanel").querySelector(".career-panel"));}' )
# course item exercises paginate (detail box direct .ex children)
rep('  $("courseDetail").innerHTML=html;',
    '  $("courseDetail").innerHTML=html; paginateExercises($("courseDetail").querySelector(".detail-box"));')

# ---------- openLesson/openReview hide every other view ----------
rep('''  setTab("phrases");
  $("homeView").classList.add("hidden"); $("grammarView").classList.add("hidden"); $("careerView").classList.add("hidden");
  $("lessonView").classList.remove("hidden");
  window.scrollTo(0,0);''',
    '''  setTab("phrases");
  showOnly("lessonView");''')
rep('''  setTab("cards");
  $("homeView").classList.add("hidden"); $("grammarView").classList.add("hidden"); $("careerView").classList.add("hidden");
  $("lessonView").classList.remove("hidden");
  window.scrollTo(0,0);''',
    '''  setTab("cards");
  showOnly("lessonView");''')

# ---------- daily challenge: bring the challenge itself into view ----------
rep('''  openLesson(seed % LESSONS.length);
  setTab("play");
  startPlay("artikel", true);''',
    '''  openLesson(seed % LESSONS.length);
  setTab("play");
  startPlay("artikel", true);
  requestAnimationFrame(function(){ var st=$("playStage"); if(st) st.scrollIntoView({behavior:"smooth",block:"start"}); });''')

# ---------- course sections collapsed ----------
rep('''d.innerHTML="<h3 style='margin-top:0'>"+esc(sec.title_fa)+"</h3><div class='de'>"+esc(sec.title_de)+"</div><p class='section-sub'>"+esc(sec.desc_fa)+"</p><p class='mini'>"+faNum(sec.items.length)+" آیتم · "+faNum(freeN)+" رایگان · "+faNum(totalEx)+" تمرین · درست انجام‌شده: "+faNum(courseDoneCount(sec))+"</p><div class='grammar-grid'></div>";''',
    '''d.innerHTML="<h3 style='margin-top:0'>"+esc(sec.title_fa)+"</h3><div class='de'>"+esc(sec.title_de)+"</div><p class='section-sub'>"+esc(sec.desc_fa)+"</p><p class='mini'>"+faNum(sec.items.length)+" آیتم · "+faNum(freeN)+" رایگان · "+faNum(totalEx)+" تمرین · درست انجام‌شده: "+faNum(courseDoneCount(sec))+"</p><button class='ctl course-toggle' type='button' aria-expanded='false'>دیدن آیتم‌های این بخش</button><div class='grammar-grid hidden'></div>";''')
rep('''      b.addEventListener("click",function(){openCourseItem(si,ii);});
      grid.appendChild(b);
    });
    box.appendChild(d);''',
    '''      b.addEventListener("click",function(){openCourseItem(si,ii);});
      grid.appendChild(b);
    });
    var tg=d.querySelector(".course-toggle");
    tg.addEventListener("click",function(){var open=grid.classList.toggle("hidden")===false;tg.setAttribute("aria-expanded",open?"true":"false");tg.textContent=open?"بستن آیتم‌های این بخش":"دیدن آیتم‌های این بخش";});
    box.appendChild(d);''')

# ---------- continue = next unfinished lesson/item, not the long list ----------
cont = """
/* qa-fix-v1: «ادامه مسیر یادگیری» مستقیم به درس بعدی ناتمام می‌رود */
function continueLearning(){
  var level="A1";
  try{var prof=JSON.parse(localStorage.getItem("almani-today-profile-v1")||"null");if(prof&&prof.level)level=prof.level;}catch(e){}
  if(level==="B1"||level==="B2"){
    showOnly("courseView");
    loadCourse(function(){
      renderCourse();
      var done={};try{done=JSON.parse(localStorage.getItem("course-correct")||"{}");}catch(e){}
      for(var si=0;si<window.CONTENT_SECTIONS.length;si++){
        var sec=window.CONTENT_SECTIONS[si];
        for(var ii=0;ii<sec.items.length;ii++){
          var it=sec.items[ii];
          if(!itemUnlocked(it))continue;
          var left=it.exercises.some(function(e,j){return e[1].length&&!done[it.id+"#"+j];});
          if(left||!it.exercises.length){openCourseItem(si,ii);return;}
        }
      }
    });
    return;
  }
  var idx=LESSONS.findIndex(function(l,i){return (l.level||"A1")===level&&!lessonDone(i);});
  if(idx<0)idx=LESSONS.findIndex(function(l,i){return !lessonDone(i);});
  if(idx<0)idx=0;
  openLesson(idx);
}
"""
rep("function openCourse(){showOnly(\"courseView\");loadCourse(renderCourse);}",
    "function openCourse(){showOnly(\"courseView\");loadCourse(renderCourse);}" + cont)
rep('$("courseBtn").addEventListener("click",openCourse);',
    '$("courseBtn").addEventListener("click",continueLearning);')

# ---------- bidi: colon stays with Latin token; Latin digits -> Persian in fa text ----------
rep('''    "("+LATIN+"(?:[ ]"+LATIN+")*)" +                       // 1 latin phrase''',
    '''    "("+LATIN+"(?:[ ]"+LATIN+")*:?)" +                      // 1 latin phrase (+colon)''')
rep('''      b.textContent=tok;''',
    '''      if(m[2]&&/[\\u0600-\\u06FF]/.test(text)) tok=tok.replace(/[0-9]/g,function(d){return "۰۱۲۳۴۵۶۷۸۹"[+d];});
      b.textContent=tok;''')

p.write_text(s, encoding="utf-8")
print("patched", len(s))
