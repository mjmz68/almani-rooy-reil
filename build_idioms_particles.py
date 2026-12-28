# -*- coding: utf-8 -*-
"""اصطلاح‌های محاوره‌ای هر شغل + ذره‌های معنایی (Modalpartikeln).
همهٔ مثال‌ها اصل‌اند؛ اصطلاح‌ها عبارت‌های رایج زبان‌اند، متن از منبعی کپی نشده."""
import json, io

# هر اصطلاح: [اصطلاح, معنی واقعی فارسی, مثال آلمانی, ترجمه مثال, هشدار موقعیت]
IDIOMS = {
"rail":[
["auf dem richtigen Gleis sein","در مسیر درست بودن","Mit deinem Plan bist du auf dem richtigen Gleis.","با برنامه‌ات در مسیر درستی.","محاوره‌ای؛ با همکار و دوست، نه در گزارش رسمی."],
["die Weichen stellen","مسیر آینده را تعیین کردن","Heute stellen wir die Weichen für das neue Projekt.","امروز مسیر پروژه تازه را تعیین می‌کنیم.","در جلسه هم شنیده می‌شود؛ نیمه‌رسمی."],
["aus dem Gleis geraten","از کنترل خارج شدن","Die Diskussion ist aus dem Gleis geraten.","بحث از کنترل خارج شد.","محاوره‌ای."],
["Bahnhof verstehen","هیچی نفهمیدن (اصطلاحی)","Bei den neuen Regeln verstehe ich nur Bahnhof.","در قواعد تازه هیچی نمی‌فهمم.","شوخی محاوره‌ای؛ به رئیس نگو."]],
"pflege":[
["jemandem unter die Arme greifen","به کسی کمک کردن","Kannst du mir kurz unter die Arme greifen?","می‌توانی کوتاه کمکم کنی؟","محاوره‌ای گرم؛ با همکار."],
["auf den Beinen sein","سر پا و مشغول بودن","Ich bin seit sechs Uhr auf den Beinen.","از ساعت شش سر پا هستم.","محاوره‌ای."],
["die Nerven behalten","آرامش را حفظ کردن","Im Notfall musst du die Nerven behalten.","در اورژانس باید آرامشت را حفظ کنی.","همه‌جا قابل استفاده."],
["wieder auf die Beine kommen","دوباره سر پا شدن/بهبود یافتن","Der Patient kommt langsam wieder auf die Beine.","بیمار آرام‌آرام دوباره سر پا می‌شود.","با بیمار هم مهربان و مناسب."]],
"it":[
["den Überblick verlieren","رشته کار از دست رفتن","Bei so vielen Tickets verliere ich den Überblick.","با این همه تیکت رشته کار از دستم می‌رود.","محاوره‌ای کاری."],
["auf dem neuesten Stand sein","به‌روز بودن","Ist dein Programm auf dem neuesten Stand?","برنامه‌ات به‌روز است؟","همه‌جا."],
["etwas zum Laufen bringen","چیزی را راه انداختن","Wir haben den Server wieder zum Laufen gebracht.","سرور را دوباره راه انداختیم.","محاوره‌ای کاری."],
["im Dunkeln tappen","بی‌خبر و سردرگم بودن","Ohne Fehlermeldung tappen wir im Dunkeln.","بدون پیام خطا سردرگمیم.","محاوره‌ای."]],
"design":[
["ins Auge fallen","به چشم آمدن","Der rote Stein fällt sofort ins Auge.","سنگ قرمز فوراً به چشم می‌آید.","با مشتری هم مناسب."],
["mit Liebe zum Detail","با دقت و عشق به جزئیات","Jeder Ring ist mit Liebe zum Detail gemacht.","هر انگشتر با دقت به جزئیات ساخته شده است.","عبارت تبلیغاتی محترم."],
["den letzten Schliff geben","پرداخت نهایی دادن","Jetzt gebe ich dem Ring den letzten Schliff.","حالا پرداخت نهایی را به انگشتر می‌دهم.","کاری و محاوره‌ای."],
["nicht mein Geschmack sein","سلیقه من نبودن","Die Farbe ist nicht ganz mein Geschmack.","رنگش کاملاً سلیقه من نیست.","مؤدبانه برای نظر منفی."]],
"bau":[
["Hand in Hand arbeiten","دست در دست هم کار کردن","Alle Gewerke arbeiten Hand in Hand.","همه صنف‌ها دست در دست هم کار می‌کنند.","نیمه‌رسمی."],
["auf festem Boden stehen","پایه محکم داشتن","Der Plan steht auf festem Boden.","برنامه پایه محکمی دارد.","محاوره‌ای."],
["die Ärmel hochkrempeln","آستین بالا زدن/شروع کار سخت","Jetzt krempeln wir die Ärmel hoch.","حالا آستین‌ها را بالا می‌زنیم.","انگیزشی، با تیم."],
["ins Wasser fallen","لغو شدن (برنامه)","Das Treffen ist ins Wasser gefallen.","جلسه لغو شد.","محاوره‌ای؛ یعنی برگزار نشد."]],
"service":[
["jemandem einen Wunsch von den Augen ablesen","خواسته کسی را از چشمش خواندن","Gute Verkäufer lesen Kunden Wünsche von den Augen ab.","فروشنده خوب خواسته مشتری را از چشمش می‌خواند.","تعریف محترم."],
["mit einem Lächeln","با لبخند","Wir begrüßen jeden Gast mit einem Lächeln.","به هر مهمان با لبخند خوشامد می‌گوییم.","همه‌جا."],
["kein Thema!","مشکلی نیست!/حتماً","„Kann ich zahlen?“ – „Kein Thema!“","«می‌توانم پرداخت کنم؟» – «حتماً!»","محاوره‌ای صمیمی؛ به مشتری مسن شاید zu locker باشد."],
["auf Zack sein","سریع و زرنگ بودن","Unsere neue Kollegin ist richtig auf Zack.","همکار تازه‌مان واقعاً زرنگ و سریع است.","محاوره‌ای تعریفی."]],
"holz":[
["aus dem gleichen Holz geschnitzt sein","از یک جنس بودن (شخصیت)","Vater und Sohn sind aus dem gleichen Holz geschnitzt.","پدر و پسر از یک جنس‌اند.","محاوره‌ای."],
["Holz vor der Hütte haben","(اصطلاح قدیمی و نامناسب در محیط کار)","—","این اصطلاح را در محل کار به کار نبر؛ بار جنسیتی و قدیمی دارد.","هشدار: فقط بشناس، استفاده نکن."],
["den Nagel auf den Kopf treffen","دقیق به هدف زدن","Mit deiner Idee triffst du den Nagel auf den Kopf.","با ایده‌ات دقیق به هدف زدی.","تعریف محاوره‌ای."],
["wie aus einem Guss","یکدست و بی‌نقص","Der Tisch ist wie aus einem Guss.","میز یکدست و بی‌نقص است.","تعریف کار."]],
"elektro":[
["unter Strom stehen","برق‌دار بودن/تحت فشار بودن","Vorsicht, die Leitung steht unter Strom!","مراقب، سیم برق‌دار است!","هم معنای واقعی، هم اصطلاحیِ تحت فشار."],
["einen Draht zu jemandem haben","با کسی رابطه خوب داشتن","Ich habe einen guten Draht zum Kunden.","با مشتری رابطه خوبی دارم.","محاوره‌ای."],
["auf Draht sein","هوشیار و آماده بودن","Am Morgen musst du auf Draht sein.","صبح باید هوشیار و آماده باشی.","محاوره‌ای."],
["die Sicherung brennt durch","فیوز می‌سوزد/از کوره در رفتن","Bei ihm brennt schnell die Sicherung durch.","او زود از کوره در می‌رود.","شوخی محاوره‌ای؛ درباره خودت یا دوست."]],
"logistik":[
["auf Achse sein","در راه/در حرکت بودن","Unsere Fahrer sind den ganzen Tag auf Achse.","راننده‌هایمان تمام روز در راه‌اند.","محاوره‌ای کاری."],
["alles im grünen Bereich","همه‌چیز روبه‌راه است","Die Lieferung ist im grünen Bereich.","تحویل روبه‌راه است.","گزارش کوتاه محاوره‌ای."],
["den Überblick behalten","رشته کار را نگه داشتن","Auch in der Stoßzeit behalten wir den Überblick.","حتی در ساعت شلوغ رشته کار را نگه می‌داریم.","کاری."],
["aus allen Nähten platzen","از شدت پر بودن ترکیدن","Das Lager platzt aus allen Nähten.","انبار از شدت پر بودن دارد می‌ترکد.","محاوره‌ای تصویری."]],
}

