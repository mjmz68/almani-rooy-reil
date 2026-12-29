#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""«ایستگاه مسیر» — بخش موازی اصل برای ایده‌های صف ۳۷ تا ۴۸.
CSS+HTML+JS را قبل از </body> تزریق می‌کند؛ منطق موجود، ورود و قفل
اشتراک دست نمی‌خورد. داده تازه فقط در localStorage با کلید almani-station-v1.
Idempotent: اجرای دوباره بلوک قبلی را با نسخه تازه جایگزین می‌کند.
محتوا اصل خودمان است؛ از رقیب فقط نیاز کاربر گرفته شده.
"""
import pathlib, re, sys

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")

BLOCK = r'''
<!-- parallel-station-v1 -->
<style>
#psEntry{width:100%;text-align:right;background:linear-gradient(135deg,var(--navy2),var(--teal));color:#fff;border:0;border-radius:22px;padding:18px;margin:0 0 14px;font:inherit;cursor:pointer;box-shadow:var(--shadow)}
#psEntry b{font-size:1.15rem;display:block}
#psEntry span{opacity:.88;font-size:.92rem}
#psOverlay{position:fixed;inset:0;z-index:200;background:var(--bg);color:var(--ink);overflow-y:auto;overscroll-behavior:contain;display:none}
#psOverlay.open{display:block}
.ps-wrap{max-width:720px;margin:0 auto;padding:14px 14px 110px;box-sizing:border-box}
.ps-head{display:flex;align-items:center;gap:12px;margin:6px 0 4px}
.ps-back{border:1.5px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;min-height:46px;padding:6px 18px;font:inherit;font-weight:900;cursor:pointer}
.ps-head h2{margin:0;font-size:1.45rem}
.ps-sub{color:var(--muted);margin:2px 0 12px}
.ps-nav{display:flex;gap:6px;overflow-x:auto;padding:6px;margin:10px 0 16px;background:var(--surface);border:1px solid var(--line);border-radius:16px;scrollbar-width:none}
.ps-nav button{flex:0 0 auto;border:0;border-radius:10px;padding:9px 12px;background:transparent;color:var(--ink);font:inherit;font-weight:900;cursor:pointer;white-space:nowrap}
.ps-nav button:hover{background:var(--surface2)}
.ps-card{background:var(--surface);border:1px solid var(--line);border-radius:24px;box-shadow:var(--shadow);padding:20px;margin:16px 0;box-sizing:border-box;max-width:100%}
.ps-card h3{margin:0 0 4px;font-size:1.18rem}
.ps-tag{display:inline-block;background:var(--amber-soft);color:var(--amber-ink);border-radius:999px;padding:1px 10px;font-size:.8rem;font-weight:900;margin-bottom:8px}
.ps-mini{color:var(--muted);font-size:.93rem;margin:4px 0 12px}
.ps-de{direction:ltr;text-align:left;font-weight:700}
.ps-btn{border:1.5px solid var(--line);background:var(--surface2);color:var(--ink);border-radius:14px;padding:10px 16px;font:inherit;font-weight:900;cursor:pointer;min-height:48px}
.ps-btn.amber{background:var(--amber);border-color:var(--amber);color:#231600}
.ps-btn.teal{background:var(--teal);border-color:var(--teal);color:#fff}
.ps-btn:disabled{opacity:.55;cursor:default}
.ps-row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:10px 0}
.ps-input{flex:1;min-width:0;box-sizing:border-box;padding:12px;border:1.5px solid var(--line);border-radius:14px;background:var(--surface);color:var(--ink);font:inherit;min-height:50px}
.ps-result{background:var(--surface2);border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin:10px 0;line-height:1.9;overflow-wrap:anywhere}
.ps-chips{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}
.ps-chip{border:1.5px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:6px 13px;font:inherit;font-weight:800;cursor:pointer;direction:ltr}
.ps-word{border:1.5px solid var(--line);border-radius:18px;padding:16px;margin:12px 0;background:var(--surface2)}
.ps-art{display:inline-block;border-radius:8px;padding:0 10px;font-weight:900;direction:ltr}
.ps-art.der{background:#dbeafe;color:#1d4ed8}.ps-art.die{background:#fce7f3;color:#be185d}.ps-art.das{background:#dcfce7;color:#15803d}
:root[data-theme="dark"] .ps-art.der{background:#1e3a5f;color:#93c5fd}
:root[data-theme="dark"] .ps-art.die{background:#4c1d2f;color:#fda4af}
:root[data-theme="dark"] .ps-art.das{background:#14532d;color:#86efac}
.ps-big{font-size:1.5rem;font-weight:900;direction:ltr;text-align:left}
.ps-rail{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;margin:16px 0 8px;position:relative}
.ps-rail:before{content:"";position:absolute;inset-inline:4%;top:21px;height:4px;border-radius:99px;background:var(--line)}
.ps-day{position:relative;text-align:center;font-size:.78rem;color:var(--muted);min-width:0}
.ps-dot{width:42px;height:42px;margin:0 auto 4px;border-radius:50%;border:2.5px solid var(--line);background:var(--surface);display:grid;place-items:center;font-weight:900;color:var(--muted);position:relative;z-index:1;box-sizing:border-box}
.ps-day.stamped .ps-dot{background:var(--teal);border-color:var(--teal);color:#fff}
.ps-day.repaired .ps-dot{background:var(--amber);border-color:var(--amber);color:#231600}
.ps-day.today .ps-dot{border-color:var(--amber);box-shadow:0 0 0 3px var(--amber-soft)}
.ps-line{position:relative;margin:14px 6px 6px;padding-inline-start:34px}
.ps-line:before{content:"";position:absolute;inset-inline-start:13px;top:10px;bottom:10px;width:4px;border-radius:99px;background:var(--line)}
.ps-stop{position:relative;padding:10px 0}
.ps-stop:before{content:"";position:absolute;inset-inline-start:-34px;top:16px;width:20px;height:20px;border-radius:50%;border:3.5px solid var(--line);background:var(--surface);box-sizing:border-box}
.ps-stop.done:before{background:var(--teal);border-color:var(--teal)}
.ps-stop.now:before{background:var(--amber);border-color:var(--amber);box-shadow:0 0 0 4px var(--amber-soft)}
.ps-stop b{display:block}
.ps-stop span{color:var(--muted);font-size:.9rem}
.ps-acc{width:100%;text-align:right;border:1.5px solid var(--line);background:var(--surface2);color:var(--ink);border-radius:16px;padding:13px 15px;font:inherit;font-weight:900;cursor:pointer;margin:6px 0;box-sizing:border-box}
.ps-acc-body{display:none;border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin:0 0 10px;line-height:1.95;background:var(--surface)}
.ps-acc-body.open{display:block}
.ps-opt{display:block;width:100%;text-align:right;border:1.5px solid var(--line);background:var(--surface2);color:var(--ink);border-radius:14px;padding:12px 14px;margin:8px 0;font:inherit;cursor:pointer;box-sizing:border-box;line-height:1.8}
.ps-opt.right{border-color:var(--teal);background:color-mix(in srgb,var(--teal) 14%,var(--surface))}
.ps-opt.wrong{border-color:#c0392b;background:color-mix(in srgb,#c0392b 10%,var(--surface))}
.ps-note-item{display:flex;gap:8px;align-items:center;border:1px solid var(--line);border-radius:14px;padding:10px 12px;margin:8px 0;background:var(--surface2);flex-wrap:wrap}
.ps-note-item .grow{flex:1;min-width:140px}
.ps-note-item select{padding:8px;border-radius:10px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink);font:inherit}
.ps-flip{border:2px solid var(--line);border-radius:20px;padding:28px 16px;text-align:center;cursor:pointer;background:var(--surface2);margin:12px 0;min-height:110px;display:flex;flex-direction:column;justify-content:center;gap:8px;box-sizing:border-box}
.ps-audio{width:100%;margin:8px 0}
.ps-check{display:flex;gap:8px;align-items:flex-start;padding:6px 0}
.ps-check input{width:22px;height:22px;flex:0 0 auto;accent-color:var(--teal)}
@media(max-width:420px){.ps-card{padding:16px}.ps-dot{width:36px;height:36px}.ps-day{font-size:.7rem}}
</style>
<div id="psOverlay" role="dialog" aria-modal="true" aria-label="ایستگاه مسیر">
 <div class="ps-wrap">
  <div class="ps-head"><button class="ps-back" id="psBack" type="button">→ برگشت</button><h2>ایستگاه مسیر</h2></div>
  <p class="ps-sub">ابزارهای کوچک مسیر شغلی‌ات: ریشهٔ کلمه، کارت واژه، بلیت روزانه، نقشهٔ خط، بلندگو، شیفت تمرینی و دفترچهٔ جیبی. همه با محتوای اصل خودمان.</p>
  <nav class="ps-nav" id="psNav" aria-label="بخش‌های ایستگاه مسیر"></nav>
  <div id="psBody"></div>
 </div>
</div>
<script>
(function(){
"use strict";
if(window.__psStation)return; window.__psStation=true;
var KEY="almani-station-v1";
function load(){try{var d=JSON.parse(localStorage.getItem(KEY)||"{}");if(!d||typeof d!=="object")d={};}catch(e){d={};}
 d.stamps=d.stamps||{};d.notebook=Array.isArray(d.notebook)?d.notebook:[];return d;}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
var S=load();
function esc(x){return String(x==null?"":x).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
function fa(n){return String(n).replace(/\d/g,function(d){return "۰۱۲۳۴۵۶۷۸۹"[d];});}
function $(id){return document.getElementById(id);}
function speak(de){try{if(!window.speechSynthesis)return;speechSynthesis.cancel();
 var u=new SpeechSynthesisUtterance(de);u.lang="de-DE";u.rate=.92;
 var v=speechSynthesis.getVoices().filter(function(x){return /^de/i.test(x.lang);})[0];
 if(v)u.voice=v;speechSynthesis.speak(u);}catch(e){}}
function progress(){try{return JSON.parse(localStorage.getItem("almny-rwy-ryl-progress-v2")||"null")||JSON.parse(localStorage.getItem("almny-rwy-ryl-progress-v1")||"{}")||{};}catch(e){return{};}}
function dayKey(d){return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");}
'''
BLOCK += r'''
/* ===== ۳۷: نمایهٔ اصل شکل‌های صرف‌شده ===== */
var FORMS=[
["ging","gehen","رفتن","گذشتهٔ ساده (Präteritum) از gehen","Gestern ging ich nach der Schicht nach Hause.","دیروز بعد از شیفت به خانه رفتم."],
["Häuser","das Haus","خانه","جمع das Haus با اوملات","Die Häuser neben dem Bahnhof sind alt.","خانه‌های کنار ایستگاه قدیمی‌اند."],
["Kinder","das Kind","بچه","جمع das Kind","Die Kinder warten mit ihren Eltern am Bahnsteig.","بچه‌ها با پدر و مادرشان روی سکو منتظرند."],
["Männer","der Mann","مرد","جمع der Mann با اوملات","Zwei Männer fragen nach dem Gleis.","دو مرد سراغ سکو را می‌گیرند."],
["war","sein","بودن","گذشتهٔ ساده از sein","Der Zug war gestern pünktlich.","قطار دیروز سر وقت بود."],
["hatte","haben","داشتن","گذشتهٔ ساده از haben","Ich hatte heute keine Pause.","امروز استراحت نداشتم."],
["musste","müssen","مجبور بودن","گذشتهٔ ساده از müssen","Wir mussten den Wagen wechseln.","مجبور شدیم واگن را عوض کنیم."],
["konnte","können","توانستن","گذشتهٔ ساده از können","Der Fahrgast konnte sein Ticket nicht finden.","مسافر نتوانست بلیتش را پیدا کند."],
["wollte","wollen","خواستن","گذشتهٔ ساده از wollen","Sie wollte einen Platz am Fenster.","او یک صندلی کنار پنجره می‌خواست."],
["durfte","dürfen","اجازه داشتن","گذشتهٔ ساده از dürfen","Niemand durfte auf dem Gleis stehen.","هیچ‌کس اجازه نداشت روی ریل بایستد."],
["wusste","wissen","دانستن","گذشتهٔ ساده از wissen","Ich wusste die Abfahrtszeit nicht.","ساعت حرکت را نمی‌دانستم."],
["nahm","nehmen","گرفتن / سوار شدن","گذشتهٔ ساده از nehmen","Er nahm den nächsten Zug nach Berlin.","او قطار بعدی به برلین را گرفت."],
["gab","geben","دادن","گذشتهٔ ساده از geben","Die Kollegin gab mir den Dienstplan.","همکارم برنامهٔ شیفت را به من داد."],
["sah","sehen","دیدن","گذشتهٔ ساده از sehen","Ich sah den Zug schon von weitem.","قطار را از دور دیدم."],
["kam","kommen","آمدن","گذشتهٔ ساده از kommen","Der Zug kam mit zehn Minuten Verspätung.","قطار با ده دقیقه تأخیر آمد."],
["fuhr","fahren","راندن / حرکت کردن","گذشتهٔ ساده از fahren","Der Zug fuhr langsam in den Bahnhof ein.","قطار آرام وارد ایستگاه شد."],
["trug","tragen","حمل کردن","گذشتهٔ ساده از tragen","Sie trug einen schweren Koffer.","او یک چمدان سنگین حمل می‌کرد."],
["schrieb","schreiben","نوشتن","گذشتهٔ ساده از schreiben","Ich schrieb die Übergabe ins Heft.","تحویل شیفت را در دفتر نوشتم."],
["sprach","sprechen","حرف زدن","گذشتهٔ ساده از sprechen","Der Chef sprach mit dem ganzen Team.","رئیس با همهٔ تیم حرف زد."],
["half","helfen","کمک کردن","گذشتهٔ ساده از helfen","Ein Kollege half der alten Dame.","یک همکار به خانم مسن کمک کرد."],
["fand","finden","پیدا کردن","گذشتهٔ ساده از finden","Endlich fand ich den richtigen Wagen.","بالاخره واگن درست را پیدا کردم."],
["brachte","bringen","آوردن","گذشتهٔ ساده از bringen","Der Fahrer brachte die Unterlagen ins Büro.","راننده مدارک را به دفتر آورد."],
["dachte","denken","فکر کردن","گذشتهٔ ساده از denken","Ich dachte, der Zug fährt schon ab.","فکر کردم قطار دارد حرکت می‌کند."],
["arbeitete","arbeiten","کار کردن","گذشتهٔ ساده از arbeiten (با -te)","Letzte Woche arbeitete ich nur nachts.","هفتهٔ پیش فقط شب‌ها کار می‌کردم."],
["machte","machen","انجام دادن","گذشتهٔ ساده از machen (با -te)","Wir machten eine kurze Pause.","یک استراحت کوتاه کردیم."],
["spielte","spielen","بازی کردن","گذشتهٔ ساده از spielen (با -te)","Die Kinder spielten im Wartebereich.","بچه‌ها در سالن انتظار بازی می‌کردند."],
["lernte","lernen","یاد گرفتن","گذشتهٔ ساده از lernen (با -te)","Er lernte die neuen Regeln schnell.","قوانین تازه را زود یاد گرفت."],
["kaufte","kaufen","خریدن","گذشتهٔ ساده از kaufen (با -te)","Sie kaufte die Fahrkarte am Automaten.","بلیت را از دستگاه خرید."],
["wartete","warten","منتظر ماندن","گذشتهٔ ساده از warten (با -ete)","Ich wartete am Bahnsteig auf den Zug.","روی سکو منتظر قطار ماندم."],
["antwortete","antworten","جواب دادن","گذشتهٔ ساده از antworten (با -ete)","Der Kollege antwortete sofort auf die Nachricht.","همکار فوراً به پیام جواب داد."],
["öffnete","öffnen","باز کردن","گذشتهٔ ساده از öffnen (با -ete)","Der Kollege öffnete die Tür für die Dame.","همکار در را برای خانم باز کرد."],
["Städte","die Stadt","شهر","جمع die Stadt با اوملات","Der Zug hält in drei Städten.","قطار در سه شهر توقف می‌کند."],
["Bücher","das Buch","کتاب","جمع das Buch با اوملات","Die Bücher liegen im Dienstzimmer.","کتاب‌ها در اتاق شیفت‌اند."],
["Hände","die Hand","دست","جمع die Hand با اوملات","Waschen Sie sich bitte die Hände.","لطفاً دست‌هایتان را بشویید."],
["Füße","der Fuß","پا","جمع der Fuß با اوملات","Nach der Schicht tun mir die Füße weh.","بعد از شیفت پاهایم درد می‌کند."],
["Züge","der Zug","قطار","جمع der Zug با اوملات","Alle Züge fahren heute pünktlich.","همهٔ قطارها امروز سر وقت حرکت می‌کنند."],
["Pläne","der Plan","برنامه","جمع der Plan با اوملات","Die Pläne für morgen hängen an der Wand.","برنامه‌های فردا روی دیوار است."],
["Gäste","der Gast","مهمان","جمع der Gast با اوملات","Die Gäste fragen nach dem Frühstück.","مهمان‌ها سراغ صبحانه را می‌گیرند."],
["Nächte","die Nacht","شب","جمع die Nacht با اوملات","Drei Nächte hintereinander sind anstrengend.","سه شب پشت سر هم خسته‌کننده است."],
["Tage","der Tag","روز","جمع der Tag","In zwei Tagen beginnt mein Urlaub.","دو روز دیگر مرخصی‌ام شروع می‌شود."],
["Jahre","das Jahr","سال","جمع das Jahr","Er arbeitet seit zehn Jahren bei der Bahn.","ده سال است در راه‌آهن کار می‌کند."],
["Wege","der Weg","راه","جمع der Weg","Alle Wege zum Bahnsteig sind markiert.","همهٔ راه‌های سکو علامت‌گذاری شده‌اند."],
["Briefe","der Brief","نامه","جمع der Brief","Die Briefe liegen im Büro bereit.","نامه‌ها در دفتر آماده‌اند."],
["Tische","der Tisch","میز","جمع der Tisch","Die Tische im Speisewagen sind besetzt.","میزهای واگن رستوران پرند."],
["Stühle","der Stuhl","صندلی","جمع der Stuhl با اوملات","Im Warteraum stehen zehn Stühle.","در سالن انتظار ده صندلی هست."],
["Fenster","das Fenster","پنجره","جمع das Fenster (بدون تغییر)","Die Fenster im Wagen sind sauber.","پنجره‌های واگن تمیزند."],
["Zimmer","das Zimmer","اتاق","جمع das Zimmer (بدون تغییر)","Die Zimmer für die Schicht sind oben.","اتاق‌های شیفت طبقهٔ بالا هستند."],
["Lehrer","der Lehrer","معلم","جمع der Lehrer (بدون تغییر)","Die Lehrer reisen mit ihrer Klasse.","معلم‌ها با کلاسشان سفر می‌کنند."],
["Arbeiter","der Arbeiter","کارگر","جمع der Arbeiter (بدون تغییر)","Die Arbeiter reparieren das Gleis.","کارگرها ریل را تعمیر می‌کنند."],
["Frauen","die Frau","زن / خانم","جمع die Frau","Zwei Frauen suchen Wagen fünf.","دو خانم دنبال واگن پنج می‌گردند."],
["Kollegen","der Kollege","همکار","جمع der Kollege","Meine Kollegen helfen mir bei der Übergabe.","همکارانم در تحویل شیفت کمکم می‌کنند."],
["Freunde","der Freund","دوست","جمع der Freund","Seine Freunde warten am Ausgang.","دوستانش دم خروجی منتظرند."],
["Stunden","die Stunde","ساعت (مدت)","جمع die Stunde","Die Fahrt dauert drei Stunden.","سفر سه ساعت طول می‌کشد."],
["Minuten","die Minute","دقیقه","جمع die Minute","Wir haben noch fünf Minuten Zeit.","هنوز پنج دقیقه وقت داریم."],
["Fragen","die Frage","سؤال","جمع die Frage","Die Fahrgäste haben viele Fragen.","مسافرها سؤال‌های زیادی دارند."],
["Antworten","die Antwort","جواب","جمع die Antwort","Ich kenne nicht alle Antworten.","همهٔ جواب‌ها را نمی‌دانم."],
["Aufgaben","die Aufgabe","وظیفه / تمرین","جمع die Aufgabe","Heute habe ich viele Aufgaben.","امروز وظیفه‌های زیادی دارم."],
["Rechnungen","die Rechnung","صورت‌حساب","جمع die Rechnung","Die Rechnungen müssen bis Freitag fertig sein.","صورت‌حساب‌ها باید تا جمعه آماده باشند."],
["Termine","der Termin","قرار","جمع der Termin","Morgen habe ich zwei Termine im Büro.","فردا دو قرار در دفتر دارم."],
["Schichten","die Schicht","شیفت","جمع die Schicht","Nachtschichten sind am Wochenende ruhiger.","شیفت‌های شب آخر هفته آرام‌ترند."],
["Gleise","das Gleis","ریل / خط","جمع das Gleis","Die Gleise werden im Sommer repariert.","ریل‌ها تابستان تعمیر می‌شوند."],
["Wagen","der Wagen","واگن","جمع der Wagen (بدون تغییر)","Alle Wagen sind heute voll.","همهٔ واگن‌ها امروز پرند."],
["Türen","die Tür","در","جمع die Tür","Die Türen schließen automatisch.","درها خودکار بسته می‌شوند."],
["Sitze","der Sitz","صندلی (جای نشستن)","جمع der Sitz","Die Sitze am Fenster sind reserviert.","صندلی‌های کنار پنجره رزرو شده‌اند."],
["Fahrgäste","der Fahrgast","مسافر","جمع der Fahrgast با اوملات","Die Fahrgäste steigen bitte hier aus.","مسافرها لطفاً اینجا پیاده شوند."]];
function norm(x){return String(x||"").toLowerCase().trim().replace(/ä/g,"ae").replace(/ö/g,"oe").replace(/ü/g,"ue").replace(/ß/g,"ss");}
function formCard(f){return '<div class="ps-result"><div class="ps-big">'+esc(f[0])+' → '+esc(f[1])+'</div>'
 +'<div>معنی اصل کلمه: <b>'+esc(f[2])+'</b> · '+esc(f[3])+'</div>'
 +'<div class="ps-de">'+esc(f[4])+'</div><div>'+esc(f[5])+'</div>'
 +'<div class="ps-row"><button class="ps-btn" type="button" data-ps-say="'+esc(f[4])+'">شنیدن مثال</button></div></div>';}

/* ===== ۳۸: کارت واژه در محل کار ===== */
var WORDS=[
["der","Zug","die Züge","قطار","auf den Zug warten — منتظر قطار ماندن","Der Zug kommt um acht Uhr an.","قطار ساعت هشت می‌رسد.","نگو «mit Zug»؛ با وسیلهٔ نقلیه mit dem Zug درست است."],
["die","Fahrkarte","die Fahrkarten","بلیت","eine Fahrkarte für Berlin — بلیت برای برلین","Ihre Fahrkarte, bitte.","بلیت‌تان، لطفاً.","Fahrkarte با Ticket فرق دارد؛ در قطار هر دو فهمیده می‌شود ولی Fahrkarte رسمی‌تر است."],
["der","Bahnsteig","die Bahnsteige","سکو","am Bahnsteig warten — روی سکو منتظر ماندن","Der Zug hält an Bahnsteig drei.","قطار در سکوی سه توقف می‌کند.","با Gleis قاطی نکن: Gleis خط ریل است، Bahnsteig سکوی مسافر."],
["die","Verspätung","die Verspätungen","تأخیر","Verspätung haben — تأخیر داشتن","Wir haben zehn Minuten Verspätung.","ده دقیقه تأخیر داریم.","فعلش haben است، نه sein: «Der Zug hat Verspätung.»"],
["der","Fahrgast","die Fahrgäste","مسافر","sich um die Fahrgäste kümmern — به مسافرها رسیدگی کردن","Die Fahrgäste steigen hier aus.","مسافرها اینجا پیاده می‌شوند.","جمعش اوملات دارد: Fahrgäste، نه Fahrgasten."],
["die","Schicht","die Schichten","شیفت","in der Nachtschicht arbeiten — در شیفت شب کار کردن","Meine Schicht beginnt um sechs.","شیفتم ساعت شش شروع می‌شود.","«شیفت دارم» یعنی Ich habe Schicht، نه Ich bin Schicht."],
["der","Dienstplan","die Dienstpläne","برنامهٔ شیفت","im Dienstplan stehen — در برنامه بودن","Der neue Dienstplan hängt im Büro.","برنامهٔ شیفت تازه در دفتر است.","جمعش Dienstpläne است، با اوملات."],
["die","Übergabe","die Übergaben","تحویل شیفت","die Übergabe machen — تحویل شیفت دادن","Die Übergabe dauert zehn Minuten.","تحویل شیفت ده دقیقه طول می‌کشد.","از übergeben می‌آید؛ با «دادن» فارسی یکی نیست، اسم است."],
["der","Kollege","die Kollegen","همکار","mit dem Kollegen sprechen — با همکار حرف زدن","Mein Kollege hilft mir heute.","همکارم امروز کمکم می‌کند.","در حالت مفعولی هم Kollegen می‌شود: Ich sehe den Kollegen."],
["die","Besprechung","die Besprechungen","جلسه","an einer Besprechung teilnehmen — در جلسه شرکت کردن","Die Besprechung ist um zehn Uhr.","جلسه ساعت ده است.","حرف اضافه‌اش an + Dativ است، نه in."],
["das","Formular","die Formulare","فرم","ein Formular ausfüllen — فرم پر کردن","Bitte füllen Sie das Formular aus.","لطفاً فرم را پر کنید.","ausfüllen جداشدنی است: Ich fülle das Formular aus."],
["der","Termin","die Termine","قرار / وقت","einen Termin vereinbaren — قرار گذاشتن","Ich habe morgen einen Termin beim Arzt.","فردا وقت دکتر دارم.","«قرار دارم» با haben گفته می‌شود، نه machen."],
["die","Rechnung","die Rechnungen","صورت‌حساب","eine Rechnung bezahlen — صورت‌حساب پرداخت کردن","Die Rechnung ist noch nicht bezahlt.","صورت‌حساب هنوز پرداخت نشده است.","با Rechnung یعنی «حساب کردن» قاطی نکن؛ آن rechnen است."],
["das","Gleis","die Gleise","خط ریل","auf Gleis zwei — روی خط دو","Der Zug fährt von Gleis zwei ab.","قطار از خط دو حرکت می‌کند.","برای شمارهٔ خط auf Gleis می‌گوییم، نه in Gleis."]];
function artOf(w){return w[0];}
function wordCard(w,i){return '<div class="ps-word"><div><span class="ps-art '+w[0]+'">'+w[0]+'</span> '
 +'<span class="ps-big" style="display:inline">'+esc(w[1])+'</span></div>'
 +'<div>جمع: <span class="ps-de" style="display:inline">'+esc(w[2])+'</span> · معنی: <b>'+esc(w[3])+'</b></div>'
 +'<div>همراه همیشگی: <span class="ps-de" style="display:inline">'+esc(w[4].split(" — ")[0])+'</span> — '+esc(w[4].split(" — ")[1]||"")+'</div>'
 +'<div class="ps-de">'+esc(w[5])+'</div><div>'+esc(w[6])+'</div>'
 +'<div class="ps-result" style="margin:8px 0">اشتباه رایج فارسی‌زبان: '+esc(w[7])+'</div>'
 +'<div class="ps-row"><button class="ps-btn" type="button" data-ps-say="'+esc(w[0]+" "+w[1]+". "+w[5])+'">شنیدن</button>'
 +'<button class="ps-btn amber" type="button" data-ps-saveword="'+i+'">ذخیره در دفترچه</button></div></div>';}

/* ===== ۴۱: اعلان‌های بلندگوی ایستگاه ===== */
var ANNOUNCE=[
["Achtung am Bahnsteig drei: Der Zug nach Berlin fährt in fünf Minuten ab.","توجه در سکوی سه: قطار برلین پنج دقیقه دیگر حرکت می‌کند."],
["Sehr geehrte Fahrgäste, wir haben zehn Minuten Verspätung. Entschuldigung.","مسافران گرامی، ده دقیقه تأخیر داریم. ببخشید."],
["Der nächste Halt ist der Hauptbahnhof. Bitte steigen Sie rechts aus.","توقف بعدی ایستگاه مرکزی است. لطفاً از سمت راست پیاده شوید."],
["Bitte halten Sie Ihre Fahrkarte bereit. Wir kontrollieren gleich.","لطفاً بلیت‌تان را آماده نگه دارید. الان کنترل می‌کنیم."],
["Wegen Bauarbeiten fährt der Zug heute von Gleis fünf ab.","به‌خاطر تعمیرات، قطار امروز از خط پنج حرکت می‌کند."],
["Liebe Fahrgäste, der Speisewagen befindet sich in der Mitte des Zuges.","مسافران عزیز، واگن رستوران وسط قطار است."],
["Bitte lassen Sie Ihr Gepäck nicht unbeaufsichtigt stehen.","لطفاً چمدان‌تان را بدون مراقب رها نکنید."],
["Wir erreichen unser Ziel in etwa zwanzig Minuten. Vielen Dank für Ihre Geduld.","حدود بیست دقیقه دیگر به مقصد می‌رسیم. از صبرتان ممنونیم."]];

/* ===== ۴۲: چرا این‌طور شد؟ ===== */
var WHY=[
["چرا فعل همیشه دوم است؟","در جملهٔ خبری آلمانی فعل صرف‌شده جای دوم را می‌گیرد، هرچه اول جمله بیاید. اگر زمان را اول بگویی، فاعل بعد از فعل می‌آید.","Heute beginnt meine Schicht um sechs.","امروز شیفتم ساعت شش شروع می‌شود. (Heute اول، beginnt دوم، meine Schicht سوم)"],
["چرا با weil فعل می‌رود آخر؟","weil جملهٔ فرعی می‌سازد و در جملهٔ فرعی فعل صرف‌شده آخر جمله می‌نشیند. این با فارسی فرق دارد؛ آنجا فعل را وسط می‌گذاریم.","Ich bleibe länger, weil der Zug Verspätung hat.","بیشتر می‌مانم، چون قطار تأخیر دارد. (hat آخر جمله)"],
["آرتیکل را چطور حدس بزنم؟","قانون قطعی نیست، ولی پسوند کمک می‌کند: -ung و -heit و -keit تقریباً همیشه die، -chen و -lein همیشه das، و بیشتر اسم‌های شغلی مردانه der. هر اسم تازه را با آرتیکلش یاد بگیر، نه تنها.","die Verspätung, die Übergabe, das Formular","تأخیر، تحویل شیفت، فرم"],
["حالت مفعولی (Akkusativ) کی می‌آید؟","وقتی کسی یا چیزی مستقیم اثر فعل را می‌گیرد. فقط der عوض می‌شود و می‌شود den؛ die و das همان می‌مانند.","Ich sehe den Kollegen am Bahnsteig.","همکار را روی سکو می‌بینم. (der Kollege → den Kollegen)"],
["حرف اضافهٔ ثابت یعنی چه؟","بعضی فعل‌ها همیشه با یک حرف اضافهٔ خاص می‌آیند و آن را باید با خود فعل حفظ کنی، مثل warten auf (منتظر چیزی) و sich kümmern um (رسیدگی به). ترجمهٔ کلمه‌به‌کلمه از فارسی اینجا گمراه می‌کند.","Wir warten auf den nächsten Zug.","منتظر قطار بعدی هستیم."],
["گذشتهٔ نقلی (Perfekt) چطور ساخته می‌شود؟","با haben یا sein + اسم مفعول آخر جمله. فعل‌های حرکتی و تغییر حالت با sein می‌آیند، بقیه بیشتر با haben.","Der Zug ist schon abgefahren. Ich habe die Übergabe gemacht.","قطار حرکت کرده است. تحویل شیفت را انجام داده‌ام."],
["فعل جداشدنی چه بلایی سر جمله می‌آورد؟","پیشوند فعل جدا می‌شود و می‌رود آخر جمله. در گذشتهٔ نقلی ge وسط پیشوند و ریشه می‌نشیند: ausfüllen → ausgefüllt.","Ich fülle das Formular aus.","فرم را پر می‌کنم. (aus آخر جمله)"],
["kein یا nicht؟","kein اسم نکره را منفی می‌کند (یک بلیت ندارم)، nicht فعل یا صفت یا اسم معرفه را. اگر اسم با ein می‌آمد، منفی‌اش kein است.","Ich habe keine Fahrkarte. Der Zug fährt heute nicht.","بلیت ندارم. قطار امروز حرکت نمی‌کند."],
["zu یا nach یا in؟","به شهر و کشور بدون آرتیکل: nach Berlin. به آدم یا جای مشخص با آرتیکل: zum Arzt, zur Arbeit. داخل یک فضا: in den Zug steigen.","Ich fahre nach Berlin und gehe dann zur Arbeit.","به برلین می‌روم و بعد سر کار می‌روم."],
["ترتیب صفت قبل از اسم","صفت قبل از اسم می‌آید و پایانش از آرتیکل و حالت اثر می‌گیرد. در ساده‌ترین حالت بعد از der/die/das پایان -e می‌گیرد.","Der neue Dienstplan hängt im Büro.","برنامهٔ شیفت تازه در دفتر است."]];
'''
BLOCK += r'''
/* ===== ۴۰: هشت واحد موجود مسیر ===== */
var UNITS=[["a1-1","A1","بقا و معرفی"],["a1-2","A1","بلیت، صندلی و مسیر"],
["a2-1","A2","کار روزمره و قرار"],["a2-2","A2","گذشته و توضیح مشکل"],
["b1-1","B1","استقلال و نظر دادن"],["b1-2","B1","ایمیل رسمی و محیط کار"],
["b2-1","B2","کار حرفه‌ای و بحث"],["b2-2","B2","آمادگی آزمون و تثبیت"]];

/* ===== ۴۳: شیفت تمرینی ===== */
var SCENES=[
{title:"صحنهٔ مسافر: صندلی گمشده",steps:[
["مسافر می‌گوید: «Entschuldigung, wo ist Wagen fünf?» چه جواب می‌دهی؟",
[["Wagen fünf ist hinten, nach dem Speisewagen.","درست و روشن؛ جای واگن را نسبت به واگن رستوران گفتی.",1],
["Ich weiß nicht.","صادقانه است، ولی مسافر را معطل می‌کند؛ دست‌کم جهت را بگو.",0],
["Warum fragen Sie mich?","بی‌ادبانه است؛ در شیفت واقعی این جواب دردسر می‌سازد.",0]]],
["مسافر: «Mein Sitz ist besetzt.» (صندلی‌ام اشغال شده) قدم بعدی؟",
[["Zeigen Sie mir bitte Ihre Reservierung.","آرام و حرفه‌ای؛ اول رزرو را بررسی می‌کنی.",1],
["Das ist nicht mein Problem.","مشکل مسافر در قطار، کار توست؛ این جمله اعتماد را خراب می‌کند.",0],
["Setzen Sie sich einfach woanders hin.","شاید راه‌حل باشد، ولی اول باید رزرو بررسی شود.",0]]],
["روی صندلی مردی نشسته و می‌گوید رزرو ندارد. چه می‌گویی؟",
[["Entschuldigung, dieser Platz ist reserviert. Ich zeige Ihnen einen freien Sitz.","مؤدبانه و همراه راه‌حل؛ بهترین ترکیب در شیفت.",1],
["Stehen Sie sofort auf!","دستوری و تند است؛ مسافر جلوی بقیه خجالت می‌کشد.",0],
["Bleiben Sie sitzen, ist egal.","حق مسافرِ رزروکرده نادیده گرفته می‌شود.",0]]],
["مسافر از تو تشکر می‌کند. پایان خوب؟",
[["Gern geschehen. Gute Fahrt!","کوتاه، گرم و حرفه‌ای.",1],
["Ja, ja.","بی‌حوصله به نظر می‌رسد.",0],
["Das kostet extra.","شوخی خطرناکی است؛ ممکن است جدی گرفته شود.",0]]]],
need:["Entschuldigung, wo ist Wagen fünf? — ببخشید، واگن پنج کجاست؟","Zeigen Sie mir bitte Ihre Reservierung. — لطفاً رزروتان را نشانم بدهید.","Dieser Platz ist reserviert. — این صندلی رزرو شده است.","Ich zeige Ihnen einen freien Sitz. — یک صندلی خالی نشانتان می‌دهم.","Gern geschehen. Gute Fahrt! — خواهش می‌کنم. سفر خوبی داشته باشید!"]},
{title:"صحنهٔ همکار: تحویل شیفت",steps:[
["همکارت می‌رسد و می‌پرسد: «War alles ruhig?» چه گزارش می‌دهی؟",
[["Fast. Wagen drei hatte ein Problem mit der Tür.","کوتاه و دقیق؛ هم آرامش را گفتی هم مشکل را.",1],
["Ja.","خیلی کلی است؛ همکار نمی‌داند چه چیزی را زیر نظر بگیرد.",0],
["Keine Ahnung, ich war müde.","تحویل شیفت جای حدس نیست؛ باید بدانی چه گذشته.",0]]],
["مشکل درِ واگن سه هنوز کامل حل نشده. چطور می‌گویی؟",
[["Die Tür klemmt manchmal. Bitte beobachte sie bei jedem Halt.","مشکل + کار مشخص برای همکار؛ تحویل کامل یعنی همین.",1],
["Die Tür ist kaputt, viel Glück.","بدون جزئیات و بدون راه‌حل، همکار را تنها می‌گذاری.",0],
["Alles ist perfekt.","پنهان‌کردن مشکل در تحویل شیفت خطرناک است.",0]]],
["همکار می‌پرسد مسافر خاصی هست که باید بداند؟",
[["Ja, in Wagen zwei sitzt eine Dame mit Rollstuhl. Sie steigt in Leipzig aus.","اطلاعات لازم برای ادامهٔ سفر، دقیق و به‌موقع.",1],
["Nein, niemand.","اگر مسافری نیاز ویژه دارد و نگویی، در مقصد غافلگیر می‌شوید.",0],
["Frag die Fahrgäste selbst.","همکار تازه آمده؛ این اطلاعات دست توست.",0]]],
["پایان تحویل شیفت؟",
[["Ich habe alles ins Heft geschrieben. Ruhige Schicht dir!","نوشته + آرزوی خوب؛ تحویل تمیز.",1],
["Tschüss, ich renne.","عجله بدون ثبت، بعداً سؤال پیش می‌آورد.",0],
["Ruf mich an, wenn etwas ist. Oder auch nicht.","نیمه‌کاره است؛ یا در دسترس باش یا نباش، روشن بگو.",0]]]],
need:["War alles ruhig? — همه‌چیز آرام بود؟","Die Tür klemmt manchmal. — در گاهی گیر می‌کند.","Bitte beobachte sie bei jedem Halt. — لطفاً در هر توقف زیر نظرش بگیر.","Sie steigt in Leipzig aus. — او در لایپزیگ پیاده می‌شود.","Ich habe alles ins Heft geschrieben. — همه‌چیز را در دفتر نوشته‌ام."]},
{title:"صحنهٔ اداره: مرخصی و فرم",steps:[
["در دفتر منابع انسانی هستی و مرخصی می‌خواهی. شروع درست؟",
[["Guten Tag, ich möchte gern Urlaub beantragen.","رسمی و روشن؛ beantragen فعل درست درخواست اداری است.",1],
["Ich will Urlaub. Jetzt.","مستقیم و تند؛ در اداره لحن رسمی لازم است.",0],
["Urlaub?","یک کلمه برای اداره کافی نیست.",0]]],
["کارمند فرم می‌دهد: «Füllen Sie bitte dieses Formular aus.» یک خانه را نمی‌فهمی.",
[["Entschuldigung, was bedeutet dieses Feld?","پرسیدن بهتر از حدس‌زدن در فرم رسمی است.",1],
["Ich lasse es leer.","خانهٔ خالی یعنی درخواست برمی‌گردد.",0],
["Ich schreibe irgendetwas.","اطلاعات غلط در فرم اداری دردسرساز است.",0]]],
["کارمند می‌پرسد: «Von wann bis wann?» جواب کامل؟",
[["Vom dritten bis zum siebzehnten August.","تاریخ کامل با von … bis …؛ دقیق و اداری.",1],
["Im August.","ماه را گفتی ولی روزها مهم‌اند.",0],
["Zwei Wochen.","مدت را گفتی، ولی اداره تاریخ دقیق می‌خواهد.",0]]],
["پایان گفت‌وگو در اداره؟",
[["Vielen Dank. Wann bekomme ich eine Antwort?","تشکر + پرسش روشن دربارهٔ قدم بعدی.",1],
["Okay.","نه تشکر، نه قدم بعدی؛ گفت‌وگو نیمه‌تمام می‌ماند.",0],
["Ich komme morgen wieder und frage noch einmal.","فشار آوردن لازم نیست؛ اول بپرس جواب کی می‌آید.",0]]]],
need:["Ich möchte gern Urlaub beantragen. — می‌خواهم درخواست مرخصی بدهم.","Was bedeutet dieses Feld? — این خانه یعنی چه؟","Vom dritten bis zum siebzehnten August. — از سوم تا هفدهم اوت.","Wann bekomme ich eine Antwort? — کی جواب می‌گیرم؟","Vielen Dank für Ihre Hilfe. — از کمکتان ممنونم."]}];

/* ===== ۴۴: سنجش مسیر (اصل، A1 تا B1) ===== */
var QUIZ=[
["«من در شیفت شب کار می‌کنم» کدام است؟",["Ich arbeite in der Nachtschicht.","Ich arbeite in die Nachtschicht.","Ich bin arbeite Nachtschicht."],0,"حرف اضافه","in der + Dativ برای «در شیفت»"],
["گذشتهٔ gehen در جملهٔ «دیروز به خانه رفتم»؟",["Ich gehe gestern nach Hause.","Ich ging gestern nach Hause.","Ich gegangen gestern nach Hause."],1,"گذشته","ging گذشتهٔ سادهٔ gehen است"],
["آرتیکل درست Verspätung؟",["der Verspätung","das Verspätung","die Verspätung"],2,"آرتیکل","پسوند -ung تقریباً همیشه die است"],
["«منتظر قطار هستیم»؟",["Wir warten den Zug.","Wir warten auf den Zug.","Wir warten für den Zug."],1,"حرف اضافهٔ ثابت","warten auf + Akkusativ"],
["جملهٔ درست با weil؟",["Ich bleibe, weil der Zug hat Verspätung.","Ich bleibe, weil hat der Zug Verspätung.","Ich bleibe, weil der Zug Verspätung hat."],2,"جای فعل","در جملهٔ weil فعل آخر می‌آید"],
["«فرم را پر می‌کنم»؟",["Ich fülle das Formular aus.","Ich ausfülle das Formular.","Ich fülle aus das Formular."],0,"فعل جداشدنی","aus آخر جمله می‌نشیند"],
["جمع der Fahrgast؟",["die Fahrgasten","die Fahrgäste","die Fahrgasts"],1,"جمع","Fahrgäste با اوملات"],
["«بلیت ندارم»؟",["Ich habe nicht Fahrkarte.","Ich habe keine Fahrkarte.","Ich habe kein Fahrkarte."],1,"kein/nicht","اسم نکره با kein منفی می‌شود و Fahrkarte مؤنث است: keine"],
["«قطار حرکت کرده است»؟",["Der Zug hat abgefahren.","Der Zug ist abgefahren.","Der Zug ist abfahren."],1,"گذشتهٔ نقلی","فعل حرکتی با sein می‌آید"],
["مؤدبانه‌ترین درخواست؟",["Hilf mir sofort!","Könnten Sie mir bitte helfen?","Helfen Sie mir jetzt!"],1,"لحن مؤدبانه","Könnten Sie … bitte نرم‌ترین فرم است"]];
'''
BLOCK += r'''
/* ===== اسکلت بخش‌ها ===== */
var SECTIONS=[["ps37","ریشهٔ کلمه"],["ps38","کارت واژه"],["ps39","بلیت روزانه"],
["ps40","نقشهٔ خط"],["ps41","بلندگو"],["ps42","چرا این‌طور شد؟"],["ps43","شیفت تمرینی"],
["ps44","سنجش مسیر"],["ps45","دفترچهٔ جیبی"],["ps46","دسترسی"],["ps48","بستهٔ آفلاین"]];
function card(id,tag,title,mini,inner){return '<section class="ps-card" id="'+id+'"><span class="ps-tag">'+tag+'</span><h3>'+title+'</h3><p class="ps-mini">'+mini+'</p>'+inner+'</section>';}
function build(){
 $("psNav").innerHTML=SECTIONS.map(function(x){return '<button type="button" data-ps-go="'+x[0]+'">'+x[1]+'</button>';}).join("");
 var h="";
 h+=card("ps37","مورد ۳۷","این کلمه از کجا اومد؟","شکل صرف‌شده‌ای را که در درس یا خبر دیدی بنویس؛ اصل کلمه، معنی و مثال شغلی‌اش را می‌بینی. جست‌وجو به بزرگی حرف حساس نیست و ue را به‌جای ü هم می‌فهمد.",
  '<div class="ps-row"><input class="ps-input" id="psFormQ" type="search" dir="ltr" placeholder="ging, Häuser, Haeuser …" aria-label="جست‌وجوی شکل صرف‌شده"><button class="ps-btn amber" type="button" id="psFormBtn">پیدا کن</button></div>'
  +'<div class="ps-chips" id="psFormChips"></div><div id="psFormOut"></div>');
 h+=card("ps38","مورد ۳۸","کارت واژه در محل کار","هر واژه با آرتیکل رنگی (der آبی، die صورتی، das سبز)، جمع، همراه همیشگی، جملهٔ شیفت و اشتباه رایج فارسی‌زبان. با یک ضربه در دفترچهٔ جیبی ذخیره‌اش کن.",
  '<div id="psWords"></div>');
 h+=card("ps39","مورد ۳۹","بلیت مسیر روزانه","هر روز تمرین، بلیت همان روز مهر می‌خورد و خط هفته کامل‌تر می‌شود. روز جاافتاده جریمه ندارد؛ با یک مرور جبرانی کوتاه ترمیمش کن.",
  '<div id="psTicket"></div>');
 h+=card("ps40","مورد ۴۰","نقشهٔ خط شغلی","هشت واحد مسیر A1 تا B2 مثل ایستگاه‌های یک خط. پیشرفت از نقشهٔ راه خود اپ خوانده می‌شود و کیلومترها نمایشی‌اند تا مسیر را ببینی.",
  '<div id="psMap"></div>');
 h+=card("ps41","مورد ۴۱","تمرین بلندگوی ایستگاه","اعلان واقعی محل کار را گوش بده، با صدای خودت ضبط کن و کنار هم مقایسه کن. اینجا نمرهٔ ساختگی نمی‌دهیم؛ خودت با چک‌لیست صادقانه قضاوت می‌کنی.",
  '<div id="psSpeaker"></div>');
 h+=card("ps42","مورد ۴۲","چرا این‌طور شد؟","توضیح کوتاه فارسی ساده برای گیرهای رایج، با مثال شغلی. روی هر کارت بزن تا باز شود.",
  '<div id="psWhy"></div>');
 h+=card("ps43","مورد ۴۳","شیفت تمرینی","سه صحنهٔ کوتاه شاخه‌ای: مسافر، همکار و اداره. در هر قدم بهترین جواب را انتخاب کن؛ پایان هر صحنه جمله‌هایی را می‌بینی که در شیفت واقعی لازم داری.",
  '<div id="psScenes"></div>');
 h+=card("ps44","مورد ۴۴","سنجش مسیر","ده سؤال آمیخته از A1 تا B1 برای دیدن سطح واقعی و انتخاب مرور بعدی. این سنجش داخلی اپ است و گواهی رسمی نیست.",
  '<div id="psQuiz"></div>');
 h+=card("ps45","مورد ۴۵","دفترچهٔ جیبی شیفت","واژه‌های خودت را اینجا جمع کن: از کارت واژه ذخیره کن یا دستی اضافه کن، برچسب موقعیت بزن و فلش‌کارتی مرور کن.",
  '<div id="psNotebook"></div>');
 h+=card("ps46","مورد ۴۶ و ۴۷","دسترسی و افزونه‌ها","پرداخت داخلی وب به‌زودی؛ دسترسی ۳۰ یا ۹۰ روزه، بدون تمدید خودکار؛ افزونهٔ آمادگی آزمون و مسیر عمیق. بخش همیشه‌رایگان صریح می‌ماند و پیشرفت و مرور هیچ‌وقت قفل نمی‌شود.",
  '<div class="ps-result">هنوز دکمهٔ خریدی در کار نیست؛ وقتی پرداخت داخلی آماده شد، همین‌جا با شرایط روشن اعلام می‌شود. تا آن روز هیچ وعدهٔ پولی نمی‌دهیم.</div>');
 h+=card("ps48","مورد ۴۸","بستهٔ آفلاین مسیر شغلی","واژه و جملهٔ مسیرت را به‌صورت فایل متنی دانلود کن تا بدون اینترنت هم مرور کنی. نسخهٔ کامل آفلاین (با صدا و همهٔ مسیرها) تدریجی ساخته می‌شود؛ این بستهٔ متنی قدم اول آن است.",
  '<div class="ps-row"><select class="ps-input" id="psOfflineSel" aria-label="انتخاب مسیر بسته آفلاین" style="flex:1 1 170px">'
  +'<option value="rail">مسیر قطار و شیفت</option><option value="office">مسیر اداره و قرار</option><option value="all">همهٔ واژه و اعلان‌های این بخش</option></select>'
  +'<button class="ps-btn teal" type="button" id="psOfflineBtn">دانلود بسته (txt)</button></div><div id="psOfflineOut"></div>');
 $("psBody").innerHTML=h;
 renderForms();renderWords();renderTicket();renderMap();renderSpeaker();renderWhy();renderScenes();renderQuiz();renderNotebook();
}
/* ۳۷ */
function renderForms(){
 var chips=["ging","Häuser","musste","Fahrgäste","öffnete","war"];
 $("psFormChips").innerHTML=chips.map(function(c){return '<button class="ps-chip" type="button" data-ps-form="'+esc(c)+'">'+esc(c)+'</button>';}).join("");
 function search(q){
  q=norm(q);var out=$("psFormOut");
  if(!q){out.innerHTML='<p class="ps-mini">یک شکل صرف‌شده بنویس یا از نمونه‌ها انتخاب کن. نمایهٔ ما '+fa(FORMS.length)+' شکل دارد.</p>';return;}
  var hits=FORMS.filter(function(f){return norm(f[0])===q||norm(f[1].replace(/^(der|die|das) /,""))===q;});
  if(!hits.length)hits=FORMS.filter(function(f){return norm(f[0]).indexOf(q)===0;}).slice(0,4);
  out.innerHTML=hits.length?hits.map(formCard).join("")
   :'<div class="ps-result">«'+esc(q)+'» در نمایهٔ ما نیست. شکل را همان‌طور که در متن دیدی بنویس؛ نمایه تدریجی بزرگ‌تر می‌شود.</div>';
 }
 $("psFormBtn").onclick=function(){search($("psFormQ").value);};
 $("psFormQ").addEventListener("keydown",function(e){if(e.key==="Enter")search(this.value);});
 $("psFormChips").addEventListener("click",function(e){var b=e.target.closest("[data-ps-form]");if(!b)return;$("psFormQ").value=b.getAttribute("data-ps-form");search(b.getAttribute("data-ps-form"));});
 search("");
}
/* ۳۸ */
function renderWords(){$("psWords").innerHTML=WORDS.map(wordCard).join("");}
/* ۳۹ */
var WEEK_FA=["یکشنبه","دوشنبه","سه‌شنبه","چهارشنبه","پنجشنبه","جمعه","شنبه"];
function autoStamp(){
 var p=progress(),today=dayKey(new Date());
 if((p.dailyDoneDay===today||p.lastPlayDay===today)&&!S.stamps[today]){S.stamps[today]="auto";save();return true;}
 return false;}
function renderTicket(){
 autoStamp();
 var today=new Date(),days=[],missed=null;
 for(var i=6;i>=0;i--){var d=new Date(today);d.setDate(today.getDate()-i);days.push(d);}
 var rail=days.map(function(d){
  var k=dayKey(d),st=S.stamps[k],isToday=k===dayKey(today);
  if(!st&&!isToday)missed=k;
  return '<div class="ps-day'+(st?(st==="repair"?" repaired":" stamped"):"")+(isToday?" today":"")+'">'
   +'<div class="ps-dot">'+(st?"✓":fa(d.getDate()))+'</div><div>'+WEEK_FA[d.getDay()]+'</div>'
   +'<div>'+(st?(st==="repair"?"ترمیم شد":st==="auto"?"مهر خودکار":"مهر خورد"):isToday?"امروز":"جا افتاد")+'</div></div>';}).join("");
 var todayK=dayKey(today),done=!!S.stamps[todayK];
 $("psTicket").innerHTML='<div class="ps-rail">'+rail+'</div>'
  +(done?'<p class="ps-mini">بلیت امروز مهر خورده است. فردا دوباره روی همین خط می‌بینمت.</p>'
        :'<p class="ps-mini">اگر امروز در اپ تمرین کنی، مهر خودکار می‌خورد. تمرین بیرون اپ کردی؟ خودت مهر بزن.</p>'
         +'<div class="ps-row"><button class="ps-btn amber" type="button" id="psStampToday">امروز تمرین کردم</button></div>')
  +(missed?'<div class="ps-result">یک روز این هفته جا افتاده است. با مرور جبرانی پنج‌واژه‌ای ترمیمش کن؛ جریمه‌ای در کار نیست.'
     +'<div class="ps-row"><button class="ps-btn teal" type="button" id="psRepairBtn">شروع مرور جبرانی</button></div><div id="psRepairBox"></div></div>'
    :'<p class="ps-mini">این هفته روز جاافتاده‌ای نداری؛ خطت کامل است.</p>');
 var b=$("psStampToday");if(b)b.onclick=function(){S.stamps[todayK]="manual";save();renderTicket();};
 var r=$("psRepairBtn");if(r)r.onclick=function(){startRepair(missed);};
}
function startRepair(missedKey){
 var seed=missedKey.split("-").join("").split("").reduce(function(a,c){return a+ +c;},0);
 var picks=[];for(var i=0;i<5;i++)picks.push(WORDS[(seed+i*3)%WORDS.length]);
 var idx=0,box=$("psRepairBox");
 function show(){
  if(idx>=picks.length){box.innerHTML='<p><b>مرور جبرانی تمام شد.</b> مهر ترمیم روی روز جاافتاده خورد.</p>'
   +'<div class="ps-row"><button class="ps-btn amber" type="button" id="psRepairDone">ثبت مهر ترمیم</button></div>';
   $("psRepairDone").onclick=function(){S.stamps[missedKey]="repair";save();renderTicket();};return;}
  var w=picks[idx];
  box.innerHTML='<p class="ps-mini">واژهٔ '+fa(idx+1)+' از '+fa(5)+' — روی کارت بزن تا معنی را ببینی.</p>'
   +'<div class="ps-flip" id="psRepairFlip" role="button" tabindex="0"><span class="ps-big">'+w[0]+" "+esc(w[1])+'</span><span class="ps-mini">برای دیدن معنی بزن</span></div>'
   +'<div class="ps-row"><button class="ps-btn" type="button" id="psRepairNext" disabled>واژهٔ بعدی</button></div>';
  $("psRepairFlip").onclick=function(){this.innerHTML='<span class="ps-big">'+w[0]+" "+esc(w[1])+'</span><b>'+esc(w[3])+'</b><span class="ps-de">'+esc(w[5])+'</span>';$("psRepairNext").disabled=false;};
  $("psRepairNext").onclick=function(){idx++;show();};
 }
 show();
}
/* ۴۰ */
function renderMap(){
 var p=progress(),units=(p.roadmap&&p.roadmap.units)||{};
 var passed=UNITS.filter(function(u){return units[u[0]]&&units[u[0]].passed;}).length;
 var nowIdx=UNITS.findIndex(function(u){return !(units[u[0]]&&units[u[0]].passed);});
 var km=passed*40,total=UNITS.length*40;
 $("psMap").innerHTML='<p class="ps-mini">پیموده‌شده: <b>'+fa(km)+' کیلومتر نمایشی</b> از '+fa(total)+' کیلومتر · '+fa(passed)+' ایستگاه از '+fa(UNITS.length)+' تمام شده است.</p>'
  +'<div class="ps-line">'+UNITS.map(function(u,i){
    var st=units[u[0]]||{},done=!!st.passed,now=i===nowIdx;
    return '<div class="ps-stop'+(done?" done":now?" now":"")+'"><b>'+esc(u[2])+' <span dir="ltr">'+u[1]+'</span> · واحد '+fa(i+1)+'</b>'
     +'<span>'+(done?"تمام شد ✓"+(st.best?" · بهترین نمره "+fa(st.best)+"٪":""):now?"ایستگاه فعلی تو":"ایستگاه بعدی در مسیر")
     +' · کیلومتر '+fa((i+1)*40)+'</span></div>';}).join("")+'</div>'
  +'<p class="ps-mini">برای حرکت در خط، از نقشهٔ راه اصلی اپ استفاده کن؛ اینجا فقط جای خودت را روی خط می‌بینی.</p>';
}
'''
BLOCK += r'''
/* ۴۱ */
var rec={mr:null,chunks:[],url:null,idx:0};
function renderSpeaker(){
 var a=ANNOUNCE[rec.idx];
 $("psSpeaker").innerHTML='<p class="ps-mini">اعلان '+fa(rec.idx+1)+' از '+fa(ANNOUNCE.length)+'</p>'
  +'<div class="ps-result"><div class="ps-de" style="font-size:1.12rem">'+esc(a[0])+'</div><div>'+esc(a[1])+'</div></div>'
  +'<div class="ps-row"><button class="ps-btn" type="button" id="psSpkListen">گوش بده</button>'
  +'<button class="ps-btn amber" type="button" id="psSpkRec">ضبط صدای من</button>'
  +'<button class="ps-btn" type="button" id="psSpkNext">اعلان بعدی</button></div>'
  +'<div id="psSpkOut"></div>'
  +'<div class="ps-result"><b>مقایسهٔ صادقانه با خودت:</b>'
  +'<label class="ps-check"><input type="checkbox"> همهٔ واژه‌ها را گفتم و چیزی جا نیفتاد.</label>'
  +'<label class="ps-check"><input type="checkbox"> مکث‌هایم شبیه اعلان اصلی بود، نه وسط کلمه.</label>'
  +'<label class="ps-check"><input type="checkbox"> پایان جمله‌ام مثل گوینده پایین آمد.</label>'
  +'<p class="ps-mini">این چک‌لیست جای نمرهٔ تلفظ را نمی‌گیرد؛ فقط کمکت می‌کند خودت تفاوت را بشنوی. ضبط فقط روی همین دستگاه می‌ماند و جایی فرستاده نمی‌شود.</p></div>';
 $("psSpkListen").onclick=function(){speak(a[0]);};
 $("psSpkNext").onclick=function(){rec.idx=(rec.idx+1)%ANNOUNCE.length;renderSpeaker();};
 $("psSpkRec").onclick=function(){toggleRec(this);};
}
function toggleRec(btn){
 var out=$("psSpkOut");
 if(rec.mr&&rec.mr.state==="recording"){rec.mr.stop();return;}
 if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia||typeof MediaRecorder==="undefined"){
  out.innerHTML='<div class="ps-result">میکروفون در این مرورگر در دسترس نیست. اعلان را گوش بده و بلند با گوینده تکرار کن؛ برای ضبط، اپ را در مرورگر تازه‌تر یا با اجازهٔ میکروفون باز کن.</div>';return;}
 navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
  rec.chunks=[];rec.mr=new MediaRecorder(stream);
  rec.mr.ondataavailable=function(e){if(e.data.size)rec.chunks.push(e.data);};
  rec.mr.onstop=function(){
   stream.getTracks().forEach(function(t){t.stop();});
   if(rec.url)URL.revokeObjectURL(rec.url);
   rec.url=URL.createObjectURL(new Blob(rec.chunks,{type:rec.mr.mimeType||"audio/webm"}));
   btn.textContent="دوباره ضبط کن";
   out.innerHTML='<p class="ps-mini">صدای توست؛ پخشش کن و با اعلان اصلی مقایسه کن:</p><audio class="ps-audio" controls src="'+rec.url+'"></audio>';
  };
  rec.mr.start();btn.textContent="توقف ضبط";
  out.innerHTML='<p class="ps-mini">در حال ضبط… اعلان را بلند بخوان و بعد «توقف ضبط» را بزن.</p>';
 }).catch(function(){
  out.innerHTML='<div class="ps-result">اجازهٔ میکروفون داده نشد. اگر خواستی ضبط کنی، از تنظیمات مرورگر اجازهٔ میکروفون را برای این سایت روشن کن؛ بدون ضبط هم می‌توانی گوش بدهی و تکرار کنی.</div>';
 });
}
/* ۴۲ */
function renderWhy(){
 $("psWhy").innerHTML=WHY.map(function(w,i){
  return '<button class="ps-acc" type="button" data-ps-why="'+i+'" aria-expanded="false">'+esc(w[0])+'</button>'
   +'<div class="ps-acc-body" id="psWhy'+i+'"><p>'+esc(w[1])+'</p>'
   +'<div class="ps-result"><div class="ps-de">'+esc(w[2])+'</div><div>'+esc(w[3])+'</div>'
   +'<div class="ps-row"><button class="ps-btn" type="button" data-ps-say="'+esc(w[2])+'">شنیدن مثال</button></div></div></div>';}).join("");
 $("psWhy").addEventListener("click",function(e){
  var b=e.target.closest("[data-ps-why]");if(!b)return;
  var body=$("psWhy"+b.getAttribute("data-ps-why")),open=body.classList.toggle("open");
  b.setAttribute("aria-expanded",open?"true":"false");});
}
/* ۴۳ */
var sceneState={};
function renderScenes(){
 $("psScenes").innerHTML=SCENES.map(function(sc,si){
  return '<div class="ps-word"><b>'+esc(sc.title)+'</b><div id="psScene'+si+'"></div></div>';}).join("");
 SCENES.forEach(function(sc,si){sceneState[si]={step:0,good:0};drawScene(si);});
}
function drawScene(si){
 var sc=SCENES[si],st=sceneState[si],box=$("psScene"+si);if(!box)return;
 if(st.step>=sc.steps.length){
  box.innerHTML='<div class="ps-result"><b>صحنه تمام شد.</b> از '+fa(sc.steps.length)+' قدم، '+fa(st.good)+' جواب بهترین را انتخاب کردی.'
   +'<p><b>جمله‌هایی که در شیفت واقعی لازم داری:</b></p>'
   +sc.need.map(function(n){var p=n.split(" — ");return '<div><span class="ps-de" style="display:inline">'+esc(p[0])+'</span> — '+esc(p[1]||"")+'</div>';}).join("")
   +'<div class="ps-row"><button class="ps-btn" type="button" data-ps-scene-again="'+si+'">دوباره بازی کن</button></div></div>';
  box.querySelector("[data-ps-scene-again]").onclick=function(){sceneState[si]={step:0,good:0};drawScene(si);};
  return;}
 var step=sc.steps[st.step];
 box.innerHTML='<p class="ps-mini">قدم '+fa(st.step+1)+' از '+fa(sc.steps.length)+'</p><p>'+esc(step[0])+'</p>'
  +step[1].map(function(o,oi){return '<button class="ps-opt" type="button" data-ps-scene-opt="'+oi+'"><span class="ps-de" style="display:inline">'+esc(o[0])+'</span></button>';}).join("")
  +'<div id="psSceneFb'+si+'"></div>';
 box.querySelectorAll("[data-ps-scene-opt]").forEach(function(b){
  b.onclick=function(){
   var o=step[1][+b.getAttribute("data-ps-scene-opt")];
   if(o[2])st.good++;
   box.querySelectorAll("[data-ps-scene-opt]").forEach(function(x){x.disabled=true;});
   b.classList.add(o[2]?"right":"wrong");
   $("psSceneFb"+si).innerHTML='<div class="ps-result">'+esc(o[1])
    +'<div class="ps-row"><button class="ps-btn amber" type="button" id="psSceneNext'+si+'">قدم بعدی</button></div></div>';
   $("psSceneNext"+si).onclick=function(){st.step++;drawScene(si);};
  };});
}
/* ۴۴ */
var quizState=null;
function renderQuiz(){
 var last=S.lastCheck,remind="";
 if(last&&last.date){
  var days=Math.floor((Date.now()-new Date(last.date+"T12:00:00"))/86400000);
  remind='<p class="ps-mini">آخرین سنجش: '+fa(last.date)+' با نتیجهٔ '+fa(last.score)+' از '+fa(10)+'. '
   +(days>=14?"دو هفته گذشته است؛ وقت سنجش تازه است.":"سنجش بعدی حدود "+fa(14-days)+" روز دیگر پیشنهاد می‌شود.")+'</p>';
 }
 $("psQuiz").innerHTML=remind+'<div id="psQuizBox"><div class="ps-row"><button class="ps-btn amber" type="button" id="psQuizStart">شروع سنجش ۱۰ سؤالی</button></div></div>';
 $("psQuizStart").onclick=function(){quizState={i:0,score:0,weak:[]};drawQuiz();};
}
function drawQuiz(){
 var box=$("psQuizBox"),q=QUIZ[quizState.i];
 if(!q){
  var weak=quizState.weak.length?("مرور پیشنهادی: "+quizState.weak.join("، ")+" — کارت‌های «چرا این‌طور شد؟» همین‌جا کمکت می‌کنند.")
   :"نقطهٔ ضعف مشخصی دیده نشد؛ سطح بعدی مسیر را ادامه بده.";
  S.lastCheck={date:dayKey(new Date()),score:quizState.score};save();
  box.innerHTML='<div class="ps-result"><b>نتیجه: '+fa(quizState.score)+' از '+fa(QUIZ.length)+'</b><p>'+esc(weak)+'</p>'
   +'<p class="ps-mini">این نتیجه فقط برای انتخاب مرور بعدی است، نه گواهی رسمی. سنجش بعدی را حدود دو هفته دیگر بگیر تا پیشرفتت دیده شود.</p>'
   +'<div class="ps-row"><button class="ps-btn" type="button" id="psQuizAgain">دوباره</button></div></div>';
  $("psQuizAgain").onclick=function(){renderQuiz();};
  return;}
 box.innerHTML='<p class="ps-mini">سؤال '+fa(quizState.i+1)+' از '+fa(QUIZ.length)+' · '+esc(q[3])+'</p><p><b>'+esc(q[0])+'</b></p>'
  +q[1].map(function(o,oi){return '<button class="ps-opt" type="button" data-ps-qopt="'+oi+'"><span class="ps-de" style="display:inline">'+esc(o)+'</span></button>';}).join("")
  +'<div id="psQuizFb"></div>';
 box.querySelectorAll("[data-ps-qopt]").forEach(function(b){
  b.onclick=function(){
   var oi=+b.getAttribute("data-ps-qopt"),ok=oi===q[2];
   if(ok)quizState.score++;else if(quizState.weak.indexOf(q[3])<0)quizState.weak.push(q[3]);
   box.querySelectorAll("[data-ps-qopt]").forEach(function(x){x.disabled=true;});
   b.classList.add(ok?"right":"wrong");
   box.querySelector('[data-ps-qopt="'+q[2]+'"]').classList.add("right");
   $("psQuizFb").innerHTML='<div class="ps-result">'+(ok?"درست است. ":"نه؛ ")+esc(q[4])
    +'<div class="ps-row"><button class="ps-btn amber" type="button" id="psQuizNext">سؤال بعدی</button></div></div>';
   $("psQuizNext").onclick=function(){quizState.i++;drawQuiz();};
  };});
}
/* ۴۵ */
var TAGS=["تحویل شیفت","مسافر","اداره","عمومی"];
var flipIdx=0,flipOpen=false;
function renderNotebook(){
 var items=S.notebook;
 var list=items.length?items.map(function(n,i){
  return '<div class="ps-note-item"><div class="grow"><span class="ps-de" style="display:inline">'+esc(n.de)+'</span> — '+esc(n.fa)+'</div>'
   +'<select data-ps-note-tag="'+i+'" aria-label="برچسب موقعیت">'+TAGS.map(function(t){return '<option'+(n.tag===t?" selected":"")+'>'+t+'</option>';}).join("")+'</select>'
   +'<button class="ps-btn" type="button" data-ps-note-say="'+i+'">شنیدن</button>'
   +'<button class="ps-btn" type="button" data-ps-note-del="'+i+'">حذف</button></div>';}).join("")
  :'<p class="ps-mini">دفترچه هنوز خالی است. از کارت واژه ذخیره کن یا همین‌جا دستی اضافه کن.</p>';
 $("psNotebook").innerHTML=list
  +'<div class="ps-row"><input class="ps-input" id="psNoteDe" dir="ltr" placeholder="der Bahnsteig" aria-label="واژه آلمانی">'
  +'<input class="ps-input" id="psNoteFa" placeholder="معنی فارسی" aria-label="معنی فارسی">'
  +'<select class="ps-input" id="psNoteTag" style="flex:0 1 150px" aria-label="برچسب موقعیت">'+TAGS.map(function(t){return '<option>'+t+'</option>';}).join("")+'</select>'
  +'<button class="ps-btn amber" type="button" id="psNoteAdd">افزودن</button></div>'
  +(items.length?'<div id="psFlipBox"></div>':"");
 $("psNoteAdd").onclick=function(){
  var de=$("psNoteDe").value.trim(),fa2=$("psNoteFa").value.trim();
  if(!de||!fa2)return;
  S.notebook.push({de:de,fa:fa2,tag:$("psNoteTag").value});save();renderNotebook();};
 $("psNotebook").querySelectorAll("[data-ps-note-del]").forEach(function(b){
  b.onclick=function(){S.notebook.splice(+b.getAttribute("data-ps-note-del"),1);save();renderNotebook();};});
 $("psNotebook").querySelectorAll("[data-ps-note-tag]").forEach(function(sel){
  sel.onchange=function(){S.notebook[+sel.getAttribute("data-ps-note-tag")].tag=sel.value;save();};});
 $("psNotebook").querySelectorAll("[data-ps-note-say]").forEach(function(b){
  b.onclick=function(){speak(S.notebook[+b.getAttribute("data-ps-note-say")].de);};});
 if(items.length)drawFlip();
}
function drawFlip(){
 var box=$("psFlipBox");if(!box||!S.notebook.length)return;
 flipIdx=((flipIdx%S.notebook.length)+S.notebook.length)%S.notebook.length;
 var n=S.notebook[flipIdx];
 box.innerHTML='<p class="ps-mini">مرور فلش‌کارتی · کارت '+fa(flipIdx+1)+' از '+fa(S.notebook.length)+' · '+esc(n.tag)+'</p>'
  +'<div class="ps-flip" id="psFlip" role="button" tabindex="0"><span class="ps-big">'+esc(n.de)+'</span>'
  +(flipOpen?'<b>'+esc(n.fa)+'</b>':'<span class="ps-mini">برای دیدن معنی بزن</span>')+'</div>'
  +'<div class="ps-row"><button class="ps-btn" type="button" id="psFlipPrev">قبلی</button>'
  +'<button class="ps-btn" type="button" id="psFlipNext">بعدی</button></div>';
 $("psFlip").onclick=function(){flipOpen=!flipOpen;drawFlip();};
 $("psFlipPrev").onclick=function(){flipIdx--;flipOpen=false;drawFlip();};
 $("psFlipNext").onclick=function(){flipIdx++;flipOpen=false;drawFlip();};
}
'''
BLOCK += r'''
/* ۴۸ */
function offlineText(kind){
 var lines=["بستهٔ آفلاین مسیر شغلی — آلمانی برای کار","محتوای اصل اپ؛ برای مرور بدون اینترنت.",""];
 var words=kind==="office"?WORDS.filter(function(w){return ["Formular","Termin","Rechnung","Besprechung","Dienstplan","Kollege"].indexOf(w[1])>=0;}):WORDS;
 lines.push("== واژه‌های مسیر ==");
 words.forEach(function(w){lines.push(w[0]+" "+w[1]+" ("+w[2]+") — "+w[3]);lines.push("   "+w[5]+" — "+w[6]);});
 if(kind!=="office"){lines.push("","== اعلان‌های ایستگاه ==");
  ANNOUNCE.forEach(function(a){lines.push(a[0]);lines.push("   "+a[1]);});}
 lines.push("","== شکل‌های صرف‌شدهٔ پرکاربرد ==");
 FORMS.slice(0,30).forEach(function(f){lines.push(f[0]+" ← "+f[1]+" — "+f[2]);});
 if(S.notebook.length){lines.push("","== دفترچهٔ جیبی من ==");
  S.notebook.forEach(function(n){lines.push(n.de+" — "+n.fa+" ["+n.tag+"]");});}
 lines.push("","نسخهٔ کامل آفلاین تدریجی ساخته می‌شود؛ این فایل قدم اول است.");
 return lines.join("\n");
}
function bindOffline(){
 var btn=$("psOfflineBtn");if(!btn)return;
 btn.onclick=function(){
  var kind=$("psOfflineSel").value;
  var blob=new Blob(["\ufeff"+offlineText(kind)],{type:"text/plain;charset=utf-8"});
  var a=document.createElement("a");a.href=URL.createObjectURL(blob);
  a.download="almani-offline-"+kind+".txt";document.body.appendChild(a);a.click();a.remove();
  setTimeout(function(){URL.revokeObjectURL(a.href);},4000);
  $("psOfflineOut").innerHTML='<p class="ps-mini">بستهٔ متنی دانلود شد. در گوشی بازش کن و بدون اینترنت مرور کن.</p>';
 };
}
/* رویدادهای سراسری بخش */
document.addEventListener("click",function(e){
 var say=e.target.closest("[data-ps-say]");
 if(say){speak(say.getAttribute("data-ps-say"));return;}
 var sv=e.target.closest("[data-ps-saveword]");
 if(sv){var w=WORDS[+sv.getAttribute("data-ps-saveword")],de=w[0]+" "+w[1];
  if(!S.notebook.some(function(n){return n.de===de;})){S.notebook.push({de:de,fa:w[3],tag:"عمومی"});save();renderNotebook();}
  sv.textContent="در دفترچه ذخیره شد ✓";sv.disabled=true;return;}
 var go=e.target.closest("[data-ps-go]");
 if(go){var t=$(go.getAttribute("data-ps-go"));if(t)t.scrollIntoView({behavior:"smooth",block:"start"});return;}
});
function openStation(){
 var ov=$("psOverlay");if(!ov)return;
 if(!$("psBody").innerHTML){build();bindOffline();}
 else{renderTicket();renderMap();renderNotebook();}
 ov.classList.add("open");ov.scrollTop=0;
 document.body.style.overflow="hidden";
}
function closeStation(){
 $("psOverlay").classList.remove("open");
 document.body.style.overflow="";
 if(rec.mr&&rec.mr.state==="recording")rec.mr.stop();
 try{if(window.speechSynthesis)speechSynthesis.cancel();}catch(e){}
}
$("psBack").addEventListener("click",closeStation);
document.addEventListener("keydown",function(e){
 if(e.key==="Escape"&&$("psOverlay").classList.contains("open"))closeStation();});
/* ورودی دسترسی در صفحهٔ خانه */
function addEntry(){
 if($("psEntry"))return true;
 var anchor=$("todayPlanCard")||document.querySelector("#homeView .progress-card");
 if(!anchor||!anchor.parentNode)return false;
 var b=document.createElement("button");
 b.id="psEntry";b.type="button";
 b.innerHTML="<b>ایستگاه مسیر</b><span>ریشهٔ کلمه، کارت واژه، بلیت روزانه، نقشهٔ خط، بلندگو، شیفت تمرینی و دفترچهٔ جیبی</span>";
 b.addEventListener("click",openStation);
 anchor.parentNode.insertBefore(b,anchor.nextSibling);
 return true;
}
if(!addEntry()){var tries=0;var iv=setInterval(function(){if(addEntry()||++tries>40)clearInterval(iv);},400);}
window.__psOpen=openStation;
})();
</script>
<!-- /parallel-station-v1 -->
'''

# ---------- تزریق امن و idempotent ----------
if "<!-- parallel-station-v1 -->" in s:
    s = re.sub(r"\n<!-- parallel-station-v1 -->.*?<!-- /parallel-station-v1 -->\n",
               "\n", s, flags=re.S)
if "</body>" not in s:
    print("NOT FOUND: </body>"); sys.exit(1)
s = s.replace("</body>", BLOCK + "</body>", 1)
P.write_text(s, encoding="utf-8")
print("parallel-station injected; size:", len(s))
