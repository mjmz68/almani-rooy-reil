#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""نقشه راه یادگیری (فاز ۱ و ۲): صفحه اصلی «امروز» + مسیر واحد A1→B2
+ آزمونک عبور ۷۰٪ با قفل ملایم و آزمون پرش + کتابخانه + لایه شغلی.
Idempotent: اجرای دوباره چیزی را دوبار اضافه نمی‌کند. هیچ محتوایی حذف نمی‌شود.
"""
import pathlib, sys

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
orig = s

def rep(old, new, must=True):
    global s
    if new in s:
        return
    if old in s:
        s = s.replace(old, new, 1)
    elif must and new not in s:
        print("NOT FOUND:", old[:90]); sys.exit(1)

# ---------- ۱) متن‌های کهنه: ۹ شغل ----------
rep('<span class="hero-level">هفت مسیر شغلی برابر</span>',
    '<span class="hero-level">نه مسیر شغلی برابر</span>', must=False)
rep('هفت مسیر برابر و عمیق:', 'نه مسیر برابر و عمیق:', must=False)
rep('<p>هفت مسیر شغلی برابر با واژه', '<p>نه مسیر شغلی برابر با واژه', must=False)
rep('برای هر هفت مسیر شغلی یک داستان شاخه‌ای', 'برای هر نه مسیر شغلی یک داستان شاخه‌ای', must=False)

# ---------- ۲) state.roadmap داخل همان state اصلی (بکاپ/همگام‌سازی سازگار) ----------
rep("""    theme:(d.theme==="dark"||d.theme==="light") ? d.theme : undefined
  };""",
"""    theme:(d.theme==="dark"||d.theme==="light") ? d.theme : undefined,
    roadmap:(function(r){
      var out={units:{},minutes:20};
      if(r && typeof r==="object" && !Array.isArray(r)){
        if([10,20,30,45,60].indexOf(r.minutes)>=0) out.minutes=r.minutes;
        if(r.units && typeof r.units==="object" && !Array.isArray(r.units)){
          Object.keys(r.units).slice(0,50).forEach(function(k){
            var u=r.units[k];
            if(badKey(k)||k.length>60||!u||typeof u!=="object"||Array.isArray(u)) return;
            out.units[k]={best:Math.min(100,Math.floor(num(u.best,100))),
                          passed:u.passed===true, skipped:u.skipped===true,
                          tries:Math.floor(num(u.tries,10000))};
          });
        }
      }
      return out;
    })(d.roadmap)
  };""")

rep("""  jobsCorrect: (savedProgress.jobsCorrect && typeof savedProgress.jobsCorrect === "object" && !Array.isArray(savedProgress.jobsCorrect)) ? savedProgress.jobsCorrect : {}
};""",
"""  jobsCorrect: (savedProgress.jobsCorrect && typeof savedProgress.jobsCorrect === "object" && !Array.isArray(savedProgress.jobsCorrect)) ? savedProgress.jobsCorrect : {},
  roadmap: (savedProgress.roadmap && typeof savedProgress.roadmap === "object" && !Array.isArray(savedProgress.roadmap)) ? savedProgress.roadmap : {units:{},minutes:20}
};""")

rep("""      correct: state.correct,
      known: state.known,""",
"""      correct: state.correct,
      known: state.known,
      roadmap: state.roadmap,""")

# ادغام همگام‌سازی حساب: بهترین نمره آزمونک می‌ماند
rep("""  state.xp=Math.max(state.xp||0,clean.xp||0);""",
"""  if(clean.roadmap&&clean.roadmap.units){
    if(!state.roadmap)state.roadmap={units:{},minutes:20};
    Object.keys(clean.roadmap.units).forEach(function(k){
      var a=state.roadmap.units[k],b=clean.roadmap.units[k];
      if(!a||(b.best||0)>(a.best||0))state.roadmap.units[k]=b;
      else if(b.passed)a.passed=true;
    });
  }
  state.xp=Math.max(state.xp||0,clean.xp||0);""")

# ---------- ۳) نمای مسیر در showOnly ----------
rep('"batchView","smartView","queueView"]',
    '"batchView","smartView","queueView","roadmapView"]')
rep('queueView:"navPractice"};',
    'queueView:"navPractice",roadmapView:"navCourse"};')

CSS = r"""
/* roadmap-v1 */
.rm-today{background:linear-gradient(150deg,#12314e,#0d2136 60%,#173d2e);color:#f4efe4;border-radius:26px;padding:20px;margin:14px 0;box-shadow:0 18px 40px rgba(13,33,56,.25)}
.rm-today h2{margin:0 0 4px;font-size:1.35rem}
.rm-sub{opacity:.88;line-height:1.9;margin:0 0 12px}
.rm-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.rm-chip{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:999px;padding:5px 12px;font-size:.86rem}
.rm-big{width:100%;font-size:1.15rem;padding:16px;border-radius:18px}
.rm-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.rm-cell{background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.18);border-radius:16px;padding:12px}
.rm-cell b{display:block;margin-bottom:4px}
.rm-cell p{margin:0 0 8px;opacity:.88;line-height:1.8;font-size:.92rem}
.rm-short{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:12px 0}
.rm-short button{padding:12px 4px;border-radius:16px;border:1px solid var(--line);background:var(--surface);color:var(--ink);font:inherit;font-weight:700;cursor:pointer}
.rm-lib{border:1px solid var(--line);border-radius:22px;padding:6px 14px;margin:14px 0;background:var(--surface)}
.rm-lib>summary{cursor:pointer;font-weight:800;padding:14px 2px;font-size:1.05rem}
.rm-unit{border:1px solid var(--line);border-radius:20px;padding:16px;margin:12px 0;background:var(--surface)}
.rm-unit.current{border-color:#e8a317;box-shadow:0 10px 28px rgba(232,163,23,.18)}
.rm-unit.locked{opacity:.75}
.rm-unit h3{margin:0 0 4px}
.rm-status{font-size:.88rem;font-weight:800}
.rm-nodes{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.rm-nodes button,.rm-actions button{font:inherit;cursor:pointer}
.rm-bar{height:10px;border-radius:999px;background:var(--surface2);overflow:hidden;margin:8px 0}
.rm-bar i{display:block;height:100%;background:#e8a317;border-radius:999px}
.rm-q{border:1px solid var(--line);border-radius:16px;padding:14px;margin:10px 0;background:var(--surface)}
.rm-q p{margin:0 0 10px;line-height:1.9;font-weight:700}
.rm-opt{display:block;width:100%;text-align:right;font:inherit;padding:12px;border-radius:14px;border:1px solid var(--line);background:var(--surface2);color:var(--ink);margin:6px 0;cursor:pointer}
.rm-opt.sel{border-color:#e8a317;background:rgba(232,163,23,.16)}
.rm-opt.right{border-color:#2e7d4f;background:rgba(46,125,79,.16)}
.rm-opt.wrong{border-color:#b23a2e;background:rgba(178,58,46,.14)}
.rm-mins{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}
.rm-mins button{font:inherit;padding:8px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.35);background:transparent;color:inherit;cursor:pointer}
.rm-mins button.sel{background:#e8a317;color:#1c1607;border-color:#e8a317;font-weight:800}
@media(max-width:480px){.rm-grid{grid-template-columns:1fr}.rm-short{grid-template-columns:repeat(2,1fr)}}
"""
if "/* roadmap-v1 */" not in s:
    rep("</style>", CSS + "</style>")

VIEW = r"""
<!-- roadmap-v1-html -->
<div id="roadmapView" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="roadmapBack" type="button">→ برگشت به خانه</button>
<div class="lesson-head"><h2>مسیر اصلی A1 تا B2</h2><div class="de" dir="ltr">Ein Weg · A1 bis B2</div>
<p id="roadmapHead">یک مسیر واحد؛ هر واحد با آزمونک عبور تمام می‌شود. قفل ملایم است: جلوتر را می‌بینی و اگر بلدی با آزمون پرش ردش می‌کنی. پیشرفت و مرور هیچ‌وقت قفل نمی‌شود.</p></div>
<div id="roadmapBody"></div>
</div></div>
<!-- /roadmap-v1-html -->
"""
if 'id="roadmapView"' not in s:
    rep('<!-- ===================== LESSON ===================== -->',
        VIEW + '<!-- ===================== LESSON ===================== -->')

JS = r"""
<script>
/* roadmap-v1: صفحه اصلی «امروز» + مسیر واحد + آزمونک عبور (فاز ۱ و ۲ نقشه راه) */
(function(){
function $(id){return document.getElementById(id);}
function fa(n){return (typeof faNum==="function")?faNum(n):String(n);}
function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
if(!window.state) return;
if(!state.roadmap||typeof state.roadmap!=="object") state.roadmap={units:{},minutes:20};
if(!state.roadmap.units) state.roadmap.units={};
if(!state.roadmap.minutes) state.roadmap.minutes=20;

/* واحدها: گره‌ها به بخش‌های موجود وصل‌اند؛ سؤال‌ها اصل همین اپ‌اند */
var UNITS=[
{id:"a1-1",level:"A1",title:"بقا و معرفی",goal:"سلام، معرفی خودت و شغلت در یک جمله",
 nodes:[["درس: سلام و خوش‌آمد","lesson:0"],["گرامر A1","click:navGrammar"],["نام مشاغل","click:navJobs"]],
 review:"درس سلام و خوش‌آمد و گرامر A1 را مرور کن.",
 qs:[["«من مهماندار قطار هستم» کدام است؟",["Ich bin Zugbegleiter.","Ich habe Zugbegleiter.","Ich Zugbegleiter bin."],0],
     ["کدام سلام رسمیِ صبح است؟",["Gute Nacht!","Guten Morgen!","Tschüss!"],1],
     ["«شما از کجا هستید؟»",["Woher kommen Sie?","Wohin gehen Sie?","Was kostet das?"],0],
     ["آرتیکل درست «قطار»؟",["die Zug","das Zug","der Zug"],2],
     ["«لطفاً» به آلمانی؟",["Danke","Bitte","Entschuldigung"],1]]},
{id:"a1-2",level:"A1",title:"بلیت، صندلی و مسیر",goal:"خرید، عدد، ساعت و پیدا کردن صندلی",
 nodes:[["درس: بلیت و کنترل","lesson:1"],["درس: کوپه و صندلی","lesson:2"],["خبر امروز","click:newsOpen"]],
 review:"درس بلیت و کوپه را با تمرین‌هایش دوباره بزن.",
 qs:[["«بلیت شما لطفاً»",["Ihre Fahrkarte, bitte.","Ihr Fahrkarte, bitte.","Ihren Fahrkarte, bitte."],0],
     ["عدد ۱۲ به آلمانی؟",["zwanzig","zwölf","zwei"],1],
     ["«صندلی من کجاست؟»",["Wo ist mein Platz?","Wann ist mein Platz?","Wer ist mein Platz?"],0],
     ["ساعت ۹:۳۰ یعنی؟",["halb neun","halb zehn","neun halb"],1],
     ["«قطار ساعت چند حرکت می‌کند؟»",["Wann fährt der Zug ab?","Wo fährt der Zug ab?","Wer fährt den Zug ab?"],0]]},
{id:"a2-1",level:"A2",title:"کار روزمره و قرار",goal:"تلفن، قرار و درخواست مؤدبانه در محل کار",
 nodes:[["درس A2: آلمانی در جهان","lesson:7"],["داستان شغلی تعاملی","hub:story"],["مأموریت شغلی روز","hub:mission"]],
 review:"داستان شغلی را با یک پایان دیگر تمام کن و مأموریت امروز را بزن.",
 qs:[["«می‌توانم فردا ساعت ده بیایم؟»",["Kann ich morgen um zehn kommen?","Komme ich kann morgen zehn?","Ich kann kommen morgen um zehn ich."],0],
     ["«قرار ما لغو شد» با گذشته؟",["Der Termin wurde abgesagt.","Der Termin absagen wurde.","Der Termin wird gestern abgesagt."],0],
     ["مؤدبانه‌ترین درخواست کمک؟",["Hilf mir!","Könnten Sie mir bitte helfen?","Helfen Sie mir sofort!"],1],
     ["«من دیروز مریض بودم»",["Ich bin gestern krank.","Ich war gestern krank.","Ich werde gestern krank."],1],
     ["«با همکارم تلفنی حرف زدم»",["Ich habe mit meinem Kollegen telefoniert.","Ich telefonieren mit Kollege.","Ich bin telefoniert Kollege."],0]]},
{id:"a2-2",level:"A2",title:"گذشته و توضیح مشکل",goal:"گزارش اتفاق دیروز و توضیح تأخیر و مشکل",
 nodes:[["درس: تأخیر و تغییر برنامه","lesson:4"],["درس: کمک و شرایط اضطراری","lesson:5"],["نردبان جمله شغلی","hub:ladder"]],
 review:"درس تأخیر و کمک اضطراری را مرور کن و جمله‌های گذشته را بلند بگو.",
 qs:[["«قطار تأخیر داشت، چون برف می‌بارید»",["Der Zug hatte Verspätung, weil es schneite.","Der Zug Verspätung, weil schneite es.","Weil der Zug hatte Verspätung, es schneite."],0],
     ["گذشتهٔ «fahren» در جملهٔ «ما به مشهد رفتیم»؟",["Wir sind nach Maschhad gefahren.","Wir haben nach Maschhad gefahrt.","Wir fahren gestern nach Maschhad."],0],
     ["«مشکلی پیش آمده است»",["Es gibt ein Problem.","Es gibt einen Problem.","Es geben ein Problem."],0],
     ["«لطفاً صبر کنید» رسمی؟",["Warte bitte!","Warten Sie bitte!","Wartest du bitte!"],1],
     ["«من این را نفهمیدم»",["Ich habe das nicht verstanden.","Ich verstehe das gestern nicht.","Ich bin das nicht verstanden."],0]]},
{id:"b1-1",level:"B1",title:"استقلال و نظر دادن",goal:"نظر با دلیل، خبر و متن واقعی، مصاحبه ساده",
 nodes:[["مسیر کامل B1","click:navCourse"],["خبر امروز B1","click:newsOpen"],["تمرین‌ها","click:navPractice"]],
 review:"خبر B1 امروز را بخوان و نظرت را با «weil» و «obwohl» بگو.",
 qs:[["«هرچند کار سخت است، دوستش دارم»",["Obwohl die Arbeit schwer ist, mag ich sie.","Obwohl ist die Arbeit schwer, mag ich sie.","Die Arbeit schwer ist obwohl, mag ich sie."],0],
     ["«من معتقدم که قطار امن‌تر است»",["Ich glaube, dass der Zug sicherer ist.","Ich glaube, dass ist der Zug sicherer.","Ich glaube der Zug, dass sicherer ist."],0],
     ["«برای اینکه آلمانی یاد بگیرم، هر روز تمرین می‌کنم»",["Um Deutsch zu lernen, übe ich jeden Tag.","Um Deutsch lernen, übe ich jeden Tag.","Damit Deutsch zu lernen, übe ich."],0],
     ["«مردی که آنجا ایستاده، رئیس من است»",["Der Mann, der dort steht, ist mein Chef.","Der Mann, den dort steht, ist mein Chef.","Der Mann, dort steht der, ist mein Chef."],0],
     ["«اگر وقت داشتم، می‌آمدم» مؤدبانه/فرضی؟",["Wenn ich Zeit hätte, würde ich kommen.","Wenn ich Zeit habe gestern, komme ich.","Wenn hätte ich Zeit, ich kommen würde."],0]]},
{id:"b1-2",level:"B1",title:"ایمیل رسمی و محیط کار",goal:"ایمیل و نامه رسمی، جلسه و توضیح فرایند کار",
 nodes:[["نوشتن و ارتباط کاری","click:navWriting"],["مکالمه دونفره","click:navPair"],["بسته تازه: خواندن و نوشتن B1","hub:queue"]],
 review:"یک ایمیل رسمی با چک‌لیست بخش نوشتن بنویس.",
 qs:[["شروع درست ایمیل رسمی؟",["Hallo Chef,","Sehr geehrte Damen und Herren,","Hey Leute,"],1],
     ["پایان درست ایمیل رسمی؟",["Bis bald!","Mit freundlichen Grüßen","Tschau!"],1],
     ["«در پیوست رزومه‌ام را می‌فرستم»",["Im Anhang sende ich Ihnen meinen Lebenslauf.","Im Anhang ich sende Lebenslauf mein.","Anhang sende ich meinen Lebenslauf Ihnen im."],0],
     ["«جلسه به فردا موکول شد»",["Die Sitzung wurde auf morgen verschoben.","Die Sitzung verschieben morgen wurde.","Die Sitzung wird gestern verschoben."],0],
     ["«اول بلیت‌ها کنترل می‌شوند، بعد درها بسته می‌شوند»",["Zuerst werden die Fahrkarten kontrolliert, dann werden die Türen geschlossen.","Zuerst kontrolliert werden Fahrkarten, dann geschlossen Türen.","Zuerst werden kontrollieren die Fahrkarten."],0]]},
{id:"b2-1",level:"B2",title:"کار حرفه‌ای و بحث",goal:"بحث و مذاکره، گزارش و ارائه، متن تخصصی شغل",
 nodes:[["مسیر کامل B2 و گرامر","click:navCourse"],["نردبان جمله تا B2","hub:ladder"],["جعبه‌ابزار: اصطلاح و ذره‌ها","hub:batch"]],
 review:"گرامر B2 مسیر کامل و نردبان جمله شغلت را مرور کن.",
 qs:[["گزارش غیرمستقیم: «رئیس گفت قطار دیر می‌رسد»",["Der Chef sagte, der Zug komme zu spät.","Der Chef sagte, der Zug kommt gestern zu spät.","Der Chef sagte, komme der Zug zu spät."],0],
     ["«این مشکل باید امروز حل شود» با Modalverb و Passiv؟",["Dieses Problem muss heute gelöst werden.","Dieses Problem muss heute lösen werden.","Dieses Problem muss heute gelöst wird."],0],
     ["«با وجود تأخیر، مسافران آرام ماندند»",["Trotz der Verspätung blieben die Fahrgäste ruhig.","Trotz die Verspätung blieben ruhig die Fahrgäste.","Trotzdem der Verspätung blieben die Fahrgäste ruhig."],0],
     ["«او تصمیم گرفت شغلش را عوض کند»",["Er beschloss, seinen Beruf zu wechseln.","Er beschloss, seinen Beruf wechseln zu.","Er beschloss zu wechseln seinen Beruf er."],0],
     ["کدام اتصال‌دهنده نتیجه را نشان می‌دهد؟",["deshalb","obwohl","während"],0]]},
{id:"b2-2",level:"B2",title:"آمادگی آزمون و تثبیت",goal:"شبیه‌ساز telc B2 و مرور هدفمند ضعف‌ها",
 nodes:[["شبیه‌ساز telc B2","hub:telc"],["مسیر هوشمند: تعیین سطح و چالش","hub:smart"],["تمرین‌ها و مرور","click:navPractice"]],
 review:"یک شبیه‌ساز کامل بزن و ضعف‌هایش را در مرور برگردان.",
 qs:[["در telc B2 حداقل قبولی هر بخش؟",["۵۰٪","۶۰٪","۸۰٪"],1],
     ["«هرچه بیشتر تمرین کنی، بهتر می‌شوی»",["Je mehr du übst, desto besser wirst du.","Je mehr übst du, desto wirst du besser.","Mehr du übst je, besser desto wirst du."],0],
     ["«این گزارش توسط تیم ما نوشته شد»",["Dieser Bericht wurde von unserem Team geschrieben.","Dieser Bericht wurde von unserem Team schreiben.","Dieser Bericht ist von Team geschrieben worden gestern."],0],
     ["«او ظاهراً خسته است» با ذرهٔ معنایی؟",["Er ist wohl müde.","Er ist doch müde gestern.","Er ist mal müde absolut."],0],
     ["«نه‌تنها سریع، بلکه دقیق هم کار می‌کند»",["Er arbeitet nicht nur schnell, sondern auch genau.","Er arbeitet nicht nur schnell, aber auch genau.","Er arbeitet nur nicht schnell, sondern genau auch."],0]]}
];

function unitState(id){return state.roadmap.units[id]||{best:0,passed:false,skipped:false,tries:0};}
function currentIdx(){for(var i=0;i<UNITS.length;i++){if(!unitState(UNITS[i].id).passed)return i;}return UNITS.length-1;}
function allPassed(){return UNITS.every(function(u){return unitState(u.id).passed;});}
function profile(){try{var p=JSON.parse(localStorage.getItem("almani-today-profile-v1")||"null");return p&&p.jobId?p:null;}catch(e){return null;}}
function careerName(){var p=profile();if(!p||typeof CAREER_TRACKS==="undefined")return "";
 for(var i=0;i<CAREER_TRACKS.length;i++)if(CAREER_TRACKS[i][0]===p.jobId)return CAREER_TRACKS[i][1];return "";}
function dueCount(){try{return (typeof srsDueItems==="function")?srsDueItems().length:0;}catch(e){return 0;}}

function goNode(spec){
 var p=spec.split(":");
 if(p[0]==="lesson"){openLesson(+p[1]);return;}
 if(p[0]==="click"){var b=$(p[1]);if(b)b.click();return;}
 if(p[0]==="hub"){
   showOnly("practiceView");
   var btns=document.querySelectorAll("#practiceView .hub-item, #practiceView button");
   var keys={story:"داستان",mission:"مأموریت",ladder:"نردبان",telc:"telc",batch:"جعبه",queue:"بسته",smart:"هوشمند"};
   for(var i=0;i<btns.length;i++){if(btns[i].textContent.indexOf(keys[p[1]]||"")>=0){btns[i].click();return;}}
 }
}
function openLibrary(scroll){
 showOnly("homeView");
 var lib=$("rmLibrary"); if(lib)lib.open=true;
 if(scroll&&lib)lib.scrollIntoView({behavior:"instant",block:"start"});
}
function openReview(){
 openLibrary(false);
 var b=$("srsStart");
 if(b){b.scrollIntoView({behavior:"instant",block:"center"});b.click();}
 else if(typeof openReview==="function")openReview();
}

/* برآورد صادقانه B2: ساعت راهنمای گوته ۴۵۰ تا ۶۰۰ ساعت کلاسی از صفر */
function b2Estimate(){
 var passed=UNITS.filter(function(u){return unitState(u.id).passed;}).length;
 var frac=passed/UNITS.length;
 var mins=state.roadmap.minutes||20;
 var lo=Math.round((450*(1-frac))*60/mins/30), hi=Math.round((600*(1-frac))*60/mins/30);
 if(hi<1){lo=0;hi=1;}
 return {lo:lo,hi:hi,mins:mins,frac:frac};
}

function renderToday(){
 var box=$("rmToday"); if(!box)return;
 var ci=currentIdx(),u=UNITS[ci],due=dueCount(),est=b2Estimate(),job=careerName();
 var doneToday=(state.dailyDoneDay===(typeof todayKey==="function"?todayKey():""));
 box.innerHTML=
 '<h2>امروز</h2><p class="rm-sub">فقط قدم بعدی مهم است؛ بقیه بخش‌ها در کتابخانه پایین صفحه‌اند و هیچ‌کدام حذف نشده‌اند.</p>'
 +'<div class="rm-chips"><span class="rm-chip">واحد فعلی: '+esc(u.level)+' · '+esc(u.title)+'</span>'
 +(job?'<span class="rm-chip">لایه شغلی تو: '+esc(job)+'</span>':'<span class="rm-chip">شغلت را در برنامه امروز انتخاب کن تا مثال‌ها شغلی شوند</span>')
 +'<span class="rm-chip">زنجیره: '+fa(state.streak||0)+' روز</span><span class="rm-chip">XP: '+fa(state.xp||0)+'</span></div>'
 +'<button class="btn btn-amber rm-big" id="rmContinue" type="button">ادامه بده ← '+esc(u.nodes[0][0])+'</button>'
 +'<div class="rm-grid">'
 +'<div class="rm-cell"><b>مرور سررسیدشده</b><p>'+(due?fa(due)+' واژه و خطا امروز برگشته‌اند؛ اول همین‌ها.':'امروز موعدی نداری؛ خطاهای تازه خودکار اینجا برمی‌گردند.')+'</p>'
 +(due?'<button class="ctl" id="rmReview" type="button">شروع مرور</button>':'')+'</div>'
 +'<div class="rm-cell"><b>هدف امروز</b><p>'+fa(est.mins)+' دقیقه: مرور، گره بعدی مسیر و یک مهارت. چالش امروز: '+(doneToday?'تمام شد ✓':'هنوز مانده')+'</p>'
 +'<button class="ctl" id="rmMap" type="button">نقشه مسیر ('+fa(Math.round(est.frac*100))+'٪ واحدها)</button></div>'
 +'</div>'
 +'<div class="rm-cell" style="margin-top:12px"><b>تا B2 چقدر راه است؟</b>'
 +'<p>بر اساس ساعت راهنمای گوته (۴۵۰ تا ۶۰۰ ساعت آموزشی از صفر) و پیشرفت فعلی‌ات، با روزی '+fa(est.mins)+' دقیقه حدود '+fa(est.lo)+' تا '+fa(est.hi)+' ماه دیگر؛ این برآورد مشروط است، نه وعده و نه تاریخ قطعی. تمرین و خودآموزی روی آن اضافه می‌شود.</p>'
 +'<div class="rm-mins" role="group" aria-label="دقیقه تمرین روزانه">'
 +[10,20,30,45,60].map(function(m){return '<button type="button" data-rm-min="'+m+'" class="'+(est.mins===m?'sel':'')+'">'+fa(m)+' دقیقه</button>';}).join("")
 +'</div></div>';
 $("rmContinue").onclick=function(){goNode(u.nodes[0][1]);};
 var rv=$("rmReview"); if(rv)rv.onclick=openReview;
 $("rmMap").onclick=function(){renderRoadmap();showOnly("roadmapView");};
 box.querySelectorAll("[data-rm-min]").forEach(function(b){b.onclick=function(){
   state.roadmap.minutes=+b.getAttribute("data-rm-min");saveProgress();renderToday();};});
}

var quiz=null;
function renderRoadmap(){
 var box=$("roadmapBody"); if(!box)return;
 var ci=currentIdx(),job=careerName();
 var head=$("roadmapHead");
 if(head&&job)head.textContent="یک مسیر واحد؛ مثال‌های شغلی تو از «"+job+"» می‌آیند و مسیر دومی در کار نیست. هر واحد با آزمونک عبور ۷۰٪ تمام می‌شود؛ قفل ملایم است و آزمون پرش برای وقتی است که از قبل بلدی.";
 box.innerHTML=UNITS.map(function(u,i){
  var st=unitState(u.id);
  var status=st.passed?("تمام شد ✓ · بهترین نمره "+fa(st.best)+"٪"+(st.skipped?" · با آزمون پرش":""))
    :(i===ci?"واحد فعلی تو":(i===ci+1?"واحد بعدی":"قفل ملایم: پیش‌نیازش را هنوز نگذرانده‌ای، ولی می‌توانی ببینی یا آزمون پرش بدهی"));
  return '<section class="rm-unit'+(i===ci&&!st.passed?' current':'')+(i>ci+1&&!st.passed?' locked':'')+'" data-rm-unit="'+u.id+'">'
   +'<h3>'+esc(u.title)+' <span dir="ltr">'+esc(u.level)+'</span> · واحد '+fa(i+1)+'</h3>'
   +'<div class="rm-status">'+esc(status)+'</div><p class="mini">'+esc(u.goal)+'</p>'
   +'<div class="rm-bar"><i style="width:'+(st.passed?100:st.best)+'%"></i></div>'
   +'<div class="rm-nodes">'+u.nodes.map(function(n){return '<button class="ctl" type="button" data-rm-node="'+esc(n[1])+'">'+esc(n[0])+'</button>';}).join("")+'</div>'
   +'<div class="rm-actions"><button class="btn btn-amber" type="button" data-rm-quiz="'+u.id+'">آزمونک عبور · ۷۰٪</button> '
   +'<button class="ctl" type="button" data-rm-skip="'+u.id+'">آزمون پرش: از قبل بلدم</button></div>'
   +'<div data-rm-quizbox="'+u.id+'"></div></section>';
 }).join("");
 box.querySelectorAll("[data-rm-node]").forEach(function(b){b.onclick=function(){goNode(b.getAttribute("data-rm-node"));};});
 box.querySelectorAll("[data-rm-quiz]").forEach(function(b){b.onclick=function(){startQuiz(b.getAttribute("data-rm-quiz"),false);};});
 box.querySelectorAll("[data-rm-skip]").forEach(function(b){b.onclick=function(){startQuiz(b.getAttribute("data-rm-skip"),true);};});
}
function startQuiz(id,skip){
 var u=UNITS.filter(function(x){return x.id===id;})[0]; if(!u)return;
 quiz={unit:u,skip:!!skip,answers:{},done:false};
 var box=document.querySelector('[data-rm-quizbox="'+id+'"]'); if(!box)return;
 box.innerHTML='<h3>'+(skip?'آزمون پرش':'آزمونک عبور')+': '+esc(u.level)+' · '+esc(u.title)+'</h3>'
  +'<p class="mini">'+fa(u.qs.length)+' سؤال؛ قبولی با '+fa(70)+'٪. خطا جریمه ندارد و مرور هدفمند زیر نتیجه می‌آید.</p>'
  +u.qs.map(function(q,qi){
    return '<div class="rm-q"><p>'+fa(qi+1)+' از '+fa(u.qs.length)+'. '+esc(q[0])+'</p>'
     +q[1].map(function(o,oi){return '<button type="button" class="rm-opt" data-rm-q="'+qi+'" data-rm-o="'+oi+'">'+esc(o)+'</button>';}).join("")
     +'</div>';}).join("")
  +'<button class="btn btn-amber rm-big" type="button" id="rmSubmit">ثبت و دیدن نتیجه</button><div id="rmResult"></div>';
 box.scrollIntoView({behavior:"instant",block:"start"});
 box.querySelectorAll(".rm-opt").forEach(function(b){b.onclick=function(){
   if(quiz.done)return;
   var qi=+b.getAttribute("data-rm-q"); quiz.answers[qi]=+b.getAttribute("data-rm-o");
   box.querySelectorAll('[data-rm-q="'+qi+'"]').forEach(function(x){x.classList.toggle("sel",x===b);});
 };});
 $("rmSubmit").onclick=submitQuiz;
}
function submitQuiz(){
 if(!quiz||quiz.done)return;
 var u=quiz.unit,correct=0;
 u.qs.forEach(function(q,qi){if(quiz.answers[qi]===q[2])correct++;});
 var pct=Math.round(correct*100/u.qs.length),passed=pct>=70;
 quiz.done=true;
 var st=unitState(u.id);
 st.best=Math.max(st.best||0,pct); st.tries=(st.tries||0)+1;
 if(passed){st.passed=true; if(quiz.skip)st.skipped=true;}
 state.roadmap.units[u.id]=st; saveProgress();
 if(passed&&typeof awardXp==="function")awardXp("roadmap|"+u.id,20);
 var box=document.querySelector('[data-rm-quizbox="'+u.id+'"]');
 if(box){box.querySelectorAll(".rm-opt").forEach(function(b){
   var qi=+b.getAttribute("data-rm-q"),oi=+b.getAttribute("data-rm-o");
   if(oi===u.qs[qi][2])b.classList.add("right");
   else if(quiz.answers[qi]===oi)b.classList.add("wrong");
 });}
 var res=$("rmResult");
 if(res)res.innerHTML='<p class="feedback show '+(passed?'ok':'err')+'">نتیجه: '+fa(correct)+' از '+fa(u.qs.length)+' درست ('+fa(pct)+'٪) — '
  +(passed?'قبول شدی؛ واحد بعدی قدم بعدی توست.':'هنوز به ۷۰٪ نرسیدی؛ اشکالی ندارد.')
  +'</p>'+(passed?'':'<p class="mini">مرور هدفمند: '+esc(u.review)+' بعد دوباره آزمونک را بزن.</p>')
  +'<button class="ctl" type="button" id="rmBackHome">برگشت به امروز</button>';
 var bh=$("rmBackHome"); if(bh)bh.onclick=function(){showOnly("homeView");renderToday();updateProgress();};
 renderToday();
}

/* چیدمان صفحه اصلی: امروز بالا، میان‌برها، کتابخانه، حساب پایین */
function arrangeHome(){
 var home=$("homeView"); if(!home||$("rmToday"))return;
 var wrap=home.querySelector(".wrap"); if(!wrap)return;
 var today=document.createElement("section");
 today.className="rm-today"; today.id="rmToday"; today.setAttribute("aria-label","امروز");
 var anchor=$("todayPlanCard");
 if(anchor&&anchor.parentNode===wrap)wrap.insertBefore(today,anchor);else wrap.insertBefore(today,wrap.firstChild);
 var short=document.createElement("div"); short.className="rm-short";
 short.innerHTML='<button type="button" id="rmShortMap">نقشه مسیر</button>'
  +'<button type="button" id="rmShortNews">خبر امروز</button>'
  +'<button type="button" id="rmShortMission">مأموریت شغلی</button>'
  +'<button type="button" id="rmShortLib">کتابخانه</button>';
 wrap.insertBefore(short,today.nextSibling);
 var lib=document.createElement("details"); lib.className="rm-lib"; lib.id="rmLibrary";
 lib.innerHTML='<summary>کتابخانه و همه بخش‌ها</summary><p class="mini">هیچ بخشی حذف نشده؛ برنامه امروز، مأموریت، پیشرفت، خبر، شغل‌ها، مرور و واژه‌نامه، نوشتن، مسیر کامل، گرامر و درس‌های پایه همه اینجایند.</p>';
 wrap.insertBefore(lib,short.nextSibling);
 var account=$("accountCard");
 Array.prototype.slice.call(wrap.children).forEach(function(ch){
   if(ch===today||ch===short||ch===lib||ch===account)return;
   lib.appendChild(ch);
 });
 if(account)wrap.appendChild(account);
 $("rmShortMap").onclick=function(){renderRoadmap();showOnly("roadmapView");};
 $("rmShortNews").onclick=function(){var b=$("newsOpen");if(b)b.click();};
 $("rmShortMission").onclick=function(){goNode("hub:mission");};
 $("rmShortLib").onclick=function(){openLibrary(true);};
 renderToday();
}
var back=$("roadmapBack");
if(back)back.onclick=function(){showOnly("homeView");renderToday();updateProgress();};
arrangeHome();
window.__roadmap={render:renderRoadmap,renderToday:renderToday,units:UNITS};
})();
</script>
"""
if "roadmap-v1:" not in s:
    rep("</body>", JS + "\n</body>")

if s != orig:
    P.write_text(s, encoding="utf-8")
    print("roadmap applied, bytes", len(s.encode()))
else:
    print("no change (already applied)")