# هر ذره: [ذره, نقش/حس فارسی, مثال با ذره, ترجمه, مثال بدون ذره یا نکته]
PARTICLES = [
["doch","مخالفت ملایم با فرض منفی؛ «که» فارسی","Das ist doch nicht so schwer!","این که آن‌قدر سخت نیست!","بدون doch فقط خبر است؛ با doch یعنی «برخلاف فکرت»."],
["eben","تسلیم و واقعیت؛ «همینه دیگه»","So ist das eben im Schichtdienst.","کار شیفتی همینه دیگه.","حس پذیرش؛ گاهی کمی دلخوری."],
["halt","مثل eben ولی محاوره‌ای‌تر، جنوب آلمان بیشتر","Dann warten wir halt noch zehn Minuten.","پس ده دقیقه دیگر هم صبر می‌کنیم دیگه.","در نوشتار رسمی نیاور."],
["wohl","حدس و احتمال؛ «احتمالاً/لابد»","Er ist wohl noch im Lager.","احتمالاً هنوز در انبار است.","قطعی نیست؛ حدس گوینده است."],
["ja","یادآوری دانسته مشترک؛ «که می‌دانی»","Du weißt ja, wo das Regal ist.","که می‌دانی قفسه کجاست.","اگر طرف نداند، ja کمی سرزنش دارد."],
["mal","نرم‌کردن درخواست؛ «یه لحظه»","Hilf mir mal kurz mit der Palette.","یه لحظه با پالت کمکم کن.","درخواست را دوستانه و سبک می‌کند."],
["schon","اطمینان‌بخشی یا عجله؛ «حتماً/دیگر»","Das wird schon klappen.","حتماً درست می‌شود.","با لحن دیگر یعنی «زود باش»: Komm schon!"],
["eigentlich","در اصل/راستی؛ نرم‌کردن سؤال","Was machst du eigentlich beruflich?","راستی شغلت چیست؟","سؤال مستقیم را نرم می‌کند."],
]
PARTICLE_QUIZ = [
["«Das ist doch nicht so schwer!» چه حسی دارد؟",["مخالفت ملایم: این که سخت نیست","قطعیت کامل","درخواست کمک"],0],
["برای نرم‌کردن درخواست کدام ذره؟",["mal","wohl","eben"],0],
["«Er ist wohl noch im Lager» یعنی؟",["احتمالاً هنوز در انبار است","حتماً در انبار است","دیگر در انبار نیست"],0],
]

