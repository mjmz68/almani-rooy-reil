#!/usr/bin/env python3
"""Lexicon v1 (2026-12-30): patterns from Mohammad Javad's encyclopedia
sample applied to the career view with the app's own real data only.
Applied: stats row + progress bar, global search with clear button and
result counts, mode tabs (paths / bookmarked / add own word), filter
chips, word & sentence cards with article colours, bookmark + known
actions, empty states, per-path progress on cards.
NOT imported: the sample's word data, KldB codes, shortage (§18g)
claims, per-word levels and plurals — unverified / not in our data.
"""
import pathlib

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
assert "lexicon-v1" not in s
assert s.count("</body>") == 1

BLOCK = r"""
<style>
/* lexicon-v1: encyclopedia patterns on the career view, app identity kept */
#careerView .wrap:has(>#careerDetail:not(:empty))>#lexPanel{display:none}
#careerView .wrap.lex-hide-grid>#careerGrid{display:none}
.lex-panel{margin-top:14px}
.lex-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.lex-stat{background:var(--surface);border:1.5px solid var(--line);border-radius:16px;
 padding:12px 8px;text-align:center;box-shadow:var(--shadow)}
.lex-stat b{display:block;font-size:1.5rem;line-height:1.35;color:var(--navy-ink,var(--ink))}
html[data-theme="dark"] .lex-stat b{color:#ffd27a}
.lex-stat span{color:var(--muted);font-weight:800;font-size:.86rem}
.lex-progress{height:8px;background:var(--surface2);border:1px solid var(--line);
 border-radius:999px;overflow:hidden;margin-top:10px}
.lex-progress i{display:block;height:100%;width:0;border-radius:999px;
 background:linear-gradient(90deg,var(--teal),var(--amber));transition:width .3s ease}
.lex-search{position:relative;margin-top:14px}
.lex-search input{width:100%;min-height:54px;border:1.5px solid var(--line);background:var(--surface);
 color:var(--ink);border-radius:16px;padding:12px 46px 12px 46px;font:inherit;font-size:1rem;outline:none}
.lex-search input:focus{border-color:var(--teal);box-shadow:0 0 0 3px var(--teal-soft)}
.lex-search .lex-search-ico{position:absolute;inset-inline-start:15px;top:50%;transform:translateY(-50%);
 width:20px;height:20px;color:var(--muted);pointer-events:none}
.lex-clear{position:absolute;inset-inline-end:7px;top:50%;transform:translateY(-50%);width:40px;height:40px;
 border:0;background:transparent;color:var(--muted);border-radius:10px;cursor:pointer;
 display:none;align-items:center;justify-content:center;font-size:1.25rem;font-family:inherit}
.lex-clear.visible{display:flex}
.lex-search input::-webkit-search-cancel-button{-webkit-appearance:none;appearance:none}
.lex-tabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin-top:12px;
 background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:6px;box-shadow:var(--shadow)}
.lex-tabs button{border:0;border-radius:13px;min-height:48px;padding:10px 4px;background:transparent;
 color:var(--ink);font:inherit;font-weight:900;cursor:pointer;min-width:0;line-height:1.45}
.lex-tabs button.active{background:var(--navy);color:#fff}
html[data-theme="dark"] .lex-tabs button.active{background:var(--amber);color:#231600}
.lex-chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.lex-chip{min-height:42px;padding:7px 16px;border-radius:999px;border:1.5px solid var(--line);
 background:var(--surface);color:var(--muted);font:inherit;font-weight:800;cursor:pointer}
.lex-chip.active{background:var(--teal-soft);color:var(--teal-ink,var(--teal));border-color:var(--teal)}
.lex-chip .de{direction:ltr;unicode-bidi:isolate}
.lex-head{margin:18px 2px 10px;display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.lex-head h3{margin:0;font-size:1.08rem}
.lex-head small{color:var(--muted);font-weight:800;white-space:nowrap}
.lex-list{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
@media(min-width:720px){.lex-list{grid-template-columns:repeat(2,minmax(0,1fr))}}
.lex-card{background:var(--surface);border:1.5px solid var(--line);border-radius:18px;
 padding:14px 16px;box-shadow:var(--shadow)}
.lex-card.learned{border-color:var(--green,#1c9d63)}
.lex-card-top{display:flex;justify-content:space-between;align-items:flex-start;gap:8px}
.lex-de{direction:ltr;text-align:left;flex:1;min-width:0}
.lex-art{display:inline-block;border-radius:7px;padding:1px 8px;font-weight:900;font-size:.78rem;
 margin-inline-end:6px;vertical-align:middle;direction:ltr}
.lex-art.art-other{background:var(--amber-soft,#fdf0d5);color:var(--amber-ink,#8a5a00)}
html[data-theme="dark"] .lex-art.art-other{background:rgba(232,163,23,.16);color:#ffd27a}
.lex-term{font-size:1.08rem;font-weight:900;overflow-wrap:break-word}
.lex-fa{font-weight:800;margin-top:7px;line-height:1.9}
.lex-sent-de{direction:ltr;text-align:left;font-weight:800;line-height:1.65;overflow-wrap:break-word}
.lex-meta{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;
 margin-top:11px;padding-top:10px;border-top:1px dashed var(--line)}
.lex-track{color:var(--muted);font-size:.84rem;font-weight:800}
.lex-actions{display:flex;gap:6px;flex-wrap:wrap}
.lex-act{min-height:42px;padding:7px 13px;border-radius:11px;border:1.5px solid var(--line);
 background:var(--surface2);color:var(--ink);font:inherit;font-size:.86rem;font-weight:900;cursor:pointer}
.lex-act.on-bookmark{background:var(--amber-soft,#fdf0d5);border-color:var(--amber);color:var(--amber-ink,#8a5a00)}
html[data-theme="dark"] .lex-act.on-bookmark{background:rgba(232,163,23,.16);color:#ffd27a}
.lex-act.on-known{background:var(--green-bg,#dcfce7);border-color:var(--green,#1c9d63);color:#15803d}
html[data-theme="dark"] .lex-act.on-known{background:#14532d;color:#86efac}
.lex-act.danger{color:#be123c}
.lex-empty{text-align:center;color:var(--muted);background:var(--surface);
 border:1.5px dashed var(--line);border-radius:18px;padding:26px 16px;line-height:2;font-weight:700}
.lex-form{background:var(--surface);border:1.5px solid var(--line);border-radius:18px;
 padding:16px;margin-top:14px;box-shadow:var(--shadow)}
.lex-form h3{margin:0 0 4px}
.lex-form .mini{margin:0 0 12px}
.lex-form-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
@media(min-width:640px){.lex-form-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
.lex-field label{display:block;font-weight:900;font-size:.88rem;margin-bottom:5px}
.lex-field input,.lex-field select{width:100%;min-height:50px;padding:10px 12px;
 border:1.5px solid var(--line);border-radius:13px;background:var(--bg);color:var(--ink);font:inherit}
.lex-field input.ltr{direction:ltr;text-align:left}
.lex-form-msg{min-height:26px;margin-top:10px;font-weight:900;color:#15803d}
html[data-theme="dark"] .lex-form-msg{color:#86efac}
.lex-card-prog{margin-top:11px}
.lex-card-prog .bar{height:7px;background:var(--surface2);border:1px solid var(--line);
 border-radius:999px;overflow:hidden}
.lex-card-prog .bar i{display:block;height:100%;background:linear-gradient(90deg,var(--teal),var(--amber))}
.lex-card-prog small{display:block;margin-top:5px;color:var(--muted);font-weight:800}
@media(max-width:560px){.lex-tabs button{font-size:.86rem}.lex-stat b{font-size:1.3rem}}
</style>
<script>
/* lexicon-v1 logic: search / bookmark / known / own words on real app data */
(function(){
  var grid=document.getElementById("careerGrid");
  if(!grid||typeof CAREER_TRACKS==="undefined"||document.getElementById("lexPanel"))return;
  var wrap=grid.parentNode;
  var BM_KEY="career-bookmarks-v1", CUSTOM_KEY="career-custom-words-v1",
      KNOWN_KEY="career-word-known-v1";
  function read(key,fb){try{var v=JSON.parse(localStorage.getItem(key)||"null");
    return v==null?fb:v;}catch(e){return fb;}}
  function write(key,v){try{localStorage.setItem(key,JSON.stringify(v));}catch(e){}}
  function esc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;")
    .replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
  function fa(n){return typeof faNum==="function"?faNum(n):String(n);}
  function norm(x){return String(x||"").toLowerCase()
    .replace(/ä/g,"a").replace(/ö/g,"o").replace(/ü/g,"u").replace(/ß/g,"ss")
    .replace(/ي/g,"ی").replace(/ك/g,"ک").replace(/‌/g," ").trim();}
  function wordNorm(v){
    if(Array.isArray(v))return{de:v[0]||"",fa:v[1]||"",extra:v[2]||""};
    var p=String(v).split(" — ");
    return{de:p[0]||"",fa:p.slice(1).join(" — "),extra:""};
  }
  function artOf(de){var a=String(de).trim().split(/\s+/)[0].toLowerCase();
    return (a==="der"||a==="die"||a==="das")?a:"other";}
  function customWords(){var c=read(CUSTOM_KEY,[]);return Array.isArray(c)?c:[];}
  function allWords(){
    var out=[];
    CAREER_TRACKS.forEach(function(m,i){
      (m[4]||[]).forEach(function(v){var w=wordNorm(v);
        out.push({id:"w:"+m[0]+"|"+w.de,trackIdx:i,trackId:m[0],trackFa:m[1],
          de:w.de,fa:w.fa,extra:w.extra,art:artOf(w.de),wip:m[4].length<=30,custom:false});});
    });
    customWords().forEach(function(c){
      var i=0;CAREER_TRACKS.forEach(function(m,j){if(m[0]===c.trackId)i=j;});
      out.unshift({id:"w:custom|"+c.id,trackIdx:i,trackId:"custom",trackFa:"واژه شخصی من",
        de:c.de,fa:c.fa,extra:"",art:artOf(c.de),wip:false,custom:true,customId:c.id});
    });
    return out;
  }
  function allSentences(){
    var out=[];
    CAREER_TRACKS.forEach(function(m,i){
      (m[5]||[]).forEach(function(v){
        var de=Array.isArray(v)?(v[0]||""):String(v),
            faText=Array.isArray(v)?(v[1]||""):"";
        if(de)out.push({id:"s:"+m[0]+"|"+de,trackIdx:i,trackId:m[0],trackFa:m[1],
          de:de,fa:faText,wip:m[4].length<=30});
      });
    });
    return out;
  }
  function bookmarks(){var b=read(BM_KEY,{});return b&&typeof b==="object"?b:{};}
  function knownStore(){var k=read(KNOWN_KEY,{});return k&&typeof k==="object"?k:{};}
  function knownKey(w){return (w.custom?"custom":w.trackId)+"|"+w.de;}
  function isKnown(w){return knownStore()[knownKey(w)]===1;}
  function learnedCount(){
    var k=knownStore(),n=0;
    Object.keys(k).forEach(function(key){
      if(k[key]===1&&key.slice(-4)!=="|due")n++;});
    return n;
  }

  var panel=document.createElement("section");
  panel.className="lex-panel";panel.id="lexPanel";
  panel.setAttribute("aria-label","دایره‌المعارف واژه‌های شغلی");
  panel.innerHTML=
    '<div class="lex-stats" aria-label="آمار واژه‌های شغلی">'
    +'<div class="lex-stat"><b id="lexStatTotal">۰</b><span>واژه شغلی</span></div>'
    +'<div class="lex-stat"><b id="lexStatKnown">۰</b><span>بلدم</span></div>'
    +'<div class="lex-stat"><b id="lexStatSaved">۰</b><span>نشان‌شده</span></div></div>'
    +'<div class="lex-progress" aria-label="پیشرفت واژه‌ها"><i id="lexProgressFill"></i></div>'
    +'<div class="lex-search">'
    +'<svg class="lex-search-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
    +'<input id="lexSearch" type="search" placeholder="جستجو در همه مسیرها؛ فارسی یا آلمانی، مثل: قرارداد یا Computer" aria-label="جستجوی واژه و جمله در همه مسیرهای شغلی">'
    +'<button class="lex-clear" id="lexClear" type="button" aria-label="پاک کردن جستجو">×</button></div>'
    +'<nav class="lex-tabs" aria-label="بخش‌های دایره‌المعارف">'
    +'<button type="button" data-lex-tab="paths" class="active">مسیرهای شغلی</button>'
    +'<button type="button" data-lex-tab="saved">نشان‌شده‌ها</button>'
    +'<button type="button" data-lex-tab="add">افزودن واژه</button></nav>'
    +'<div class="lex-chips" id="lexChips" aria-label="فیلتر نتیجه‌ها">'
    +'<button type="button" class="lex-chip active" data-lex-filter="all">همه</button>'
    +'<button type="button" class="lex-chip" data-lex-filter="der"><span class="de">der</span></button>'
    +'<button type="button" class="lex-chip" data-lex-filter="die"><span class="de">die</span></button>'
    +'<button type="button" class="lex-chip" data-lex-filter="das"><span class="de">das</span></button>'
    +'<button type="button" class="lex-chip" data-lex-filter="wip">در حال تکمیل‌ها</button>'
    +'<button type="button" class="lex-chip" data-lex-filter="saved">فقط نشان‌شده</button></div>'
    +'<div id="lexBody"></div>';
  wrap.insertBefore(panel,grid);

  var state={tab:"paths",filter:"all",query:""};
  var body=document.getElementById("lexBody");
  var searchInput=document.getElementById("lexSearch");
  var clearBtn=document.getElementById("lexClear");

  function updateStats(){
    var total=allWords().length,known=learnedCount(),
        saved=Object.keys(bookmarks()).length;
    document.getElementById("lexStatTotal").textContent=fa(total);
    document.getElementById("lexStatKnown").textContent=fa(known);
    document.getElementById("lexStatSaved").textContent=fa(saved);
    document.getElementById("lexProgressFill").style.width=
      (total?Math.min(100,Math.round(known*100/total)):0)+"%";
  }

  function wordCard(w){
    var bm=!!bookmarks()[w.id],known=isKnown(w);
    return '<article class="lex-card'+(known?" learned":"")+'">'
      +'<div class="lex-card-top"><div class="lex-de">'
      +'<span class="lex-art art-'+w.art+'">'+(w.art==="other"?"واژه":w.art)+'</span>'
      +'<span class="lex-term">'+esc(w.art==="other"?w.de:w.de.replace(/^(der|die|das)\s+/i,""))+'</span>'
      +(w.extra?'<div class="mini" dir="ltr" style="text-align:left">'+esc(w.extra)+'</div>':"")
      +'</div>'+(w.wip?'<span class="wip-badge">در حال تکمیل</span>':"")+'</div>'
      +'<div class="lex-fa">'+esc(w.fa)+'</div>'
      +'<div class="lex-meta"><span class="lex-track">'+esc(w.trackFa)+'</span>'
      +'<span class="lex-actions">'
      +'<button type="button" class="lex-act'+(bm?" on-bookmark":"")+'" data-lex-bm="'+esc(w.id)+'">'
      +(bm?"★ نشان‌شده":"☆ نشان")+'</button>'
      +'<button type="button" class="lex-act'+(known?" on-known":"")+'" data-lex-known="'+esc(w.id)+'">'
      +(known?"✓ بلدم":"بلدم")+'</button>'
      +'<button type="button" class="lex-act" data-lex-speak="'+esc(w.de)+'">تلفظ</button>'
      +'<button type="button" class="lex-act" data-lex-go="'+w.trackIdx+'">مسیر</button>'
      +(w.custom?'<button type="button" class="lex-act danger" data-lex-del="'+esc(w.customId)+'">حذف</button>':"")
      +'</span></div></article>';
  }
  function sentenceCard(p){
    var bm=!!bookmarks()[p.id];
    return '<article class="lex-card">'
      +'<div class="lex-sent-de">'+esc(p.de)+'</div>'
      +(p.fa?'<div class="lex-fa">'+esc(p.fa)+'</div>':"")
      +'<div class="lex-meta"><span class="lex-track">جمله · '+esc(p.trackFa)+'</span>'
      +'<span class="lex-actions">'
      +'<button type="button" class="lex-act'+(bm?" on-bookmark":"")+'" data-lex-bm="'+esc(p.id)+'">'
      +(bm?"★ نشان‌شده":"☆ نشان")+'</button>'
      +'<button type="button" class="lex-act" data-lex-speak="'+esc(p.de)+'">تلفظ</button>'
      +'<button type="button" class="lex-act" data-lex-go="'+p.trackIdx+'">مسیر</button>'
      +'</span></div></article>';
  }
  function matchesFilterWord(w){
    if(state.filter==="all")return true;
    if(state.filter==="wip")return w.wip;
    if(state.filter==="saved")return !!bookmarks()[w.id];
    return w.art===state.filter;
  }
  function matchesFilterSentence(p){
    if(state.filter==="all")return true;
    if(state.filter==="wip")return p.wip;
    if(state.filter==="saved")return !!bookmarks()[p.id];
    return false;
  }

  function renderResults(){
    var q=norm(state.query);
    var words=allWords().filter(function(w){
      return matchesFilterWord(w)&&(!q||norm(w.de+" "+w.fa+" "+w.trackFa).indexOf(q)>=0);});
    var sents=allSentences().filter(function(p){
      return matchesFilterSentence(p)&&(!q||norm(p.de+" "+p.fa+" "+p.trackFa).indexOf(q)>=0);});
    var wShown=words.slice(0,60),sShown=sents.slice(0,30);
    body.innerHTML=
      '<div class="lex-head"><h3>نتیجه جستجو برای «'+esc(state.query)+'»</h3>'
      +'<small>'+fa(words.length)+' واژه · '+fa(sents.length)+' جمله</small></div>'
      +(words.length?'<div class="lex-list">'+wShown.map(wordCard).join("")+'</div>'
        +(words.length>60?'<p class="mini" style="margin-top:10px">۶۰ واژه اول نشان داده شد؛ جستجو را دقیق‌تر کن تا بقیه را ببینی.</p>':"")
        :'<div class="lex-empty">واژه‌ای با این جستجو و فیلتر پیدا نشد.<br>شکل دیگری از واژه را امتحان کن یا فیلتر را روی «همه» بگذار.</div>')
      +(sents.length?'<div class="lex-head"><h3>جمله‌های کاری</h3><small>'+fa(sents.length)+' جمله</small></div>'
        +'<div class="lex-list">'+sShown.map(sentenceCard).join("")+'</div>'
        +(sents.length>30?'<p class="mini" style="margin-top:10px">۳۰ جمله اول نشان داده شد.</p>':""):"");
    bindActions();
  }
  function renderSaved(){
    var bm=bookmarks();
    var words=allWords().filter(function(w){return bm[w.id]&&matchesFilterWord(w);});
    var sents=allSentences().filter(function(p){return bm[p.id]&&matchesFilterSentence(p);});
    body.innerHTML=
      '<div class="lex-head"><h3>نشان‌شده‌ها</h3><small>'+fa(words.length+sents.length)+' مورد</small></div>'
      +((words.length||sents.length)
        ?(words.length?'<div class="lex-list">'+words.map(wordCard).join("")+'</div>':"")
         +(sents.length?'<div class="lex-head"><h3>جمله‌های نشان‌شده</h3></div><div class="lex-list">'
           +sents.map(sentenceCard).join("")+'</div>':"")
        :'<div class="lex-empty">هنوز چیزی نشان نکرده‌ای.<br>در جستجو یا داخل هر مسیر، روی «☆ نشان» بزن تا اینجا جمع شود.</div>');
    bindActions();
  }
  function renderAdd(){
    var opts=CAREER_TRACKS.map(function(m){
      return '<option value="'+esc(m[0])+'">'+esc(m[1])+'</option>';}).join("");
    var customs=allWords().filter(function(w){return w.custom;});
    body.innerHTML=
      '<form class="lex-form" id="lexAddForm"><h3>افزودن واژه شخصی</h3>'
      +'<p class="mini">واژه خودت را اضافه کن؛ در جستجو، نشان‌شده‌ها و آمار همین بخش دیده می‌شود و روی همین دستگاه می‌ماند.</p>'
      +'<div class="lex-form-grid">'
      +'<div class="lex-field"><label for="lexInTrack">مسیر شغلی</label>'
      +'<select id="lexInTrack">'+opts+'</select></div>'
      +'<div class="lex-field"><label for="lexInArt">آرتیکل</label>'
      +'<select id="lexInArt"><option value="der">der (مذکر)</option>'
      +'<option value="die">die (مؤنث)</option><option value="das">das (خنثی)</option>'
      +'<option value="">بدون آرتیکل / فعل</option></select></div>'
      +'<div class="lex-field"><label for="lexInDe">واژه آلمانی *</label>'
      +'<input id="lexInDe" class="ltr" type="text" placeholder="Computer" required></div>'
      +'<div class="lex-field"><label for="lexInFa">معنی فارسی *</label>'
      +'<input id="lexInFa" type="text" placeholder="رایانه" required></div>'
      +'</div>'
      +'<button class="btn btn-amber" type="submit" style="width:100%;margin-top:14px">ذخیره واژه</button>'
      +'<div class="lex-form-msg" id="lexAddMsg" role="status"></div></form>'
      +'<div class="lex-head"><h3>واژه‌های شخصی من</h3><small>'+fa(customs.length)+' مورد</small></div>'
      +(customs.length?'<div class="lex-list">'+customs.map(wordCard).join("")+'</div>'
        :'<div class="lex-empty">هنوز واژه شخصی اضافه نکرده‌ای.</div>');
    bindActions();
    document.getElementById("lexAddForm").addEventListener("submit",function(e){
      e.preventDefault();
      var de=document.getElementById("lexInDe").value.trim(),
          faText=document.getElementById("lexInFa").value.trim(),
          art=document.getElementById("lexInArt").value,
          trackId=document.getElementById("lexInTrack").value;
      if(!de||!faText)return;
      if(art&&artOf(de)!==art)de=art+" "+de;
      var list=customWords();
      list.unshift({id:"c"+Date.now(),de:de,fa:faText,trackId:trackId,ts:Date.now()});
      write(CUSTOM_KEY,list);
      updateStats();renderAdd();
      var msg=document.getElementById("lexAddMsg");
      if(msg)msg.textContent="ذخیره شد؛ الان در جستجو هم پیدا می‌شود.";
    });
  }
  function render(){
    updateStats();
    panel.querySelectorAll("[data-lex-tab]").forEach(function(b){
      b.classList.toggle("active",b.getAttribute("data-lex-tab")===state.tab);});
    panel.querySelectorAll("[data-lex-filter]").forEach(function(b){
      b.classList.toggle("active",b.getAttribute("data-lex-filter")===state.filter);});
    clearBtn.classList.toggle("visible",!!state.query);
    var searching=!!state.query.trim();
    wrap.classList.toggle("lex-hide-grid",searching||state.tab!=="paths");
    if(searching)renderResults();
    else if(state.tab==="saved")renderSaved();
    else if(state.tab==="add")renderAdd();
    else body.innerHTML="";
  }
  function bindActions(){
    body.querySelectorAll("[data-lex-bm]").forEach(function(b){
      b.onclick=function(){var bm=bookmarks(),id=b.getAttribute("data-lex-bm");
        if(bm[id])delete bm[id];else bm[id]=1;
        write(BM_KEY,bm);render();};});
    body.querySelectorAll("[data-lex-known]").forEach(function(b){
      b.onclick=function(){
        var id=b.getAttribute("data-lex-known");
        var w=allWords().filter(function(x){return x.id===id;})[0];
        if(!w)return;
        var k=knownStore(),key=knownKey(w);
        if(k[key]===1){k[key]=-1;delete k[key+"|due"];}
        else{k[key]=1;k[key+"|due"]=Date.now()+7*86400000;}
        write(KNOWN_KEY,k);render();};});
    body.querySelectorAll("[data-lex-speak]").forEach(function(b){
      b.onclick=function(){if(typeof speak==="function")
        speak(b.getAttribute("data-lex-speak"),"passenger");};});
    body.querySelectorAll("[data-lex-go]").forEach(function(b){
      b.onclick=function(){var i=+b.getAttribute("data-lex-go");
        if(typeof renderCareers==="function")renderCareers();
        if(typeof openCareer==="function")openCareer(i);
        window.scrollTo(0,0);};});
    body.querySelectorAll("[data-lex-del]").forEach(function(b){
      b.onclick=function(){var id=b.getAttribute("data-lex-del");
        write(CUSTOM_KEY,customWords().filter(function(c){return c.id!==id;}));
        var bm=bookmarks();delete bm["w:custom|"+id];write(BM_KEY,bm);
        render();};});
  }

  searchInput.addEventListener("input",function(){
    state.query=searchInput.value;render();});
  clearBtn.onclick=function(){
    state.query="";searchInput.value="";render();searchInput.focus();};
  panel.querySelectorAll("[data-lex-tab]").forEach(function(b){
    b.onclick=function(){state.tab=b.getAttribute("data-lex-tab");render();};});
  panel.querySelectorAll("[data-lex-filter]").forEach(function(b){
    b.onclick=function(){state.filter=b.getAttribute("data-lex-filter");render();};});
  var nav=document.getElementById("navCareers");
  if(nav)nav.addEventListener("click",function(){setTimeout(render,0);});

  /* per-path progress bar on the sector cards */
  function decorateCards(){
    var k=knownStore();
    Array.prototype.forEach.call(grid.children,function(card,i){
      var m=CAREER_TRACKS[i];if(!m||card.querySelector(".lex-card-prog"))return;
      var known=0;
      Object.keys(k).forEach(function(key){
        if(k[key]===1&&(key.indexOf(m[0]+"|")===0||key.indexOf(m[0]+"-")===0))known++;});
      var total=m[4].length,pct=total?Math.min(100,Math.round(known*100/total)):0;
      var d=document.createElement("span");
      d.className="lex-card-prog";
      d.innerHTML='<span class="bar" style="display:block"><i style="width:'+pct+'%"></i></span>'
        +'<small>'+fa(known)+' از '+fa(total)+' واژه را بلدی</small>';
      card.appendChild(d);
    });
  }
  if(window.MutationObserver)
    new MutationObserver(function(){decorateCards();}).observe(grid,{childList:true});
  decorateCards();
  render();
})();
</script>
"""

s = s.replace("</body>", BLOCK + "\n</body>")
P.write_text(s, encoding="utf-8")
print("ok", len(s))
