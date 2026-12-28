#!/usr/bin/env python3
import os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'index.html')
h=open(p).read()
if 'courseView' in h:
    print('already patched'); raise SystemExit
# nav button
h=h.replace('<button class="pill-btn" id="navPair">مکالمه دونفره</button>',
 '<button class="pill-btn" id="navPair">مکالمه دونفره</button><button class="pill-btn" id="navCourse">مسیر کامل A1 تا B2</button><button class="pill-btn" id="navPremium">اشتراک</button>')
# hero button
h=h.replace('<button class="btn btn-ghost" id="pairBtn">مکالمه دونفره</button>',
 '<button class="btn btn-ghost" id="pairBtn">مکالمه دونفره</button><button class="btn btn-amber" id="courseBtn">مسیر کامل A1 تا B2 و telc</button>')
# home card before grammar card
card='''<section class="write-card" aria-label="مسیر کامل"><h2 class="section" style="margin-top:0">مسیر کامل A1 تا B2</h2><p class="section-sub">درس‌های A1/A2/B1، گرامر A1 تا B1، نامه و توصیف تصویر و تمرین telc B2؛ از هر بخش یک برش کامل رایگان است و ادامه با اشتراک باز می‌شود. پیشرفت و مرور تو هیچ‌وقت قفل نمی‌شود.</p><button class="ctl" id="courseOpen" type="button">دیدن مسیر کامل</button> <button class="ctl" id="premiumOpen" type="button">اشتراک و بخش رایگان</button></section>
'''
h=h.replace('<section class="grammar-card" aria-label="گرامر کامل A1">',card+'<section class="grammar-card" aria-label="گرامر کامل A1">',1)
# views before lessonView
views='''<div id="courseView" class="hidden"><div class="wrap" style="padding-top:10px"><button class="back-btn" id="courseBack">→ برگشت</button><div class="lesson-head"><h2>مسیر کامل A1 تا B2</h2><div class="de">Deutsch A1–B2 · telc Training</div><p id="courseStatus">در حال بارگذاری…</p></div><div id="courseSections"></div><div id="courseDetail"></div></div></div>
<div id="premiumView" class="hidden"><div class="wrap" style="padding-top:10px"><button class="back-btn" id="premiumBack">→ برگشت</button><div class="lesson-head"><h2>اشتراک و بخش رایگان</h2><div class="de">Kostenlos &amp; Premium</div></div><div id="premiumDetail"></div></div></div>
'''
h=h.replace('<!-- ===================== LESSON ===================== -->',views+'<!-- ===================== LESSON ===================== -->',1)
h=h.replace('["homeView","lessonView","grammarView","careerView","writingView","jobsView","pairView"]',
 '["homeView","lessonView","grammarView","careerView","writingView","jobsView","pairView","courseView","premiumView"]')