JS = r"""
/* idioms-particles-v1: اصطلاح محاوره‌ای هر شغل + ذره‌های معنایی.
   مثال‌ها اصل‌اند؛ اصطلاح عبارت رایج زبان است. */
var IDIOMS=__IDIOMS__;
var PARTICLES=__PARTICLES__;
var PARTICLE_QUIZ=__QUIZ__;
function idiomHtml(career){
 var items=IDIOMS[career]||[];
 var h="<div class=\"ladder-sec\"><h3>اصطلاح‌های محاوره‌ای این شغل</h3>"
  +"<p class=\"mini\">این‌ها را آلمانی‌ها واقعاً می‌گویند؛ معنی کلمه‌به‌کلمه‌شان گمراه‌کننده است. هشدار موقعیت را جدی بگیر: هر اصطلاحی جای خودش را دارد.</p><div class=\"ladder-colloc\">";
 items.forEach(function(c){
   var sv=wordSaved(c[0]);
   h+="<article class=\"ladder-col\"><div class=\"col-head\"><span class=\"col-de\" dir=\"ltr\">"+esc(c[0])+"</span>"
     +"<button type=\"button\" class=\"ladder-save"+(sv?" saved":"")+"\" data-save-word=\""+esc(c[0])+"|"+esc(c[1])+"\" aria-label=\"ذخیره در جعبه مرور\">"+(sv?"✓":"+")+"</button></div>"
     +"<p class=\"ladder-fa\">"+esc(c[1])+"</p>"
     +(c[2]!=="—"?"<p class=\"ladder-de\" dir=\"ltr\">"+esc(c[2])+"</p><p class=\"ladder-fa\">"+esc(c[3])+"</p>"
       +"<div class=\"ladder-actions\"><button type=\"button\" class=\"ctl\" data-say-text=\""+esc(c[2])+"\">🔊 مثال را بشنو</button></div>":"")
     +"<p class=\"mini\">⚠ "+esc(c[4])+"</p></article>";
 });
 return h+"</div></div>";
}
function particlesHtml(){
 var h="<div class=\"ladder-sec\"><h3>ذره‌های معنایی؛ نمک جمله آلمانی</h3>"
  +"<p class=\"mini\">doch و eben و halt ترجمه ثابت ندارند؛ حس جمله را عوض می‌کنند. آلمانیِ بدون این‌ها درست است ولی خشک و کتابی شنیده می‌شود. در آزمون و نامه رسمی کمترشان کن.</p><div class=\"ladder-colloc\">";
 PARTICLES.forEach(function(c){
   var sv=wordSaved(c[0]);
   h+="<article class=\"ladder-col\"><div class=\"col-head\"><span class=\"col-de\" dir=\"ltr\">"+esc(c[0])+"</span>"
     +"<button type=\"button\" class=\"ladder-save"+(sv?" saved":"")+"\" data-save-word=\""+esc(c[0])+"|"+esc(c[1])+"\" aria-label=\"ذخیره در جعبه مرور\">"+(sv?"✓":"+")+"</button></div>"
     +"<p class=\"ladder-fa\">"+esc(c[1])+"</p>"
     +"<p class=\"ladder-de\" dir=\"ltr\">"+esc(c[2])+"</p><p class=\"ladder-fa\">"+esc(c[3])+"</p>"
     +"<p class=\"mini\">"+esc(c[4])+"</p>"
     +"<div class=\"ladder-actions\"><button type=\"button\" class=\"ctl\" data-say-text=\""+esc(c[2])+"\">🔊 مثال را بشنو</button></div></article>";
 });
 h+="</div>";
 PARTICLE_QUIZ.forEach(function(q,qi){
   var answered=(st.particleQuiz||{})[qi];
   h+="<div class=\"ladder-q\"><b>سؤال "+faNum(qi+1)+":</b> "+esc(q[0]);
   q[1].forEach(function(o,oi){
     var cls="ladder-opt";
     if(answered!=null){if(oi===q[2])cls+=" right";else if(oi===answered)cls+=" wrong";}
     h+="<button type=\"button\" class=\""+cls+"\" data-particle-quiz=\""+qi+"\" data-opt=\""+oi+"\">"+esc(o)+"</button>";
   });
   if(answered!=null)h+="<div class=\"ladder-fb\">"+(answered===q[2]?"درست است.":"نه؛ پاسخ درست سبز شده.")+"</div>";
   h+="</div>";
 });
 return h+"</div>";
}
"""

