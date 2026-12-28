#!/usr/bin/env python3
# خبر امروز آلمانی — محتوای اصل، الهام از ایده News in Levels (بدون کپی متن/طرح)
import pathlib
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
assert "newsView" not in s, "already built"

CSS = """
.news-card{background:var(--surface);border:1px solid var(--line);border-radius:20px;padding:16px;margin:14px 0;box-shadow:0 6px 22px rgba(8,30,45,.06)}
.news-list{display:grid;gap:12px}
.news-item{text-align:right;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:16px;cursor:pointer;font:inherit;color:inherit;width:100%}
.news-item:active{transform:scale(.99)}
.news-cat{display:inline-block;background:var(--surface2);border:1px solid var(--line);border-radius:999px;padding:2px 10px;font-size:.8rem;color:var(--muted)}
.news-today{background:#f59e0b;color:#1c1206;border-color:#f59e0b;font-weight:700}
.news-title-de{direction:ltr;text-align:left;font-weight:800;font-size:1.15rem;margin:8px 0 2px}
.news-text{direction:ltr;text-align:left;line-height:1.85;font-size:1.05rem;background:var(--surface2);border:1px solid var(--line);border-radius:16px;padding:16px}
.level-tabs{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:12px 0}
.level-tabs button{font:inherit;font-weight:700;padding:11px;border-radius:14px;border:1px solid var(--line);background:var(--surface);color:inherit;cursor:pointer;min-height:48px}
.level-tabs button.on{background:#0b2a3f;color:#fbbf24;border-color:#0b2a3f}
.vocab-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0}
.vocab-chip{text-align:right;font:inherit;background:var(--surface2);border:1px solid var(--line);border-radius:14px;padding:10px 12px;cursor:pointer;color:inherit;min-height:52px}
.vocab-chip b{direction:ltr;unicode-bidi:embed}
.news-q{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px;margin:10px 0}
.news-q .opts{display:grid;gap:8px;margin-top:10px}
"""
s = s.replace("</style>", CSS + "</style>", 1)

HOME = '''<section class="news-card" aria-label="خبر امروز آلمانی"><h2 class="section" style="margin-top:0">خبر امروز آلمانی</h2><p class="section-sub" id="newsHomeSub">یک خبر کوتاه در سه سطح A1، A2 و B1؛ با صدا، واژه و سؤال. هر روز خبر تازه.</p><button class="ctl" id="newsOpen" type="button">خواندن خبر امروز</button></section>
'''
anchor = '<section class="progress-card"'
s = s.replace(anchor, HOME + anchor, 1)

VIEW = '''<div id="newsView" class="hidden"><div class="wrap" style="padding-top:10px">
<button class="back-btn" id="newsBack">→ برگشت</button>
<div class="lesson-head"><h2>خبر امروز آلمانی</h2><div class="de">Nachrichten in drei Niveaus</div><p>هر خبر را در سطح خودت بخوان: اول A1، بعد A2 و B1. متن‌ها اصل و تمرینی‌اند، نه خبر رسمی خبرگزاری.</p></div>
<div id="newsList" class="news-list"></div><div id="newsDetail"></div>
</div></div>
'''
s = s.replace('<div id="practiceView"', VIEW + '<div id="practiceView"', 1)

s = s.replace('<button class="hub-item" data-go="dailyBtn">',
 '<button class="hub-item" data-go="newsOpen"><b>خبر امروز آلمانی</b><span>خبر کوتاه در سه سطح A1 تا B1</span></button>\n<button class="hub-item" data-go="dailyBtn">', 1)

s = s.replace('"courseView","premiumView"]', '"courseView","premiumView","newsView"]', 1)
s = s.replace('premiumView:"navPremium"}', 'premiumView:"navPremium",newsView:"navPractice"}', 1)

