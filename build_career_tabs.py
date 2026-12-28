import pathlib
p=pathlib.Path(__file__).with_name('index.html'); s=p.read_text(encoding='utf-8')
css="""
/* career bounded tabs */
.career-head{border:1px solid var(--line);border-radius:20px;padding:18px;background:var(--surface);box-shadow:var(--shadow)}
.career-stats{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}.career-stats span{background:var(--surface2);border:1px solid var(--line);border-radius:999px;padding:6px 12px;font-size:.9rem;font-weight:700}
.career-tabs{position:sticky;top:8px;z-index:20;display:flex;gap:6px;overflow-x:auto;padding:8px;margin:14px 0;background:var(--surface);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);scrollbar-width:none}
.career-tabs button{flex:1 0 auto;border:0;border-radius:12px;padding:11px 14px;background:transparent;color:var(--text);font:inherit;font-weight:900;cursor:pointer}
.career-tabs button.active{background:var(--teal,#0f766e);color:#fff}
.career-panel{border:1px solid var(--line);border-radius:20px;padding:18px;background:var(--surface);box-shadow:var(--shadow)}
.chapter-grid{display:grid;grid-template-columns:1fr;gap:10px}@media(min-width:640px){.chapter-grid{grid-template-columns:1fr 1fr}}
.chapter-card{text-align:right;border:1.5px solid var(--line);border-radius:16px;padding:16px;background:var(--surface2);color:var(--text);font:inherit;cursor:pointer}
.chapter-card b{display:block;font-size:1.05rem;margin-bottom:6px}.chapter-card .de{color:var(--muted)}.chapter-card small{display:block;margin-top:10px;font-weight:700}
.chapter-progress{height:8px;border-radius:99px;background:var(--line);overflow:hidden;margin-top:10px}.chapter-progress i{display:block;height:100%;background:var(--amber,#f59e0b)}
.sub-tabs{display:flex;gap:6px;overflow-x:auto;padding:6px;margin:12px 0;background:var(--surface2);border-radius:14px;scrollbar-width:none}
.sub-tabs button{flex:1 0 auto;border:0;border-radius:10px;padding:9px 12px;background:transparent;color:var(--text);font:inherit;font-weight:900;cursor:pointer}.sub-tabs button.active{background:var(--surface);box-shadow:var(--shadow)}
.back-row{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
"""
if 'career bounded tabs' not in s:
    s=s.replace('</style>',css+'</style>',1)