def main():
    s = io.open("index.html", encoding="utf-8").read()
    if "idioms-particles-v1" in s:
        print("already applied"); return
    js = (JS.replace("__IDIOMS__", json.dumps(IDIOMS, ensure_ascii=False))
            .replace("__PARTICLES__", json.dumps(PARTICLES, ensure_ascii=False))
            .replace("__QUIZ__", json.dumps(PARTICLE_QUIZ, ensure_ascii=False)))
    a = "function quizHtml(l){"
    assert s.count(a) == 1
    s = s.replace(a, js + a)
    a = "h+=collocHtml(st.career);"
    assert s.count(a) == 1
    s = s.replace(a, a + "\n h+=idiomHtml(st.career);\n h+=particlesHtml();")
    # هندلر کوییز ذره‌ها کنار هندلر native
    a = 'body.querySelectorAll("[data-native-quiz]")'
    assert s.count(a) == 1
    handler = ('body.querySelectorAll("[data-particle-quiz]").forEach(function(b){b.onclick=function(){'
               'if(!st.particleQuiz)st.particleQuiz={};'
               'st.particleQuiz[b.getAttribute("data-particle-quiz")]=+b.getAttribute("data-opt");save();render();};});\n ')
    s = s.replace(a, handler + a)
    io.open("index.html", "w", encoding="utf-8").write(s)
    print("idioms per career:", {k: len(v) for k, v in IDIOMS.items()},
          "| particles:", len(PARTICLES), "| quiz:", len(PARTICLE_QUIZ))

if __name__ == "__main__":
    main()