JS = r"""
/* ===== خبر امروز آلمانی — محتوای اصل تمرینی، سه سطح ===== */
var NEWS=[
{id:"zug",cat:"حمل‌ونقل",fa:"قطارها سر وقت‌تر می‌شوند",de:"Züge werden pünktlicher",
 a1:"Viele Menschen fahren mit dem Zug. Der Zug ist oft zu spät. Jetzt arbeitet die Bahn an den Gleisen. Die Züge sollen pünktlicher werden. Die Fahrgäste freuen sich. Sie wollen nicht lange warten.",
 a2:"Viele Menschen fahren jeden Tag mit dem Zug zur Arbeit. Aber die Züge sind oft zu spät, und die Fahrgäste müssen lange warten. Deshalb repariert die Bahn jetzt viele Gleise und Bahnhöfe. Die Arbeit dauert einige Monate. Danach sollen die Züge pünktlicher fahren. Die Fahrgäste hoffen, dass sie morgens besser planen können.",
 b1:"Wer jeden Tag mit dem Zug zur Arbeit fährt, kennt das Problem: Verspätungen machen die Planung schwierig und kosten Zeit. Deshalb investiert die Bahn in neue Gleise, moderne Stellwerke und bessere Informationen an den Bahnhöfen. Während der Bauarbeiten kann es zwar noch zu Einschränkungen kommen, danach sollen die Züge aber deutlich pünktlicher sein. Fahrgäste wünschen sich vor allem verlässliche Zeiten, damit Anschlüsse nicht verpasst werden.",
 vocab:[["die Verspätung","تأخیر"],["das Gleis","خط/سکو"],["der Fahrgast","مسافر"],["pünktlich","سر وقت"],["der Anschluss","اتصال/قطار بعدی"],["verlässlich","قابل اعتماد"]],
 q:[["Warum sind die Fahrgäste unzufrieden?",["Die Züge sind oft zu spät.","Die Züge sind zu schnell.","Es gibt keine Bahnhöfe."],0,"چون قطارها اغلب تأخیر دارند."],
    ["Was repariert die Bahn?",["Autos","Gleise und Bahnhöfe","Flugzeuge"],1,"خط‌ها و ایستگاه‌ها تعمیر می‌شوند."],
    ["Was wünschen sich die Fahrgäste?",["Längere Wartezeiten","Verlässliche Zeiten","Weniger Züge"],1,"زمان‌بندی قابل اعتماد می‌خواهند."]]},
{id:"fahrrad",cat:"شهر و زندگی",fa:"دوچرخه‌های بیشتر در شهر",de:"Mehr Fahrräder in der Stadt",
 a1:"In der Stadt fahren viele Menschen Fahrrad. Das ist gesund und billig. Die Stadt baut neue Wege für Fahrräder. Kinder können sicher zur Schule fahren. Autos brauchen weniger Platz.",
 a2:"Immer mehr Menschen fahren in der Stadt mit dem Fahrrad zur Arbeit oder zur Schule. Das ist gesund, günstig und gut für die Luft. Deshalb baut die Stadt neue, breite Radwege. An Kreuzungen gibt es bessere Ampeln für Radfahrer. So können auch Kinder sicherer zur Schule fahren. Einige Autofahrer finden das schwierig, weil sie weniger Platz haben.",
 b1:"Das Fahrrad wird in vielen Städten immer wichtiger: Es ist günstig, hält fit und verursacht keine Abgase. Damit mehr Menschen umsteigen, bauen Städte breitere Radwege und sicherere Kreuzungen. Gleichzeitig gibt es Diskussionen, weil Parkplätze und Fahrspuren für Autos weniger werden. Experten sagen, dass gute Radwege vor allem Kindern und älteren Menschen helfen, weil sie sich dann sicherer fühlen und öfter mit dem Rad fahren.",
 vocab:[["das Fahrrad","دوچرخه"],["der Radweg","مسیر دوچرخه"],["die Kreuzung","چهارراه"],["gesund","سالم"],["der Parkplatz","جای پارک"],["umsteigen","عوض کردن وسیله"]],
 q:[["Warum fahren viele Menschen Fahrrad?",["Es ist gesund und günstig.","Es ist sehr teuer.","Man braucht Benzin."],0,"سالم و ارزان است."],
    ["Was baut die Stadt?",["Neue Autobahnen","Breite Radwege","Flughäfen"],1,"مسیرهای پهن دوچرخه ساخته می‌شود."],
    ["Wem helfen gute Radwege besonders?",["Nur Autofahrern","Kindern und älteren Menschen","Niemandem"],1,"به کودکان و سالمندان کمک می‌کند."]]},
{id:"ausbildung",cat:"کار و آموزش",fa:"جوان‌ها دنبال آموزش حرفه‌ای",de:"Junge Leute suchen eine Ausbildung",
 a1:"Viele junge Leute suchen eine Ausbildung. Sie lernen einen Beruf und verdienen Geld. Pflege, Handwerk und Technik sind beliebt. Die Firmen brauchen neue Mitarbeiter. Eine Ausbildung dauert zwei oder drei Jahre.",
 a2:"Nach der Schule suchen viele junge Leute eine Ausbildung. Sie lernen einen Beruf in einer Firma und gehen auch zur Berufsschule. Besonders beliebt sind Pflege, Handwerk und Technik, weil dort viele Mitarbeiter fehlen. Eine Ausbildung dauert meistens zwei oder drei Jahre. Am Ende machen die Auszubildenden eine Prüfung und können dann als Fachkräfte arbeiten.",
 b1:"Der Fachkräftemangel ist in vielen Branchen groß, deshalb werben Firmen aktiv um Auszubildende. Wer eine Ausbildung macht, lernt den Beruf praktisch im Betrieb und theoretisch in der Berufsschule. Besonders gefragt sind Pflegekräfte, Handwerker und Techniker. Für Bewerber lohnt es sich, früh Praktika zu machen und die Bewerbung sorgfältig zu schreiben. Nach der Prüfung sind die Chancen auf eine feste Stelle in vielen Berufen gut.",
 vocab:[["die Ausbildung","آموزش حرفه‌ای"],["der Beruf","شغل/حرفه"],["die Fachkraft","نیروی متخصص"],["die Bewerbung","درخواست کار"],["die Prüfung","امتحان"],["das Praktikum","کارآموزی"]],
 q:[["Wo lernen Auszubildende?",["Nur zu Hause","In der Firma und in der Berufsschule","Nur im Ausland"],1,"در شرکت و مدرسه حرفه‌ای یاد می‌گیرند."],
    ["Welche Bereiche sind besonders gefragt?",["Pflege, Handwerk und Technik","Nur Sport","Nur Musik"],0,"پرستاری، صنایع دستی و فنی پرتقاضاست."],
    ["Wie lange dauert eine Ausbildung meistens?",["Zwei oder drei Jahre","Zehn Jahre","Einen Monat"],0,"معمولاً دو یا سه سال طول می‌کشد."]]},
{id:"bibliothek",cat:"فرهنگ",fa:"کتابخانه تا دیر وقت باز است",de:"Die Bibliothek bleibt länger offen",
 a1:"Die Bibliothek ist jetzt länger offen. Studenten lernen dort am Abend. Kinder lesen Bücher und hören Geschichten. Man kann auch Computer benutzen. Der Eintritt ist kostenlos.",
 a2:"Die Stadtbibliothek bleibt jetzt bis zum Abend offen. Viele Studenten lernen dort, weil es zu Hause oft laut ist. Kinder können Bücher lesen und an Vorlesestunden teilnehmen. Außerdem gibt es Computer mit Internet und Hilfe bei Bewerbungen. Der Eintritt ist kostenlos, nur für den Ausweis bezahlt man einen kleinen Betrag im Jahr.",
 b1:"Bibliotheken sind längst mehr als ein Ort für Bücher: Sie bieten ruhige Arbeitsplätze, Internet, Sprachkurse und Hilfe bei Formularen. Weil viele Menschen tagsüber arbeiten, verlängern manche Städte die Öffnungszeiten bis in den Abend. Besonders Studenten und Familien nutzen das Angebot. Kritiker fragen, wer die längeren Zeiten bezahlt. Die Städte antworten, dass Bildung und Zugang zu Informationen für alle wichtig sind.",
 vocab:[["die Bibliothek","کتابخانه"],["die Öffnungszeit","ساعت کاری"],["der Ausweis","کارت عضویت"],["kostenlos","رایگان"],["das Formular","فرم"],["der Arbeitsplatz","محل کار/مطالعه"]],
 q:[["Warum lernen Studenten in der Bibliothek?",["Es ist dort ruhig.","Es ist dort laut.","Sie müssen dort schlafen."],0,"چون آنجا آرام است."],
    ["Was kann man in der Bibliothek noch machen?",["Autos reparieren","Computer und Internet benutzen","Züge fahren"],1,"کامپیوتر و اینترنت هم هست."],
    ["Was kostet der Eintritt?",["Viel Geld","Er ist kostenlos","Zehn Euro pro Stunde"],1,"ورود رایگان است."]]},
{id:"markt",cat:"غذا و خرید",fa:"غذای محلی در بازار هفتگی",de:"Regionales Essen auf dem Wochenmarkt",
 a1:"Auf dem Markt kaufen viele Menschen Gemüse und Obst. Das Essen kommt aus der Region. Es ist frisch und schmeckt gut. Die Bauern verkaufen auch Brot, Eier und Honig. Am Samstag ist der Markt sehr voll.",
 a2:"Jeden Samstag kaufen viele Familien auf dem Wochenmarkt ein. Dort gibt es frisches Gemüse, Obst, Brot, Eier und Honig von Bauern aus der Region. Die Wege sind kurz, deshalb ist das Essen frisch und die Umwelt wird weniger belastet. Manche Produkte kosten mehr als im Supermarkt, aber viele Kunden finden die Qualität besser und sprechen gern direkt mit den Verkäufern.",
 b1:"Regionale Produkte liegen im Trend: Kunden wollen wissen, woher ihr Essen kommt und wie es produziert wird. Auf Wochenmärkten können sie direkt mit den Erzeugern sprechen und saisonale Ware kaufen. Das stärkt die Landwirtschaft in der Region und verkürzt Transportwege. Allerdings ist nicht alles automatisch umweltfreundlich, und die Preise sind oft höher. Experten empfehlen, bewusst zu kaufen und Lebensmittel nicht wegzuwerfen.",
 vocab:[["der Wochenmarkt","بازار هفتگی"],["frisch","تازه"],["die Region","منطقه"],["der Bauer","کشاورز"],["saisonal","فصلی"],["wegwerfen","دور انداختن"]],
 q:[["Was verkaufen die Bauern auf dem Markt?",["Gemüse, Obst, Brot und Eier","Autos","Computer"],0,"سبزی، میوه، نان و تخم‌مرغ می‌فروشند."],
    ["Warum ist regionales Essen frisch?",["Die Wege sind kurz.","Es kommt mit dem Flugzeug.","Es liegt lange im Lager."],0,"مسیر حمل کوتاه است."],
    ["Was empfehlen Experten?",["Essen wegwerfen","Bewusst kaufen","Nur im Ausland kaufen"],1,"آگاهانه خرید کردن را توصیه می‌کنند."]]},
{id:"winter",cat:"آب‌وهوا",fa:"برف و آماده‌باش زمستانی",de:"Schnee und Winterdienst",
 a1:"Im Winter schneit es oft. Die Straßen sind weiß und glatt. Arbeiter streuen Salz und räumen den Schnee weg. Die Busse fahren langsamer. Kinder freuen sich über den Schnee und spielen draußen.",
 a2:"Wenn es im Winter stark schneit, werden Straßen und Gehwege schnell glatt. Deshalb beginnt der Winterdienst schon früh am Morgen: Fahrzeuge räumen den Schnee und streuen Salz oder Sand. Busse und Züge fahren langsamer, und manche Menschen kommen zu spät zur Arbeit. Kinder freuen sich dagegen über den Schnee und bauen Schneemänner im Park.",
 b1:"Starker Schneefall stellt Städte vor Herausforderungen: Gehwege müssen sicher sein, Busse sollen fahren und Rettungsdienste brauchen freie Straßen. Der Winterdienst plant seine Einsätze nach Wettervorhersagen und beginnt oft in der Nacht. Salz hilft gegen Glätte, kann aber Bäume und Wasser belasten, deshalb wird es sparsam eingesetzt. Wer mit dem Auto fährt, sollte mehr Zeit einplanen und Winterreifen haben.",
 vocab:[["der Schnee","برف"],["glatt","لغزنده"],["der Gehweg","پیاده‌رو"],["streuen","پاشیدن (نمک/شن)"],["die Vorhersage","پیش‌بینی"],["der Winterreifen","لاستیک زمستانی"]],
 q:[["Warum sind die Straßen gefährlich?",["Sie sind glatt.","Sie sind zu breit.","Sie sind neu."],0,"چون لغزنده‌اند."],
    ["Was macht der Winterdienst?",["Er räumt Schnee und streut Salz.","Er verkauft Autos.","Er baut Häuser."],0,"برف را پاک و نمک می‌پاشد."],
    ["Warum wird Salz sparsam eingesetzt?",["Es ist zu süß.","Es kann Bäume und Wasser belasten.","Es ist verboten, Salz zu sehen."],1,"به درخت‌ها و آب آسیب می‌زند."]]}
];
function newsTodayIdx(){var d=new Date();var day=Math.floor((d-new Date(d.getFullYear(),0,0))/864e5);return day%NEWS.length;}
function newsDone(){try{return JSON.parse(localStorage.getItem("news-done-v1")||"{}");}catch(e){return{};}}
function openNews(){
  showOnly("newsView");
  var ti=newsTodayIdx(), done=newsDone(), list=$("newsList");
  $("newsDetail").innerHTML="";
  list.innerHTML=NEWS.map(function(n,i){
    var free=(i===ti)||isPremium();
    return "<button class='news-item' data-news='"+i+"'><span class='news-cat"+(i===ti?" news-today":"")+"'>"+(i===ti?"خبر امروز · ":"")+esc2(n.cat)+"</span>"+
    "<div class='news-title-de'>"+esc2(n.de)+"</div><div>"+esc2(n.fa)+"</div>"+
    "<div class='mini'>"+(done[n.id]?"خوانده شد ✓ · ":"")+(free?"A1 · A2 · B1":"🔒 آرشیو — با اشتراک یا آزمایشی باز می‌شود")+"</div></button>";
  }).join("");
  list.querySelectorAll("[data-news]").forEach(function(b){b.onclick=function(){openNewsItem(+b.getAttribute("data-news"));};});
}
function openNewsItem(i){
  var n=NEWS[i], ti=newsTodayIdx();
  if(i!==ti && !isPremium()){openPremium("خبر امروز رایگان است؛ آرشیو خبرها با اشتراک یا ۷ روز آزمایشی باز می‌شود.");return;}
  var level="a1";
  function render(){
    var labels={a1:"A1 · ساده",a2:"A2 · متوسط",b1:"B1 · پیشرفته"};
    $("newsDetail").innerHTML=
    "<div class='news-card'><span class='news-cat'>"+esc2(n.cat)+"</span><div class='news-title-de'>"+esc2(n.de)+"</div><div>"+esc2(n.fa)+"</div>"+
    "<div class='level-tabs'>"+["a1","a2","b1"].map(function(l){return "<button data-lv='"+l+"' class='"+(l===level?"on":"")+"'>"+labels[l]+"</button>";}).join("")+"</div>"+
    "<div class='news-text'>"+esc2(n[level])+"</div>"+
    "<p style='margin:12px 0 0'><button class='ctl' id='newsListen' type='button'>🔊 گوش کن</button> <button class='ctl' id='newsRead' type='button'>خواندم ✓</button></p>"+
    "<h3>واژه‌های مهم — بزن تا بشنوی</h3><div class='vocab-grid'>"+
    n.vocab.map(function(v){return "<button class='vocab-chip' data-say='"+esc2(v[0])+"'><b>"+esc2(v[0])+"</b><br>"+esc2(v[1])+"</button>";}).join("")+"</div>"+
    "<h3>سؤال‌ها</h3>"+
    n.q.map(function(q,j){
      return "<div class='news-q'><b>"+faNum(j+1)+". </b><span dir='ltr'>"+esc2(q[0])+"</span><div class='opts'>"+
      q[1].map(function(o,k){return "<button class='opt' data-q='"+j+"' data-o='"+k+"' dir='ltr'>"+esc2(o)+"</button>";}).join("")+
      "</div><div class='feedback' role='status'></div></div>";
    }).join("")+"</div>";
    $("newsDetail").querySelectorAll("[data-lv]").forEach(function(b){b.onclick=function(){level=b.getAttribute("data-lv");render();};});
    $("newsListen").onclick=function(){speak(n[level]);};
    $("newsRead").onclick=function(){var d=newsDone();d[n.id]=true;try{localStorage.setItem("news-done-v1",JSON.stringify(d));}catch(e){}awardXp("news|read|"+n.id,5);$("newsRead").textContent="خوانده شد ✓";};
    $("newsDetail").querySelectorAll("[data-say]").forEach(function(b){b.onclick=function(){speak(b.getAttribute("data-say").replace(/^(der|die|das) /,""));};});
    $("newsDetail").querySelectorAll("[data-q]").forEach(function(b){b.onclick=function(){
      var j=+b.getAttribute("data-q"),k=+b.getAttribute("data-o"),q=n.q[j];
      var box=b.closest(".news-q"),fb=box.querySelector(".feedback");
      box.querySelectorAll(".opt").forEach(function(x){x.classList.remove("correct","wrong");});
      if(k===q[2]){b.classList.add("correct");fb.className="feedback show ok";fb.textContent="درست است. "+q[3];awardXp("news|"+n.id+"|"+j,5);}
      else{b.classList.add("wrong");fb.className="feedback show bad";fb.textContent="نه. دوباره متن را بخوان و تلاش کن.";}
    };});
    $("newsDetail").scrollIntoView({behavior:"smooth"});
  }
  render();
}
(function(){
  var t=NEWS[newsTodayIdx()];
  var sub=$("newsHomeSub"); if(sub)sub.textContent="خبر امروز: «"+t.fa+"» — در سه سطح A1، A2 و B1، با صدا، واژه و سؤال.";
  $("newsOpen").addEventListener("click",openNews);
  $("newsBack").addEventListener("click",function(){showOnly("homeView");updateProgress();});
})();
"""
s = s.replace("</script>\n</body>", JS + "\n</script>\n</body>", 1)
p.write_text(s, encoding="utf-8")
print("ok", len(s))
