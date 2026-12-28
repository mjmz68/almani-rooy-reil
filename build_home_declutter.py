#!/usr/bin/env python3
"""home-declutter-v1: home = greeting + today plan + mission + compact progress + 1 shortcut row.
Everything else stays reachable via bottom nav / practice hub; nothing deleted,
no content IDs or storage keys touched."""
import pathlib
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "home-declutter-v1" in s:
    print("already applied"); raise SystemExit

css = """
/* home-declutter-v1 */
#homeView .hero{padding:16px 0 2px}
#homeView .hero-top,#homeView .hero p.lead,#homeView .hero-actions{display:none!important}
#homeView .hero h1{font-size:1.5rem;line-height:1.5;margin:0}
#homeView .news-card,#homeView .career-card,#homeView .write-card,#homeView .grammar-card,
#homeView #lessonPath,#homeView footer.note,#homeView>.wrap>h2.section,#homeView>.wrap>p.section-sub{display:none!important}
#homeView .today-card{margin:14px 0}
#homeView .mission-card{margin:0 0 14px;padding:16px 18px}
#homeView .mission-card h2{font-size:1.15rem}
#homeView .mission-card .mini{display:none}
#homeView .progress-card{margin:0 0 14px;padding:14px 18px}
#homeView .progress-card .bar,#homeView .progress-stats,#homeView .progress-foot{display:none!important}
#homeView .progress-head .ring{width:44px;height:44px}
#homeView .xp-row{margin-top:10px}
.home-shortcuts{display:flex;gap:8px;margin:0 0 18px}
.home-shortcuts button{flex:1;min-height:48px;border:1px solid var(--line);background:var(--surface);
 color:var(--ink);border-radius:14px;font:inherit;font-weight:700;font-size:.92rem;cursor:pointer;padding:8px 4px}
.home-shortcuts button:focus-visible{outline:3px solid var(--amber);outline-offset:2px}
#practiceView .tools-card{margin:16px 0}
#practiceView details.fold{margin:16px 0}
#homeView .today-task p,#homeView .today-card .mini,#homeView .today-card .p0-today-weak{display:none!important}
#homeView .today-task{padding:10px 12px;gap:8px}
#homeView .today-tasks{gap:8px;margin-top:10px}
#homeView .xp-row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
#homeView .xp-pill{padding:8px 4px;font-size:.82rem;text-align:center;min-width:0;overflow-wrap:anywhere}

"""
assert "</style>" in s
s = s.replace("</style>", css + "</style>", 1)

js = """
<script>
/* home-declutter-v1: move dashboard + review/dictionary/backup into practice hub;
   one quiet shortcut row on home. Proxies click the original buttons. */
(function(){
 function move(){
  var practice=document.querySelector('#practiceView .wrap'); if(!practice)return;
  var dash=document.getElementById('p0Dashboard');
  if(dash && !practice.contains(dash)){
    var d=document.createElement('details'); d.className='fold';
    d.innerHTML='<summary>داشبورد چهار مهارت</summary>'; d.appendChild(dash); practice.appendChild(d);
  }
  var tools=document.querySelector('#homeView .tools-card');
  if(tools) practice.appendChild(tools);
 }
 function shortcuts(){
  if(document.querySelector('.home-shortcuts'))return;
  var prog=document.querySelector('#homeView .progress-card'); if(!prog)return;
  var row=document.createElement('div'); row.className='home-shortcuts';
  [['خبر امروز','newsOpen'],['چالش ۵تایی','dailyBtn'],['مرور اشتباهات','srsStart']].forEach(function(x){
    var b=document.createElement('button'); b.type='button'; b.textContent=x[0];
    b.onclick=function(){var t=document.getElementById(x[1]); if(t)t.click();};
    row.appendChild(b);
  });
  prog.insertAdjacentElement('afterend',row);
 }
 function init(){move();shortcuts();}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init); else init();
 setTimeout(init,600);
 var np=document.getElementById('navPractice'); if(np)np.addEventListener('click',move);
})();
</script>
"""
assert "</body>" in s
s = s.replace("</body>", js + "</body>", 1)
p.write_text(s, encoding="utf-8")
print("applied home-declutter-v1, bytes", len(s.encode()))