start=s.index('function openCareer(i){'); end=s.index('function showOnly(id){')
new=r'''function openCareer(i){
  var m=CAREER_TRACKS[i]; var chapters=m[9]||[];
  function chapterDone(c){var d=0;for(var q=0;q<c[10];q++)if(state.careerCorrect[m[0]+"#"+(c[9]+q)])d++;return d;}
  var tabs=[["chapters","فصل‌ها"],["words","واژه‌ها"],["talk","جمله و گفت‌وگو"],["ex","تمرین‌ها"],["road","نقشه راه"]];
  if(!chapters.length)tabs=tabs.slice(1);
  var defaultTab=chapters.length?"chapters":"words";
  $("careerDetail").innerHTML="<section><div class='career-head'><h3>"+m[1]+"</h3><div class='de'>"+m[2]+"</div><p>"+m[3]+"</p><div class='career-stats'><span>"+faNum(chapters.length)+" فصل</span><span>"+faNum(m[4].length)+" واژه</span><span>"+faNum(m[5].length)+" جمله</span><span>"+faNum(m[6].length)+" تمرین</span></div></div>"+
  "<nav class='career-tabs' aria-label='بخش‌های مسیر شغلی'>"+tabs.map(function(t){return "<button data-career-tab='"+t[0]+"' class='"+(t[0]===defaultTab?"active":"")+"'>"+t[1]+"</button>";}).join("")+"</nav><div id='careerPanel'></div></section>";
  function panel(html){$("careerPanel").innerHTML="<div class='career-panel'>"+html+"</div>";}
  function bindSpeak(){
    document.querySelectorAll("[data-role-speak]").forEach(function(b){b.onclick=function(){speak(m[8][+b.getAttribute("data-role-speak")][1],"passenger");};});
    document.querySelectorAll("[data-ch-speak]").forEach(function(b){b.onclick=function(){var a=b.getAttribute("data-ch-speak").split("-");speak(chapters[+a[0]][5][+a[1]][0],"passenger");};});
  }
  function showChapters(){
    panel("<h4>فصل‌های تخصصی ("+faNum(chapters.length)+")</h4><p class='mini'>یک فصل را انتخاب کن؛ فقط همان فصل باز می‌شود.</p><div class='pflege-tools'><input id='chapterSearch' type='search' placeholder='جست‌وجوی فصل…' aria-label='جست‌وجوی فصل'></div><div class='chapter-grid'>"+
    chapters.map(function(c,j){var d=chapterDone(c);return "<button class='chapter-card' data-open-chapter='"+j+"'><b>"+faNum(j+1)+". "+c[1]+"</b><span class='de'>"+c[2]+"</span><small>"+faNum(c[4].length)+" واژه · تمرین "+faNum(d)+" از "+faNum(c[10])+"</small><span class='chapter-progress'><i style='width:"+(c[10]?Math.round(d*100/c[10]):0)+"%'></i></span></button>";}).join("")+
    "</div><div class='safety-note' style='margin-top:14px'>"+(m[10]||"مرز حرفه‌ای: این آموزش زبان است؛ در کار واقعی مقررات و حدود صلاحیت خودت مقدم است.")+"</div>");
    document.querySelectorAll("[data-open-chapter]").forEach(function(b){b.onclick=function(){showChapter(+b.getAttribute("data-open-chapter"),"words");};});
    var q=$("chapterSearch"); q.oninput=function(){var v=q.value.trim().toLowerCase();document.querySelectorAll(".chapter-card").forEach(function(el){el.style.display=(!v||el.textContent.toLowerCase().indexOf(v)>-1)?"":"none";});};
  }
  function showChapter(j,sub){
    var c=chapters[j]; var d=chapterDone(c);
    var subs=[["words","واژه‌ها"],["sent","جمله‌ها"],["dialog","گفت‌وگو"],["check","چک‌لیست"]];
    var body="";
    if(sub==="words")body=c[4].map(function(v){return "<div class='vocab-card'><div><b class='de'>"+v[0]+"</b><br><small class='de'>"+v[2]+"</small></div><div>"+v[1]+"</div></div>";}).join("");
    else if(sub==="sent")body=c[5].map(function(e,k){return "<div class='example-line'><div class='de'>"+e[0]+"</div><div>"+e[1]+"</div><button class='speak-mini' data-ch-speak='"+j+"-"+k+"' type='button'>▶ بشنو</button></div>";}).join("");
    else if(sub==="dialog")body=c[6].map(function(r){return "<div class='role-line'><div class='who'>"+r[0]+"</div><div class='body'><div class='de'>"+r[1]+"</div><div>"+r[2]+"</div></div></div>";}).join("");
    else body=c[7].map(function(x,k){return "<label class='skill-check'><input type='checkbox' data-skill='"+c[0]+"-"+k+"'> "+x+"</label>";}).join("")+"<p class='mini'>تمرین این فصل: شماره‌های "+faNum(c[9]+1)+" تا "+faNum(c[9]+c[10])+" در تب «تمرین‌ها».</p>";
    panel("<div class='back-row'><button class='ctl' id='chapterBack'>→ همه فصل‌ها</button><span class='mini'>فصل "+faNum(j+1)+" از "+faNum(chapters.length)+" · تمرین "+faNum(d)+" از "+faNum(c[10])+"</span></div><h4>"+c[1]+"</h4><div class='de'>"+c[2]+"</div><p>"+c[3]+"</p>"+
    "<nav class='sub-tabs'>"+subs.map(function(t){return "<button data-sub='"+t[0]+"' class='"+(t[0]===sub?"active":"")+"'>"+t[1]+"</button>";}).join("")+"</nav>"+body+
    "<div class='lesson-nav'><button class='ctl' id='chPrev'>→ فصل قبلی</button><button class='ctl' id='chNext'>فصل بعدی ←</button></div>");
    $("chapterBack").onclick=showChapters;
    document.querySelectorAll("[data-sub]").forEach(function(b){b.onclick=function(){showChapter(j,b.getAttribute("data-sub"));};});
    $("chPrev").disabled=j===0;$("chNext").disabled=j===chapters.length-1;
    $("chPrev").onclick=function(){showChapter(j-1,"words");};$("chNext").onclick=function(){showChapter(j+1,"words");};
    var checks={};try{checks=JSON.parse(localStorage.getItem("pflege-skill-checks")||"{}");}catch(e){}
    document.querySelectorAll("[data-skill]").forEach(function(box){box.checked=!!checks[box.getAttribute("data-skill")];box.onchange=function(){checks[box.getAttribute("data-skill")]=box.checked;localStorage.setItem("pflege-skill-checks",JSON.stringify(checks));};});
    bindSpeak(); $("careerPanel").scrollIntoView({behavior:"smooth",block:"start"});
  }
  function showTab(tab){
    document.querySelectorAll("[data-career-tab]").forEach(function(b){b.classList.toggle("active",b.getAttribute("data-career-tab")===tab);});
    if(tab==="chapters")showChapters();
    else if(tab==="words")panel("<h4>واژه‌های کاری ("+faNum(m[4].length)+")</h4><div class='vocab-list'>"+m[4].map(function(v){return "<span class='de'>"+v+"</span>";}).join("")+"</div>");
    else if(tab==="talk")panel("<h4>جمله‌های کاری ("+faNum(m[5].length)+")</h4>"+m[5].map(function(e){return "<div class='example-line'><div class='de'>"+e[0]+"</div><div>"+e[1]+"</div></div>";}).join("")+"<h4>نقش‌بازی گفتاری</h4><p class='mini'>هر خط را بلند بگو، بعد با دکمه شنیدن مقایسه کن.</p>"+m[8].map(function(r,j){return "<div class='role-line'><div class='who'>"+r[0]+"</div><div class='body'><div class='de'>"+r[1]+"</div><div>"+r[2]+"</div></div><button class='speak-mini' data-role-speak='"+j+"' type='button'>▶ بشنو</button></div>";}).join(""));
    else if(tab==="ex"){panel("<h4>تمرین‌ها ("+faNum(m[6].length)+")</h4>"+exerciseHtml("career",m[0],m[6]));bindModuleExercises("career",CAREER_TRACKS);}
    else panel("<h4>نقشه راه</h4><div class='roadmap'>"+m[7]+"</div>");
    bindSpeak();
  }
  document.querySelectorAll("[data-career-tab]").forEach(function(b){b.onclick=function(){showTab(b.getAttribute("data-career-tab"));};});
  showTab(defaultTab);
  $("careerDetail").scrollIntoView({behavior:"smooth",block:"start"});
}
'''
s=s[:start]+new+s[end:]
p.write_text(s,encoding='utf-8'); print('ok',len(s))