js=r'''
/* ===== مسیر کامل A1-B2 + فریمیوم (محتوای اصل دیشب) ===== */
var courseLoaded=false, courseLoading=false;
function esc(s){return String(s==null?"":s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}
function premiumUntil(){try{return +localStorage.getItem("premium-until")||0;}catch(e){return 0;}}
function isPremium(){return premiumUntil()>Date.now();}
function itemUnlocked(it){return it.free||isPremium();}
function loadCourse(cb){
  if(courseLoaded){cb();return;}
  if(courseLoading){var iv=setInterval(function(){if(courseLoaded){clearInterval(iv);cb();}},200);return;}
  courseLoading=true;
  var sc=document.createElement("script"); sc.src="content-data.js";
  sc.onload=function(){courseLoaded=true;courseLoading=false;cb();};
  sc.onerror=function(){$("courseStatus").textContent="بارگذاری محتوا ناموفق بود؛ اینترنت را بررسی و دوباره تلاش کن.";courseLoading=false;};
  document.head.appendChild(sc);
}
function courseDoneCount(sec){var n=0;try{var st=JSON.parse(localStorage.getItem("course-correct")||"{}");sec.items.forEach(function(it){it.exercises.forEach(function(e,j){if(st[it.id+"#"+j])n++;});});}catch(e){}return n;}
function renderCourse(){
  $("courseStatus").textContent=isPremium()?"دسترسی کامل فعال است (آزمایشی/اشتراک) تا "+new Date(premiumUntil()).toLocaleDateString("fa-IR"):"بخش رایگان هر مسیر باز است؛ ادامه با اشتراک. پیشرفت و مرور همیشه رایگان می‌ماند.";
  var box=$("courseSections"); box.innerHTML="";
  window.CONTENT_SECTIONS.forEach(function(sec,si){
    var totalEx=sec.items.reduce(function(a,i){return a+i.exercises.length;},0);
    var freeN=sec.items.filter(function(i){return i.free;}).length;
    var d=document.createElement("section"); d.className="write-card";
    d.innerHTML="<h3 style='margin-top:0'>"+esc(sec.title_fa)+"</h3><div class='de'>"+esc(sec.title_de)+"</div><p class='section-sub'>"+esc(sec.desc_fa)+"</p><p class='mini'>"+faNum(sec.items.length)+" آیتم · "+faNum(freeN)+" رایگان · "+faNum(totalEx)+" تمرین · درست انجام‌شده: "+faNum(courseDoneCount(sec))+"</p><div class='grammar-grid'></div>";
    var grid=d.querySelector(".grammar-grid");
    sec.items.forEach(function(it,ii){
      var b=document.createElement("button"); b.className="module-btn";
      var locked=!itemUnlocked(it);
      b.innerHTML="<b>"+faNum(ii+1)+". "+esc(it.title_fa)+(locked?" 🔒":"")+"</b><span class='de'>"+esc(it.title_de)+"</span><br><span>"+esc(it.level)+" · "+(locked?"اشتراک":(it.free?"رایگان":"باز"))+" · "+faNum(it.exercises.length)+" تمرین</span>";
      b.addEventListener("click",function(){openCourseItem(si,ii);});
      grid.appendChild(b);
    });
    box.appendChild(d);
  });
}
function blockHtml(bl,idx){
  var t=bl.t,d=bl.data,head=bl.title?"<h4>"+esc(bl.title)+"</h4>":"";
  if(t==="fa")return head+"<p>"+esc(d)+"</p>";
  if(t==="de")return head+"<div class='template-box'>"+esc(d)+"</div>";
  if(t==="template")return head+"<details><summary>نمایش نمونه</summary><div class='template-box'>"+esc(d)+"</div></details>";
  if(t==="listen")return head+"<button class='ctl' type='button' data-listen='"+idx+"'>▶ بشنو (متن بعد از شنیدن)</button><details><summary>متن شنیداری</summary><div class='template-box'>"+esc(d)+"</div></details>";
  if(t==="write")return head+"<textarea class='write-area' placeholder='اینجا بنویس…' aria-label='نوشتن'></textarea><p class='mini' data-wordcount>۰ واژه</p>";
  if(t==="list_fa")return head+"<ul>"+d.map(function(x){return "<li>"+esc(x)+"</li>";}).join("")+"</ul>";
  if(t==="list_de")return head+"<div class='template-box'>"+d.map(esc).join("\n")+"</div>";
  if(t==="table")return head+"<div style='overflow-x:auto'><table>"+d.map(function(r){return "<tr>"+r.map(function(c){return "<td>"+esc(c)+"</td>";}).join("")+"</tr>";}).join("")+"</table></div>";
  if(t==="vocab")return head+d.map(function(v){return "<div class='example-line'><div class='de'><b>"+esc(v[0])+"</b>"+(v[4]?" · "+esc(v[4]):"")+"<br>"+esc(v[2])+"</div><div>"+esc(v[1])+(v[3]?"<br>"+esc(v[3]):"")+"</div></div>";}).join("");
  if(t==="examples")return head+d.map(function(v){return "<div class='example-line'><div class='de'>"+esc(v[0])+"</div><div>"+esc(v[1])+"</div></div>";}).join("");
  if(t==="dialogue")return head+d.map(function(v){return "<div class='role-line'><div class='who'>"+esc(v[0])+"</div><div class='body'><div class='de'>"+esc(v[1])+"</div><div>"+esc(v[2])+"</div></div></div>";}).join("");
  return head+"<p>"+esc(JSON.stringify(d))+"</p>";
}
function openCourseItem(si,ii){
  var sec=window.CONTENT_SECTIONS[si], it=sec.items[ii];
  if(!itemUnlocked(it)){ openPremium("این بخش در ادامه مسیر است. برش رایگان "+sec.title_fa+" را تمام کن، بعد با اشتراک ادامه بده؛ پیشرفت و مرور تو قفل نمی‌شود."); return; }
  var html="<section class='detail-box'><h3>"+esc(it.title_fa)+"</h3><div class='de'>"+esc(it.title_de)+" · "+esc(it.level)+"</div>";
  it.blocks.forEach(function(bl,bi){html+=blockHtml(bl,bi);});
  if(it.exercises.length)html+="<h4>تمرین‌ها ("+faNum(it.exercises.length)+")</h4>"+it.exercises.map(function(e,j){
    if(!e[1].length)return "<div class='ex'><div class='ex-type'>تمرین نوشتاری "+faNum(j+1)+"</div><div class='ex-q'><span class='de'>"+esc(e[0])+"</span></div><input class='write-area' style='min-height:44px' data-typed='"+j+"' placeholder='جوابت را بنویس'><button class='ctl' type='button' data-check-typed='"+j+"'>بررسی</button><div class='feedback' id='cfb-"+j+"'></div></div>";
    return "<div class='ex'><div class='ex-type'>تمرین "+faNum(j+1)+"</div><div class='ex-q'><span class='de'>"+esc(e[0])+"</span></div><div class='opts'>"+e[1].map(function(o,k){return "<button class='opt' type='button' data-course-j='"+j+"' data-course-k='"+k+"'><span class='de'>"+esc(o)+"</span></button>";}).join("")+"</div><div class='feedback' id='cfb-"+j+"'></div></div>";
  }).join("");
  html+="<div class='lesson-nav'><button class='ctl' id='coursePrev'>→ قبلی</button><span class='nav-pos'>"+faNum(ii+1)+" از "+faNum(sec.items.length)+"</span><button class='ctl' id='courseNext'>بعدی ←</button></div></section>";
  $("courseDetail").innerHTML=html;
  function mark(j){try{var st=JSON.parse(localStorage.getItem("course-correct")||"{}");if(!st[it.id+"#"+j]){st[it.id+"#"+j]=true;localStorage.setItem("course-correct",JSON.stringify(st));awardXp("course|"+it.id+"|"+j,5);}}catch(e){}}
  document.querySelectorAll("[data-course-j]").forEach(function(btn){btn.addEventListener("click",function(){
    var j=+btn.getAttribute("data-course-j"),k=+btn.getAttribute("data-course-k"),e=it.exercises[j],ok=k===e[2];
    btn.classList.add(ok?"correct":"wrong");var fb=$("cfb-"+j);fb.className="feedback show "+(ok?"ok":"no");fb.textContent=(ok?"آفرین ✓ ":"نه. ")+(e[3]||"");if(ok)mark(j);
  });});
  document.querySelectorAll("[data-check-typed]").forEach(function(btn){btn.addEventListener("click",function(){
    var j=+btn.getAttribute("data-check-typed"),e=it.exercises[j],inp=document.querySelector("[data-typed='"+j+"']");
    var norm=function(s){return String(s).trim().toLowerCase().replace(/[.!?]+$/,"").replace(/\s+/g," ");};
    var ok=norm(inp.value)===norm(e[2]);var fb=$("cfb-"+j);fb.className="feedback show "+(ok?"ok":"no");
    fb.textContent=(ok?"آفرین ✓ ":"جواب درست: "+e[2]+" ")+(e[3]||"");if(ok)mark(j);
  });});
  document.querySelectorAll("[data-listen]").forEach(function(btn){btn.addEventListener("click",function(){speak(it.blocks[+btn.getAttribute("data-listen")].data,"passenger");});});
  document.querySelectorAll("#courseDetail .write-area").forEach(function(ta){ta.addEventListener("input",function(){var wc=ta.parentElement.querySelector("[data-wordcount]");if(wc)wc.textContent=faNum(ta.value.trim()?ta.value.trim().split(/\s+/).length:0)+" واژه";});});
  $("coursePrev").disabled=ii===0;$("courseNext").disabled=ii===sec.items.length-1;
  $("coursePrev").addEventListener("click",function(){if(ii>0)openCourseItem(si,ii-1);});
  $("courseNext").addEventListener("click",function(){if(ii<sec.items.length-1)openCourseItem(si,ii+1);});
  $("courseDetail").scrollIntoView({behavior:"smooth",block:"start"});
}
function openCourse(){showOnly("courseView");loadCourse(renderCourse);}
function openPremium(note){
  showOnly("premiumView");
  var active=isPremium();
  $("premiumDetail").innerHTML="<section class='detail-box'>"+(note?"<p><b>"+esc(note)+"</b></p>":"")+
  "<h3>رایگان، واقعاً به‌دردبخور</h3><p>از هر مسیر یک برش کامل رایگان است: ۴ درس اول A1 و ۲ درس اول A2، درس اول B1، ۴ ماژول اول گرامر، نمونه‌های اول نامه و تصویر و نمونه اول هر مهارت telc B2. مرور فاصله‌دار، جعبه اشتباهات و پشتیبان پیشرفت همیشه رایگان می‌ماند.</p>"+
  "<h3>اشتراک</h3><p>ادامه همه مسیرها، مجموعه‌های کامل telc B2 و ابزار عمیق با اشتراک باز می‌شود؛ بدون تمدید خودکار و بدون قفل‌شدن پیشرفت قبلی. پرداخت آنلاین به‌زودی فعال می‌شود و قیمت نهایی همان‌جا شفاف نمایش داده خواهد شد.</p>"+
  (active?"<p class='feedback show ok'>دسترسی کامل تو فعال است تا "+new Date(premiumUntil()).toLocaleDateString("fa-IR")+"</p>":
   "<button class='btn btn-amber' id='trialBtn' type='button'>فعال‌کردن ۷ روز آزمایشی رایگان</button><p class='mini'>بدون اطلاعات کارت؛ بعد از ۷ روز آرام به نسخه رایگان برمی‌گردی و پیشرفتت می‌ماند.</p>")+
  "</section>";
  var tb=$("trialBtn"); if(tb)tb.addEventListener("click",function(){localStorage.setItem("premium-until",String(Date.now()+7*864e5));openPremium("هفته آزمایشی فعال شد؛ همه مسیرها باز است.");});
}
$("courseBtn").addEventListener("click",openCourse);$("courseOpen").addEventListener("click",openCourse);$("navCourse").addEventListener("click",openCourse);
$("premiumOpen").addEventListener("click",function(){openPremium("");});$("navPremium").addEventListener("click",function(){openPremium("");});
$("courseBack").addEventListener("click",function(){showOnly("homeView");updateProgress();});
$("premiumBack").addEventListener("click",function(){showOnly("homeView");updateProgress();});
'''
h=h.replace('\nupdateProgress();\n</script>',js+'\nupdateProgress();\n</script>',1)
open(p,'w').write(h)
print('patched',len(h))
