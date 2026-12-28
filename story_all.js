/* story-v2: داستان شغلی تعاملی برای هر هفت مسیر — متن‌های اصل A2، شاخه‌ای با سه پایان.
   واژه ذخیره‌شده وارد جعبه مرور اصلی (state.srs) می‌شود و در مرور نوشتاری برمی‌گردد.
   پیشرفت داستان جدا: story-v2؛ پیشرفت اصلی فقط از راه SRS و XP دست می‌خورد. */
(function(){
"use strict";
var SKEY="story-v2", OLDKEY="story-v1", RKEY="story-review-v1";
function read(k,d){try{var v=JSON.parse(localStorage.getItem(k)||"null");return v==null?d:v;}catch(e){return d;}}
function write(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function escS(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function fa(n){return (typeof faNum==="function")?faNum(n):String(n);}

/* گره: [تیتر فارسی, تیتر آلمانی, متن آلمانی, ترجمه فارسی, [[آلمانی انتخاب, فارسی انتخاب, گره بعدی]...], پایان?] */
var STORIES={
rail:{label:"راه‌آهن",de:"Bahn",gloss:{
 "Zugbegleiter":["der Zugbegleiter","مهماندار قطار"],"Abteil":["das Abteil","کوپه"],
 "Fahrkarte":["die Fahrkarte","بلیت"],"Wagen":["der Wagen","واگن"],"Platz":["der Platz","صندلی، جا"],
 "ruhig":["ruhig","آرام"],"wütend":["wütend","عصبانی"],"prüfen":["prüfen","بررسی کردن"],
 "besetzt":["besetzt","اشغال‌شده، پر"],"schläft":["schlafen","خوابیدن"],"wecken":["wecken","بیدار کردن"],
 "frei":["frei","آزاد، خالی"],"Tee":["der Tee","چای"],"Entschuldigung":["die Entschuldigung","عذرخواهی؛ ببخشید"],
 "leise":["leise","آهسته، بی‌صدا"],"Gepäck":["das Gepäck","بار، چمدان"],"lächelt":["lächeln","لبخند زدن"],"lächeln":["lächeln","لبخند زدن"]},
 nodes:{
 start:["واگن اشتباه","Der falsche Wagen","Es ist Abend. Du bist [[Zugbegleiter]] und gehst durch den Zug. In einem [[Abteil]] sitzt eine Frau. Sie ist [[wütend]] und sagt laut: „Mein [[Platz]] ist hier, aber ein Mann sitzt auf meinem Platz!“ Die anderen Fahrgäste schauen dich an.","عصر است. تو مهماندار قطاری و در قطار راه می‌روی. در یک کوپه زنی نشسته است. عصبانی است و بلند می‌گوید: «جای من اینجاست، ولی یک مرد روی جایم نشسته!» بقیه مسافرها به تو نگاه می‌کنند.",
  [["„Guten Abend. Darf ich Ihre Fahrkarte sehen?“","آرام بلیت را بررسی کن","calm"],["„Bitte stehen Sie auf. Das ist nicht Ihr Platz.“","مستقیم بگو بلند شود","strict"]]],
 calm:["اول بلیت","Zuerst die Fahrkarte","Du bleibst [[ruhig]] und [[prüfen|prüfst]] die [[Fahrkarte]]. Auf der Fahrkarte steht: [[Wagen]] 7, [[Platz]] 21. Aber ihr seid in Wagen 5. Du sagst freundlich: „Ihr Platz ist in Wagen 7. Ich zeige Ihnen den Weg.“","آرام می‌مانی و بلیت را بررسی می‌کنی. روی بلیت نوشته: واگن ۷، صندلی ۲۱. ولی شما در واگن ۵ هستید. دوستانه می‌گویی: «جای شما در واگن ۷ است. راه را نشانتان می‌دهم.»",
  [["Du begleitest die Frau zu Wagen 7.","همراهش برو تا واگن ۷","walk"],["„Gehen Sie geradeaus, dann links.“","فقط راه را توضیح بده","point"]]],
 strict:["صدای بلندتر","Noch lauter","Die Frau wird noch wütender. „Ich habe eine [[Fahrkarte]]! Warum muss ich aufstehen?“ Die Fahrgäste werden unruhig. Du atmest tief und sagst: „[[Entschuldigung]]. Ich [[prüfen|prüfe]] Ihre Fahrkarte zusammen mit Ihnen.“","زن عصبانی‌تر می‌شود. «من بلیت دارم! چرا باید بلند شوم؟» مسافرها بی‌قرار می‌شوند. نفس عمیق می‌کشی و می‌گویی: «ببخشید. بلیتتان را با هم بررسی می‌کنم.»",
  [["Die Fahrkarte prüfen: Wagen 7, Platz 21.","بلیت را بررسی کن: واگن ۷، صندلی ۲۱","walk"]]],
 point:["دوباره برگشت","Sie kommt zurück","Nach fünf Minuten kommt die Frau zurück. Sie hat ihr [[Gepäck]] noch in der Hand und ist müde. „Ich finde Wagen 7 nicht“, sagt sie [[leise]]. Jetzt gehst du mit ihr.","بعد از پنج دقیقه زن برمی‌گردد. هنوز چمدانش دستش است و خسته است. آهسته می‌گوید: «واگن ۷ را پیدا نمی‌کنم.» حالا همراهش می‌روی.",
  [["Du begleitest die Frau zu Wagen 7.","همراهش برو تا واگن ۷","walk"]]],
 walk:["صندلی پر است","Der Platz ist besetzt","In [[Wagen]] 7 ist [[Platz]] 21 [[besetzt]]. Ein alter Mann [[schläft]] dort. Die Frau schaut dich an: „Und jetzt?“ Im nächsten [[Abteil]] ist ein Platz [[frei]], aber ohne Fenster.","در واگن ۷ صندلی ۲۱ اشغال شده است. مردی پیر آنجا خوابیده. زن به تو نگاه می‌کند: «حالا چه؟» در کوپه بعدی یک صندلی آزاد هست، ولی بدون پنجره.",
  [["Den Mann leise wecken.","مرد را آهسته بیدار کن","wake"],["Der Frau den freien Platz anbieten.","صندلی آزاد را به زن پیشنهاد بده","freeSeat"],["„Das ist Ihr Platz. Setzen Sie sich einfach.“","اصرار کن همان‌جا بنشیند","insist"]]],
 wake:["پایان خوب","Ein gutes Ende","Du [[wecken|weckst]] den Mann [[leise]]. Er sagt: „[[Entschuldigung]], ich bin müde.“ Er geht zu seinem Platz. Die Frau setzt sich, [[lächelt]] und sagt: „Danke. Ein [[Tee]] wäre jetzt schön.“ Du bringst ihr einen Tee.","مرد را آهسته بیدار می‌کنی. می‌گوید: «ببخشید، خسته‌ام.» به جای خودش می‌رود. زن می‌نشیند، لبخند می‌زند و می‌گوید: «ممنون. حالا یک چای خوب می‌شود.» برایش چای می‌آوری.",[],"good"],
 freeSeat:["پایان آرام","Ein ruhiges Ende","Die Frau nimmt den freien [[Platz]] ohne Fenster. „Hauptsache, ich kann sitzen“, sagt sie. Du hilfst ihr mit dem [[Gepäck]] und bringst ihr einen [[Tee]]. Sie ist nicht mehr [[wütend]].","زن صندلی آزاد بدون پنجره را قبول می‌کند. می‌گوید: «مهم این است که می‌توانم بنشینم.» در چمدان کمکش می‌کنی و برایش چای می‌آوری. دیگر عصبانی نیست.",[],"ok"],
 insist:["پایان پرسر و صدا","Ein lautes Ende","Die Frau setzt sich neben den schlafenden Mann. Beide sind unzufrieden und sprechen laut. Die anderen Fahrgäste beschweren sich. Du lernst: Im Zug hilft [[ruhig]] sprechen mehr als laut sprechen.","زن کنار مرد خوابیده می‌نشیند. هر دو ناراضی‌اند و بلند صحبت می‌کنند. بقیه مسافرها شکایت می‌کنند. یاد می‌گیری: در قطار آرام صحبت کردن بیشتر از بلند صحبت کردن کمک می‌کند.",[],"learn"]},
 quiz:[
  ["Warum ist die Frau am Anfang wütend?","چرا زن اول داستان عصبانی است؟",["Ein Mann sitzt auf ihrem Platz.","Der Zug ist zu spät.","Sie hat keine Fahrkarte."],0],
  ["Was steht auf der Fahrkarte?","روی بلیت چه نوشته شده؟",["Wagen 5, Platz 7","Wagen 7, Platz 21","Wagen 21, Platz 7"],1],
  ["Was hilft im Zug am besten?","در قطار چه چیزی بیشتر کمک می‌کند؟",["Laut sprechen","Weggehen","Ruhig sprechen und prüfen"],2]]},

pflege:{label:"پرستاری و پزشکی",de:"Pflege",gloss:{
 "Patientin":["die Patientin","بیمار زن"],"klingelt":["klingeln","زنگ زدن"],"Schmerzen":["die Schmerzen","دردها"],
 "Tablette":["die Tablette","قرص"],"Akte":["die Akte","پرونده"],"Allergie":["die Allergie","آلرژی، حساسیت"],
 "prüfen":["prüfen","بررسی کردن"],"Kollegin":["die Kollegin","همکار زن"],"Arzt":["der Arzt","پزشک"],
 "dokumentieren":["dokumentieren","ثبت کردن در پرونده"],"Wasser":["das Wasser","آب"],
 "Nachttisch":["der Nachttisch","میز کنار تخت"],"vorsichtig":["vorsichtig","بااحتیاط"],
 "ruhig":["ruhig","آرام"],"Hilfe":["die Hilfe","کمک"],"dankt":["danken","تشکر کردن"]},
 nodes:{
 start:["زنگ شبانه","Die Klingel in der Nacht","Es ist Nacht im Krankenhaus. Frau Berger, eine [[Patientin]], [[klingelt]]. Sie sagt: „Ich habe starke [[Schmerzen]] im Rücken. Auf dem [[Nachttisch]] liegt eine [[Tablette]]. Darf ich sie nehmen?“ Du weißt nicht, welche Tablette das ist.","شب است در بیمارستان. خانم برگر، یک بیمار، زنگ می‌زند. می‌گوید: «کمرم خیلی درد می‌کند. روی میز کنار تخت یک قرص هست. می‌توانم بخورمش؟» نمی‌دانی آن قرص چیست.",
  [["„Einen Moment, ich prüfe zuerst Ihre Akte.“","اول پرونده‌اش را بررسی کن","akte"],["„Ja, nehmen Sie die Tablette.“","بگو قرص را بخورد","schnell"]]],
 akte:["نگاه به پرونده","Ein Blick in die Akte","Du [[prüfen|prüfst]] die [[Akte]]. Dort steht: Frau Berger hat eine [[Allergie]] gegen ein Schmerzmittel. Die Tablette auf dem Nachttisch ist genau dieses Mittel! Du nimmst sie weg und bleibst [[ruhig]].","پرونده را بررسی می‌کنی. آنجا نوشته: خانم برگر به یک داروی ضددرد آلرژی دارد. قرص روی میز دقیقاً همان داروست! آن را برمی‌داری و آرام می‌مانی.",
  [["Kollegin und Arzt informieren.","همکار و پزشک را خبر کن","team"],["Frau Berger nur Wasser geben und warten.","فقط آب بده و صبر کن","warten"]]],
 schnell:["یک لحظه صبر کن","Einen Moment!","Frau Berger nimmt die [[Tablette]] fast in die Hand. Da kommt deine [[Kollegin]] ins Zimmer und sagt [[vorsichtig]]: „Stopp! Zuerst die [[Akte]] prüfen.“ Ihr prüft zusammen: Sie hat eine [[Allergie]] gegen dieses Mittel.","خانم برگر نزدیک است قرص را بردارد. همکارت وارد اتاق می‌شود و بااحتیاط می‌گوید: «صبر کن! اول پرونده را بررسی کن.» با هم بررسی می‌کنید: به این دارو آلرژی دارد.",
  [["Kollegin und Arzt informieren.","همکار و پزشک را خبر کن","team"]]],
 warten:["درد بیشتر می‌شود","Der Schmerz wird stärker","Frau Berger trinkt [[Wasser]], aber die [[Schmerzen]] werden stärker. Sie [[klingelt]] wieder und weint ein bisschen. Jetzt rufst du deine [[Kollegin]] und den [[Arzt]].","خانم برگر آب می‌نوشد، ولی درد بیشتر می‌شود. دوباره زنگ می‌زند و کمی گریه می‌کند. حالا همکار و پزشک را صدا می‌زنی.",
  [["Mit dem Arzt einen Plan machen.","با پزشک برنامه بچین","team"]]],
 team:["برنامه تازه","Ein neuer Plan","Der [[Arzt]] kommt und spricht mit Frau Berger. Er schreibt ein anderes Mittel in die [[Akte]]. Deine [[Kollegin]] fragt dich: „Was machst du jetzt?“","پزشک می‌آید و با خانم برگر صحبت می‌کند. داروی دیگری در پرونده می‌نویسد. همکارت از تو می‌پرسد: «حالا چه کار می‌کنی؟»",
  [["Alles genau dokumentieren.","همه‌چیز را دقیق ثبت کن","good"],["Nur mündlich der nächsten Schicht sagen.","فقط شفاهی به شیفت بعد بگو","ok"],["Nichts schreiben, es ist ja gut gegangen.","چیزی ننویس، خب تمام شد","learn"]]],
 good:["پایان خوب","Ein gutes Ende","Du [[dokumentieren|dokumentierst]] alles: die [[Schmerzen]], die [[Allergie]], das neue Mittel und die Zeit. Frau Berger bekommt das richtige Mittel, schläft bald und [[dankt]] dir am Morgen.","همه‌چیز را ثبت می‌کنی: درد، آلرژی، داروی تازه و ساعت. خانم برگر داروی درست را می‌گیرد، زود می‌خوابد و صبح از تو تشکر می‌کند.",[],"good"],
 ok:["پایان آرام","Ein ruhiges Ende","Du sagst alles der nächsten Schicht. Frau Berger bekommt das richtige Mittel und schläft. Aber am Morgen fragt die [[Kollegin]]: „Wo steht das in der [[Akte]]?“ Du schreibst es noch schnell auf.","همه‌چیز را به شیفت بعد می‌گویی. خانم برگر داروی درست را می‌گیرد و می‌خوابد. ولی صبح همکار می‌پرسد: «این کجای پرونده نوشته شده؟» سریع می‌نویسی‌اش.",[],"ok"],
 learn:["پایان آموزشی","Ein lehrreiches Ende","In der Nacht [[klingelt]] Frau Berger noch einmal. Die neue Kollegin weiß nichts von der [[Allergie]] und muss dich anrufen. Du lernst: In der Pflege ist [[dokumentieren]] so wichtig wie [[Hilfe]] geben.","شب خانم برگر دوباره زنگ می‌زند. همکار تازه از آلرژی چیزی نمی‌داند و باید به تو زنگ بزند. یاد می‌گیری: در پرستاری ثبت کردن به اندازه کمک کردن مهم است.",[],"learn"]},
 quiz:[
  ["Warum darf Frau Berger die Tablette nicht nehmen?","چرا خانم برگر نباید قرص را بخورد؟",["Sie hat eine Allergie gegen dieses Mittel.","Die Tablette ist zu groß.","Es ist Nacht."],0],
  ["Was prüfst du zuerst?","اول چه چیزی را بررسی می‌کنی؟",["Das Wasser","Die Akte","Den Nachttisch"],1],
  ["Was ist am Ende wichtig?","در پایان چه چیزی مهم است؟",["Alles dokumentieren","Schnell gehen","Laut sprechen"],0]]},

it:{label:"فناوری اطلاعات",de:"IT",gloss:{
 "Programm":["das Programm","برنامه"],"Fehler":["der Fehler","خطا"],"Kunde":["der Kunde","مشتری"],
 "Server":["der Server","سرور"],"Passwort":["das Passwort","رمز عبور"],"Datei":["die Datei","فایل"],
 "Sicherung":["die Sicherung","پشتیبان، بکاپ"],"prüfen":["prüfen","بررسی کردن"],
 "Ticket":["das Ticket","تیکت پشتیبانی"],"Kollege":["der Kollege","همکار مرد"],
 "ruhig":["ruhig","آرام"],"wichtig":["wichtig","مهم"],"funktioniert":["funktionieren","کار کردن"],
 "dokumentieren":["dokumentieren","ثبت و مستند کردن"],"dankt":["danken","تشکر کردن"]},
 nodes:{
 start:["برنامه کار نمی‌کند","Das Programm geht nicht","Es ist Montagmorgen. Ein [[Kunde]] ruft an und ist nervös: „Unser [[Programm]] zeigt einen [[Fehler]]. Wir können nicht arbeiten! Gestern war alles gut.“ Du kennst das Programm, aber den Fehler nicht.","صبح دوشنبه است. مشتری زنگ می‌زند و نگران است: «برنامه‌مان خطا نشان می‌دهد. نمی‌توانیم کار کنیم! دیروز همه‌چیز خوب بود.» برنامه را می‌شناسی، ولی خطا را نه.",
  [["„Ich prüfe das. Was steht genau auf dem Bildschirm?“","دقیق بپرس روی صفحه چه نوشته","fragen"],["„Starten Sie einfach den Server neu.“","بگو سرور را ری‌استارت کند","neustart"]]],
 fragen:["پیام خطا","Die Fehlermeldung","Der Kunde liest die Meldung: „[[Datei]] nicht gefunden.“ Du [[prüfen|prüfst]]: Am Wochenende gab es ein Update. Eine wichtige Datei fehlt auf dem [[Server]]. Zum Glück gibt es eine [[Sicherung]] von Freitag.","مشتری پیام را می‌خواند: «فایل پیدا نشد.» بررسی می‌کنی: آخر هفته آپدیت بوده. یک فایل مهم روی سرور نیست. خوشبختانه از جمعه پشتیبان هست.",
  [["Die Datei aus der Sicherung holen.","فایل را از پشتیبان برگردان","restore"],["Den Kunden um sein Passwort bitten.","رمز عبور مشتری را بخواه","passwort"]]],
 neustart:["هنوز همان خطا","Immer noch der Fehler","Der Kunde startet den [[Server]] neu. Alle warten zehn Minuten. Dann sagt er: „Immer noch der gleiche [[Fehler]]!“ Jetzt fragst du [[ruhig]] nach der genauen Meldung: „[[Datei]] nicht gefunden.“","مشتری سرور را ری‌استارت می‌کند. همه ده دقیقه صبر می‌کنند. بعد می‌گوید: «هنوز همان خطاست!» حالا آرام پیام دقیق را می‌پرسی: «فایل پیدا نشد.»",
  [["Die Datei aus der Sicherung holen.","فایل را از پشتیبان برگردان","restore"]]],
 passwort:["رمز را نمی‌دهم","Kein Passwort am Telefon","Der Kunde sagt: „Mein [[Passwort]] gebe ich nicht am Telefon.“ Er hat recht. Du arbeitest mit deinem eigenen Zugang und findest die [[Sicherung]] von Freitag.","مشتری می‌گوید: «رمز عبورم را پای تلفن نمی‌دهم.» حق دارد. با دسترسی خودت کار می‌کنی و پشتیبان جمعه را پیدا می‌کنی.",
  [["Die Datei aus der Sicherung holen.","فایل را از پشتیبان برگردان","restore"]]],
 restore:["برنامه دوباره کار می‌کند","Es geht wieder","Du holst die [[Datei]] aus der [[Sicherung]]. Das [[Programm]] [[funktioniert]] wieder. Der Kunde ist froh. Dein [[Kollege]] fragt: „Schreibst du das ins [[Ticket]]?“","فایل را از پشتیبان برمی‌گردانی. برنامه دوباره کار می‌کند. مشتری خوشحال است. همکارت می‌پرسد: «در تیکت می‌نویسی‌اش؟»",
  [["Alles im Ticket dokumentieren.","همه‌چیز را در تیکت ثبت کن","good"],["Nur kurz „erledigt“ schreiben.","فقط کوتاه بنویس «انجام شد»","ok"],["Nichts schreiben und Kaffee holen.","چیزی ننویس و قهوه بیاور","learn"]]],
 good:["پایان خوب","Ein gutes Ende","Du [[dokumentieren|dokumentierst]]: Update, fehlende [[Datei]], [[Sicherung]] von Freitag, Lösung. Beim nächsten Update prüft das Team die Datei zuerst. Der Kunde [[dankt]] dir per E-Mail.","ثبت می‌کنی: آپدیت، فایل گمشده، پشتیبان جمعه، راه‌حل. آپدیت بعدی تیم اول فایل را بررسی می‌کند. مشتری با ایمیل از تو تشکر می‌کند.",[],"good"],
 ok:["پایان آرام","Ein ruhiges Ende","Du schreibst nur „erledigt“. Der Kunde kann arbeiten. Aber eine Woche später fragt dein [[Kollege]]: „Wie hast du das gelöst?“ Du musst alles noch einmal erklären.","فقط می‌نویسی «انجام شد». مشتری می‌تواند کار کند. ولی یک هفته بعد همکارت می‌پرسد: «چطور حلش کردی؟» باید همه‌چیز را دوباره توضیح بدهی.",[],"ok"],
 learn:["پایان آموزشی","Ein lehrreiches Ende","Nächsten Montag kommt der gleiche [[Fehler]] nach dem Update. Niemand weiß die Lösung, und der [[Kunde]] wartet wieder. Du lernst: In der IT ist [[dokumentieren]] die halbe Arbeit.","دوشنبه بعد همان خطا بعد از آپدیت می‌آید. هیچ‌کس راه‌حل را نمی‌داند و مشتری دوباره صبر می‌کند. یاد می‌گیری: در آی‌تی مستند کردن نصف کار است.",[],"learn"]},
 quiz:[
  ["Was war das Problem?","مشکل چه بود؟",["Eine Datei hat gefehlt.","Der Kunde war müde.","Das Passwort war falsch."],0],
  ["Woher kam die Lösung?","راه‌حل از کجا آمد؟",["Aus der Sicherung von Freitag","Vom Neustart","Vom Passwort des Kunden"],0],
  ["Was ist am Ende wichtig?","در پایان چه چیزی مهم است؟",["Kaffee holen","Alles im Ticket dokumentieren","Schnell auflegen"],1]]},

design:{label:"طراحی طلا و جواهر",de:"Schmuckdesign",gloss:{
 "Kundin":["die Kundin","مشتری زن"],"Ring":["der Ring","انگشتر"],"Stein":["der Stein","سنگ"],
 "Größe":["die Größe","سایز، اندازه"],"Hochzeit":["die Hochzeit","عروسی"],"Werkstatt":["die Werkstatt","کارگاه"],
 "prüfen":["prüfen","بررسی کردن"],"Angebot":["das Angebot","پیشنهاد قیمت"],"Zeit":["die Zeit","زمان"],
 "ehrlich":["ehrlich","صادقانه"],"messen":["messen","اندازه گرفتن"],"locker":["locker","شل، لق"],
 "Gold":["das Gold","طلا"],"lächelt":["lächeln","لبخند زدن"],"Termin":["der Termin","قرار، موعد"]},
 nodes:{
 start:["انگشتر لق است","Der Ring ist locker","Eine [[Kundin]] kommt ins Atelier. Sie zeigt ihren [[Ring]] und sagt: „Der [[Stein]] ist [[locker]]! Und am Samstag ist meine [[Hochzeit]].“ Sie ist fast am Weinen.","مشتری زن به آتلیه می‌آید. انگشترش را نشان می‌دهد و می‌گوید: «سنگ لق است! و شنبه عروسی‌ام است.» نزدیک است گریه کند.",
  [["„Ich prüfe den Ring zuerst genau.“","اول انگشتر را دقیق بررسی کن","pruefen"],["„Kein Problem, das geht in zehn Minuten.“","قول بده ده دقیقه‌ای درست می‌شود","versprechen"]]],
 pruefen:["نگاه دقیق","Genau schauen","Du [[prüfen|prüfst]] den [[Ring]] mit der Lupe. Der [[Stein]] sitzt nicht fest, und die [[Größe]] ist auch ein bisschen zu groß. Die [[Werkstatt]] braucht dafür einen Tag.","انگشتر را با ذره‌بین بررسی می‌کنی. سنگ محکم نیست و سایز هم کمی بزرگ است. کارگاه برایش یک روز وقت می‌خواهد.",
  [["Ehrlich sagen: morgen ist er fertig.","صادقانه بگو: فردا آماده است","ehrlich"],["Die Größe nicht messen, nur den Stein fest machen.","سایز را اندازه نگیر، فقط سنگ را محکم کن","halb"]]],
 versprechen:["قول سخت","Ein schweres Versprechen","Die Kundin wartet. Du schaust den [[Ring]] an: Der [[Stein]] ist [[locker]], und die [[Größe]] ist zu groß. In zehn Minuten geht das nicht gut. Du musst [[ehrlich]] sein.","مشتری صبر می‌کند. به انگشتر نگاه می‌کنی: سنگ لق است و سایز بزرگ است. در ده دقیقه خوب نمی‌شود. باید صادق باشی.",
  [["Ehrlich sagen: morgen ist er fertig.","صادقانه بگو: فردا آماده است","ehrlich"]]],
 halb:["هنوز بزرگ است","Immer noch zu groß","Am nächsten Tag ist der [[Stein]] fest. Aber die Kundin sagt: „Der [[Ring]] ist immer noch zu groß. Er fällt fast vom Finger.“ Jetzt musst du die [[Größe]] doch [[messen]].","روز بعد سنگ محکم است. ولی مشتری می‌گوید: «انگشتر هنوز بزرگ است. نزدیک است از انگشتم بیفتد.» حالا باید سایز را اندازه بگیری.",
  [["Größe messen und Ring kleiner machen.","سایز را اندازه بگیر و انگشتر را کوچک کن","ehrlich"]]],
 ehrlich:["برنامه روشن","Ein klarer Plan","Du sagst [[ehrlich]]: „Morgen Nachmittag ist der Ring fertig, vor der [[Hochzeit]].“ Du [[messen|misst]] die [[Größe]] und schreibst ein klares [[Angebot]] mit Preis und [[Termin]]. Die Kundin fragt: „Und wenn es länger dauert?“","صادقانه می‌گویی: «فردا بعدازظهر انگشتر آماده است، قبل از عروسی.» سایز را اندازه می‌گیری و پیشنهاد قیمت روشنی با قیمت و موعد می‌نویسی. مشتری می‌پرسد: «و اگر بیشتر طول بکشد؟»",
  [["„Ich rufe Sie morgen Mittag an, versprochen.“","قول بده فردا ظهر زنگ می‌زنی","good"],["„Keine Sorge, alles wird gut.“","فقط بگو نگران نباشد","ok"],["„Das ist nicht mein Problem.“","بگو مشکل تو نیست","learn"]]],
 good:["پایان خوب","Ein gutes Ende","Am nächsten Mittag rufst du an: „Ihr [[Ring]] ist fertig.“ Die Kundin kommt, der [[Stein]] sitzt fest, die [[Größe]] passt. Sie [[lächelt]]: „Jetzt kann die [[Hochzeit]] kommen!“","ظهر روز بعد زنگ می‌زنی: «انگشترتان آماده است.» مشتری می‌آید، سنگ محکم است، سایز اندازه است. لبخند می‌زند: «حالا عروسی می‌تواند بیاید!»",[],"good"],
 ok:["پایان آرام","Ein ruhiges Ende","Der Ring wird am Freitag fertig. Die Kundin ist froh, aber sie hat zwei Tage Angst gehabt. Sie sagt: „Ein Anruf wäre schön gewesen.“","انگشتر جمعه آماده می‌شود. مشتری خوشحال است، ولی دو روز نگران بوده. می‌گوید: «یک زنگ خوب می‌شد.»",[],"ok"],
 learn:["پایان آموزشی","Ein lehrreiches Ende","Die Kundin geht traurig zu einem anderen Atelier. Dort bekommt sie einen klaren [[Termin]]. Du lernst: Bei [[Gold]] und [[Stein]] ist [[ehrlich]] sprechen so wichtig wie gut arbeiten.","مشتری ناراحت به آتلیه دیگری می‌رود. آنجا موعد روشنی می‌گیرد. یاد می‌گیری: در طلا و سنگ، صادقانه صحبت کردن به اندازه خوب کار کردن مهم است.",[],"learn"]},
 quiz:[
  ["Was ist das Problem mit dem Ring?","مشکل انگشتر چیست؟",["Der Stein ist locker und die Größe zu groß.","Der Ring ist aus Silber.","Die Kundin hat ihn verloren."],0],
  ["Wann ist die Hochzeit?","عروسی کی است؟",["Am Montag","Am Samstag","In einem Monat"],1],
  ["Was hilft der Kundin am besten?","چه چیزی بیشتر به مشتری کمک می‌کند؟",["Ein klarer Termin und ehrlich sprechen","Ein schnelles Versprechen","Gar nichts sagen"],0]]},

bau:{label:"معماری و عمران",de:"Bau",gloss:{
 "Baustelle":["die Baustelle","کارگاه ساختمانی"],"Plan":["der Plan","نقشه"],"Wand":["die Wand","دیوار"],
 "Maß":["das Maß","اندازه"],"Sicherheit":["die Sicherheit","ایمنی"],"Helm":["der Helm","کلاه ایمنی"],
 "Bauleiter":["der Bauleiter","مدیر کارگاه"],"prüfen":["prüfen","بررسی کردن"],
 "Foto":["das Foto","عکس"],"Bericht":["der Bericht","گزارش"],"Fehler":["der Fehler","خطا، اشتباه"],
 "vorsichtig":["vorsichtig","بااحتیاط"],"Team":["das Team","تیم"],"wichtig":["wichtig","مهم"]},
 nodes:{
 start:["نقشه و دیوار","Plan und Wand","Du bist auf der [[Baustelle]]. Die neue [[Wand]] steht, aber du schaust auf den [[Plan]]: Die Tür ist an einer anderen Stelle als im Plan. Die Arbeiter wollen schon weiterbauen.","در کارگاه ساختمانی هستی. دیوار تازه ساخته شده، ولی به نقشه نگاه می‌کنی: در جای دیگری نسبت به نقشه است. کارگرها می‌خواهند ادامه بدهند.",
  [["„Stopp, zuerst prüfen wir das Maß.“","کار را نگه دار و اندازه را بررسی کن","messen"],["„Baut weiter, das ist nicht wichtig.“","بگو ادامه بدهند، مهم نیست","weiter"]]],
 messen:["اندازه‌گیری","Messen","Du [[prüfen|prüfst]] das [[Maß]] mit dem Team. Die Tür ist 40 Zentimeter zu weit links. Das ist ein [[Fehler]]. Du machst ein [[Foto]] und rufst den [[Bauleiter]] an.","اندازه را با تیم بررسی می‌کنی. در ۴۰ سانتی‌متر زیادی به چپ است. این یک اشتباه است. عکس می‌گیری و به مدیر کارگاه زنگ می‌زنی.",
  [["Mit dem Bauleiter eine Lösung suchen.","با مدیر کارگاه راه‌حل پیدا کن","loesung"],["Die Wand allein schnell ändern.","دیوار را تنها و سریع عوض کن","allein"]]],
 weiter:["مشکل بزرگ‌تر","Ein größeres Problem","Am nächsten Tag kommt der [[Bauleiter]]. Er sieht die Tür und sagt: „Das ist falsch. Jetzt ist die Korrektur teurer.“ Du musst den [[Fehler]] im [[Bericht]] schreiben.","روز بعد مدیر کارگاه می‌آید. در را می‌بیند و می‌گوید: «این غلط است. حالا اصلاحش گران‌تر است.» باید اشتباه را در گزارش بنویسی.",
  [["Fehler ehrlich in den Bericht schreiben.","اشتباه را صادقانه در گزارش بنویس","loesung"]]],
 allein:["بدون کلاه؟","Ohne Helm?","Du willst schnell an der [[Wand]] arbeiten. Dein Kollege sagt: „[[Sicherheit]] zuerst! Wo ist dein [[Helm]]?“ Er hat recht. Ihr wartet auf den [[Bauleiter]].","می‌خواهی سریع روی دیوار کار کنی. همکارت می‌گوید: «اول ایمنی! کلاه ایمنی‌ات کجاست؟» حق دارد. منتظر مدیر کارگاه می‌مانید.",
  [["Mit dem Bauleiter eine Lösung suchen.","با مدیر کارگاه راه‌حل پیدا کن","loesung"]]],
 loesung:["راه‌حل با تیم","Lösung mit dem Team","Der [[Bauleiter]] schaut [[Plan]], [[Foto]] und [[Maß]] an. Er sagt: „Gut, dass ihr gestoppt habt. Wir ändern nur einen Teil der Wand.“ Er fragt dich: „Was schreibst du in den [[Bericht]]?“","مدیر کارگاه نقشه، عکس و اندازه را نگاه می‌کند. می‌گوید: «خوب شد نگه داشتید. فقط بخشی از دیوار را عوض می‌کنیم.» از تو می‌پرسد: «در گزارش چه می‌نویسی؟»",
  [["Fehler, Maß, Foto und Lösung genau schreiben.","اشتباه، اندازه، عکس و راه‌حل را دقیق بنویس","good"],["Nur „Problem gelöst“ schreiben.","فقط بنویس «مشکل حل شد»","ok"],["Den Fehler nicht schreiben.","اشتباه را ننویس","learn"]]],
 good:["پایان خوب","Ein gutes Ende","Im [[Bericht]] steht alles genau. Das [[Team]] ändert die [[Wand]] [[vorsichtig]] und mit [[Helm]]. Eine Woche später passt die Tür zum [[Plan]], und der Bauleiter sagt: „Gute Arbeit.“","در گزارش همه‌چیز دقیق نوشته شده. تیم دیوار را بااحتیاط و با کلاه ایمنی عوض می‌کند. یک هفته بعد در با نقشه جور است و مدیر کارگاه می‌گوید: «کار خوبی بود.»",[],"good"],
 ok:["پایان آرام","Ein ruhiges Ende","Die Wand wird richtig. Aber im [[Bericht]] steht nur „Problem gelöst“. Beim nächsten Projekt fragt der [[Bauleiter]]: „Was war damals genau falsch?“ Niemand weiß es mehr.","دیوار درست می‌شود. ولی در گزارش فقط نوشته «مشکل حل شد». پروژه بعد مدیر کارگاه می‌پرسد: «آن وقت دقیقاً چه غلط بود؟» دیگر هیچ‌کس نمی‌داند.",[],"ok"],
 learn:["پایان آموزشی","Ein lehrreiches Ende","Der Kunde findet den [[Fehler]] selbst und ist wütend. Das [[Team]] muss noch einmal arbeiten. Du lernst: Auf der [[Baustelle]] sind [[prüfen]] und ehrlich schreiben [[wichtig]].","مشتری خودش اشتباه را پیدا می‌کند و عصبانی است. تیم باید دوباره کار کند. یاد می‌گیری: در کارگاه بررسی کردن و صادقانه نوشتن مهم است.",[],"learn"]},
 quiz:[
  ["Was war falsch?","چه چیزی غلط بود؟",["Die Tür war an der falschen Stelle.","Der Plan war weg.","Die Wand war zu hoch."],0],
  ["Was machst du zuerst?","اول چه کار می‌کنی؟",["Weiterbauen","Das Maß prüfen","Nach Hause gehen"],1],
  ["Was gehört in den Bericht?","در گزارش چه باید باشد؟",["Nur ein Wort","Fehler, Maß, Foto und Lösung","Gar nichts"],1]]},

service:{label:"خدمات و فروش",de:"Service",gloss:{
 "Gast":["der Gast","مهمان، مشتری رستوران"],"Rechnung":["die Rechnung","صورتحساب"],
 "Essen":["das Essen","غذا"],"kalt":["kalt","سرد"],"Küche":["die Küche","آشپزخانه"],
 "prüfen":["prüfen","بررسی کردن"],"Entschuldigung":["die Entschuldigung","عذرخواهی؛ ببخشید"],
 "ruhig":["ruhig","آرام"],"wütend":["wütend","عصبانی"],"Preis":["der Preis","قیمت"],
 "Karte":["die Karte","کارت؛ منو"],"dankt":["danken","تشکر کردن"],"lächelt":["lächeln","لبخند زدن"],"lächeln":["lächeln","لبخند زدن"]},
 nodes:{
 start:["صورتحساب اشتباه","Die falsche Rechnung","Du arbeitest in einem Restaurant. Ein [[Gast]] ruft dich. Er ist [[wütend]]: „Das [[Essen]] war [[kalt]], und auf der [[Rechnung]] stehen zwei Desserts. Wir hatten nur eins!“","در رستوران کار می‌کنی. مهمانی صدایت می‌کند. عصبانی است: «غذا سرد بود و در صورتحساب دو دسر هست. ما فقط یکی داشتیم!»",
  [["„Entschuldigung. Ich prüfe die Rechnung sofort.“","عذرخواهی کن و صورتحساب را بررسی کن","pruefen"],["„Das kann nicht sein. Zahlen Sie bitte.“","بگو نمی‌شود، پرداخت کند","streiten"]]],
 pruefen:["بررسی صورتحساب","Die Rechnung prüfen","Du [[prüfen|prüfst]] die [[Rechnung]]: Wirklich, zwei Desserts stehen dort, aber der Tisch hatte nur eins. Du gehst kurz in die [[Küche]] und fragst nach dem kalten Essen.","صورتحساب را بررسی می‌کنی: واقعاً دو دسر هست، ولی میز فقط یکی داشته. کوتاه به آشپزخانه می‌روی و درباره غذای سرد می‌پرسی.",
  [["Neue Rechnung und ein Dessert gratis.","صورتحساب تازه و یک دسر رایگان","neu"],["Nur die Rechnung ändern, nichts sagen.","فقط صورتحساب را عوض کن و چیزی نگو","still"]]],
 streiten:["صدای بلند","Laute Stimmen","Der Gast wird lauter. Andere Gäste schauen. Deine Kollegin kommt und sagt [[ruhig]]: „[[Entschuldigung]], wir [[prüfen]] das zusammen.“ Wirklich: zwei Desserts auf der [[Rechnung]], aber nur eins am Tisch.","مهمان بلندتر صحبت می‌کند. مهمان‌های دیگر نگاه می‌کنند. همکارت می‌آید و آرام می‌گوید: «ببخشید، با هم بررسی‌اش می‌کنیم.» واقعاً: دو دسر در صورتحساب، ولی فقط یکی سر میز.",
  [["Neue Rechnung und ein Dessert gratis.","صورتحساب تازه و یک دسر رایگان","neu"]]],
 still:["هنوز ناراضی","Immer noch unzufrieden","Du bringst die neue [[Rechnung]]. Der Gast sagt: „Und das kalte [[Essen]]? Kein Wort dazu?“ Er ist immer noch [[wütend]].","صورتحساب تازه را می‌آوری. مهمان می‌گوید: «و غذای سرد؟ هیچ حرفی درباره‌اش نیست؟» هنوز عصبانی است.",
  [["Entschuldigung sagen und Dessert anbieten.","عذرخواهی کن و دسر پیشنهاد بده","neu"]]],
 neu:["پیشنهاد تازه","Ein neues Angebot","Du sagst: „[[Entschuldigung]] für das kalte [[Essen]] und den Fehler. Die neue [[Rechnung]] ist richtig, und das Dessert ist gratis.“ Der Gast fragt: „Kann ich mit [[Karte]] zahlen?“","می‌گویی: «ببخشید برای غذای سرد و اشتباه. صورتحساب تازه درست است و دسر رایگان است.» مهمان می‌پرسد: «می‌توانم با کارت پرداخت کنم؟»",
  [["„Natürlich. Einen Moment, bitte.“","با آرامش کارتخوان را بیاور","good"],["„Nur bar, steht an der Tür.“","خشک بگو فقط نقدی","ok"],["„Zahlen Sie einfach den alten Preis.“","بگو همان قیمت قبلی را بدهد","learn"]]],
 good:["پایان خوب","Ein gutes Ende","Der Gast zahlt mit [[Karte]] den richtigen [[Preis]]. Er [[lächelt]] wieder und sagt: „Fehler passieren. Wichtig ist, wie man damit umgeht.“ Er [[dankt]] dir und kommt nächste Woche wieder.","مهمان با کارت قیمت درست را پرداخت می‌کند. دوباره لبخند می‌زند و می‌گوید: «اشتباه پیش می‌آید. مهم این است چطور برخورد می‌کنی.» تشکر می‌کند و هفته بعد دوباره می‌آید.",[],"good"],
 ok:["پایان آرام","Ein ruhiges Ende","Der Gast sucht lange nach Bargeld und zahlt. Er geht ohne [[lächeln|Lächeln]]. Die [[Rechnung]] war richtig, aber der Abend war für ihn nicht schön.","مهمان مدت زیادی دنبال پول نقد می‌گردد و پرداخت می‌کند. بدون لبخند می‌رود. صورتحساب درست بود، ولی شب برایش قشنگ نبود.",[],"ok"],
 learn:["پایان آموزشی","Ein lehrreiches Ende","Der Gast zahlt den falschen [[Preis]] und schreibt am Abend eine schlechte Bewertung. Dein Chef liest sie und fragt dich. Du lernst: Im Service hilft [[ruhig]] prüfen mehr als streiten.","مهمان قیمت اشتباه را پرداخت می‌کند و شب نقد بدی می‌نویسد. رئیست می‌خواندش و از تو می‌پرسد. یاد می‌گیری: در خدمات آرام بررسی کردن بیشتر از دعوا کمک می‌کند.",[],"learn"]},
 quiz:[
  ["Was war auf der Rechnung falsch?","در صورتحساب چه غلط بود؟",["Zwei Desserts statt eins","Kein Preis","Ein falscher Name"],0],
  ["Was machst du zuerst?","اول چه کار می‌کنی؟",["Streiten","Die Rechnung prüfen","Weggehen"],1],
  ["Was macht den Gast wieder ruhig?","چه چیزی مهمان را دوباره آرام می‌کند؟",["Entschuldigung und richtige Rechnung","Laute Stimmen","Der alte Preis"],0]]},

holz:{label:"چوب و نجاری",de:"Holz",gloss:{
 "Tisch":["der Tisch","میز"],"wackelt":["wackeln","لق زدن"],"Holz":["das Holz","چوب"],
 "Kunde":["der Kunde","مشتری"],"Werkstatt":["die Werkstatt","کارگاه"],"Maß":["das Maß","اندازه"],
 "Leim":["der Leim","چسب چوب"],"Schraube":["die Schraube","پیچ"],"Säge":["die Säge","اره"],
 "Sicherheit":["die Sicherheit","ایمنی"],"prüfen":["prüfen","بررسی کردن"],
 "ehrlich":["ehrlich","صادقانه"],"Termin":["der Termin","موعد تحویل"],"dankt":["danken","تشکر کردن"]},
 nodes:{
 start:["میز لق می‌زند","Der Tisch wackelt","Ein [[Kunde]] bringt einen alten [[Tisch]] in deine [[Werkstatt]]. Er sagt: „Der Tisch [[wackelt]], und am Samstag kommen Gäste. Können Sie ihn schnell reparieren?“","مشتری میز قدیمی‌ای به کارگاهت می‌آورد. می‌گوید: «میز لق می‌زند و شنبه مهمان داریم. می‌توانید سریع تعمیرش کنید؟»",
  [["„Ich prüfe den Tisch zuerst genau.“","اول میز را دقیق بررسی کن","pruefen"],["„Ja, morgen ist er fertig.“","قول بده فردا آماده است","versprechen"]]],
 pruefen:["پای ترک‌خورده","Das kaputte Bein","Du [[prüfen|prüfst]] den [[Tisch]]: Ein Bein ist kaputt, das [[Holz]] ist dort gerissen. Nur [[Leim]] reicht nicht; du brauchst auch eine neue [[Schraube]] und zwei Tage Zeit.","میز را بررسی می‌کنی: یک پایه خراب است، چوب آنجا ترک خورده. فقط چسب کافی نیست؛ پیچ تازه و دو روز وقت هم می‌خواهی.",
  [["Ehrlich sagen: Donnerstag ist er fertig.","صادقانه بگو: پنجشنبه آماده است","ehrlich"],["Nur Leim nehmen und schnell arbeiten.","فقط چسب بزن و سریع کار کن","halb"]]],
 versprechen:["قول سخت","Ein schweres Versprechen","Du schaust den [[Tisch]] an: Ein Bein ist kaputt, das [[Holz]] ist gerissen. Morgen geht das nicht gut. Du musst [[ehrlich]] mit dem Kunden sprechen.","به میز نگاه می‌کنی: یک پایه خراب است، چوب ترک خورده. فردا خوب نمی‌شود. باید صادقانه با مشتری صحبت کنی.",
  [["Ehrlich sagen: Donnerstag ist er fertig.","صادقانه بگو: پنجشنبه آماده است","ehrlich"]]],
 halb:["دوباره لق","Wieder wackelig","Am nächsten Tag [[wackelt]] der [[Tisch]] wieder. Der Kunde ruft an: „Er steht immer noch nicht fest.“ Jetzt machst du die Arbeit richtig, mit [[Schraube]] und neuem [[Maß]].","روز بعد میز دوباره لق می‌زند. مشتری زنگ می‌زند: «هنوز محکم نمی‌ایستد.» حالا کار را درست انجام می‌دهی، با پیچ و اندازه تازه.",
  [["Richtig reparieren und Termin klar sagen.","درست تعمیر کن و موعد را روشن بگو","ehrlich"]]],
 ehrlich:["برنامه روشن","Ein klarer Plan","Du sagst [[ehrlich]]: „Donnerstag ist der Tisch fertig, vor Ihren Gästen.“ Du zeigst dem Kunden das kaputte [[Holz]] und den Preis. Er fragt: „Ist die Arbeit sicher?“","صادقانه می‌گویی: «پنجشنبه میز آماده است، قبل از مهمان‌هایتان.» چوب خراب و قیمت را به مشتری نشان می‌دهی. می‌پرسد: «کار امن است؟»",
  [["„Ja, mit Leim, Schraube und Prüfung.“","توضیح بده: چسب، پیچ و بررسی نهایی","good"],["„Wahrscheinlich schon.“","بگو احتمالاً بله","ok"],["„Das sehen wir am Samstag.“","بگو شنبه می‌بینیم","learn"]]],
 good:["پایان خوب","Ein gutes Ende","Am Donnerstag steht der [[Tisch]] fest. Du hast [[Leim]], eine neue [[Schraube]] und das richtige [[Maß]] benutzt. Der Kunde [[dankt]] dir: „Jetzt können die Gäste kommen.“","پنجشنبه میز محکم می‌ایستد. چسب، پیچ تازه و اندازه درست به کار برده‌ای. مشتری تشکر می‌کند: «حالا مهمان‌ها می‌توانند بیایند.»",[],"good"],
 ok:["پایان آرام","Ein ruhiges Ende","Der Tisch wird am Freitag fertig und steht fest. Der Kunde ist froh, aber er sagt: „Ein klares Wort am Anfang wäre besser gewesen.“","میز جمعه آماده می‌شود و محکم می‌ایستد. مشتری خوشحال است، ولی می‌گوید: «یک حرف روشن در شروع بهتر بود.»",[],"ok"],
 learn:["پایان آموزشی","Ein lehrreiches Ende","Am Samstag [[wackelt]] der [[Tisch]] vor den Gästen. Der Kunde ist enttäuscht. Du lernst: In der [[Werkstatt]] sind [[Sicherheit]], [[prüfen]] und [[ehrlich]] sprechen wichtig.","شنبه میز جلوی مهمان‌ها لق می‌زند. مشتری ناامید است. یاد می‌گیری: در کارگاه ایمنی، بررسی کردن و صادقانه صحبت کردن مهم است.",[],"learn"]},
 quiz:[
  ["Was ist mit dem Tisch los?","میز چه مشکلی دارد؟",["Er wackelt, ein Bein ist kaputt.","Er ist zu groß.","Er ist aus Glas."],0],
  ["Was reicht allein nicht?","چه چیزی به‌تنهایی کافی نیست؟",["Nur Leim","Eine Schraube","Prüfen"],0],
  ["Was hilft dem Kunden am besten?","چه چیزی بیشتر به مشتری کمک می‌کند؟",["Ein ehrlicher Termin","Ein schnelles Versprechen","Gar nichts sagen"],0]]}
};
var ORDER=["rail","pflege","it","design","bau","service","holz"];

function freshStory(){return {node:"start",path:["start"],showFa:false,quiz:{},endings:[]};}
function state(){
  var st=read(SKEY,null);
  if(!st||typeof st!=="object"||!st.per){
    st={current:"rail",per:{}};
    var old=read(OLDKEY,null);
    if(old&&STORIES.rail.nodes[old.node]){
      st.per.rail={node:old.node,path:old.path||["start"],showFa:!!old.showFa,quiz:old.quiz||{},endings:old.endings||[]};
    }
    write(SKEY,st);
  }
  if(!STORIES[st.current])st.current="rail";
  ORDER.forEach(function(id){
    var p=st.per[id];
    if(!p||!STORIES[id].nodes[p.node])st.per[id]=freshStory();
  });
  return st;
}
function save(st){write(SKEY,st);}
function plainText(t){return t.replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,function(m,k,form){return form||k;});}
function richText(t){
  return escS(t).replace(/\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g,function(m,k,form){
    return "<button type='button' class='story-word' data-story-word='"+escS(k)+"' dir='ltr'>"+escS(form||k)+"</button>";
  });
}
function speakStory(text,rate){
  if(!("speechSynthesis" in window))return;
  window.speechSynthesis.cancel();
  var u=new SpeechSynthesisUtterance(text);u.lang="de-DE";u.rate=rate;
  if(typeof pickGermanVoices==="function"){var p=pickGermanVoices();if(p&&(p.female||p.male))u.voice=p.female||p.male;}
  window.speechSynthesis.speak(u);
}
/* اتصال به جعبه مرور اصلی: همان state.srs که مرور نوشتاری از آن می‌خواند */
function srsId(de){return "story:"+de;}
function inMainReview(de){
  return !!(window.state&&window.state.srs&&window.state.srs[srsId(de)]);
}
function saveToMainReview(de,faText){
  var w=read(RKEY,[]);
  if(!w.some(function(x){return x.de===de;})){w.push({de:de,fa:faText,at:Date.now()});write(RKEY,w);}
  if(window.state&&window.state.srs){
    var id=srsId(de), r=window.state.srs[id]||{level:0,wrong:0};
    r.level=0; r.due=Date.now(); r.story={de:de,fa:faText};
    window.state.srs[id]=r;
    if(typeof saveProgress==="function")saveProgress();
    if(typeof renderSrsStatus==="function")renderSrsStatus();
  }
}
function migrateSavedWords(){
  read(RKEY,[]).forEach(function(x){
    if(x&&x.de&&!inMainReview(x.de))saveToMainReview(x.de,x.fa||"");
  });
}
function savedWords(){return read(RKEY,[]);}
function pickerHtml(st){
  return "<div class='story-picker' role='tablist' aria-label='انتخاب مسیر شغلی داستان'>"+
   ORDER.map(function(id){
     var done=st.per[id].endings.length;
     return "<button type='button' class='mission-chip"+(id===st.current?" active":"")+"' data-story-pick='"+id+"' aria-pressed='"+(id===st.current)+"'>"+
      escS(STORIES[id].label)+"<small dir='ltr'>"+escS(STORIES[id].de)+(done?" · "+fa(done)+"/"+fa(3)+" پایان":"")+"</small></button>";
   }).join("")+"</div>";
}
function render(){
  var box=document.getElementById("storyBody");if(!box)return;
  var st=state(), story=STORIES[st.current], p=st.per[st.current];
  var node=story.nodes[p.node];
  var total=5, done=Math.min(p.path.length,total);
  var bars="";for(var i=0;i<total;i++)bars+="<i class='"+(i<done-1?"done":(i===done-1?"now":""))+"'></i>";
  var html=pickerHtml(st)+
   "<div class='story-progress' aria-hidden='true'>"+bars+"</div>"+
   "<p class='mini'>داستان "+escS(story.label)+" · سطح A2 · قدم "+fa(done)+" از "+fa(total)+
   (p.endings.length?" · پایان‌های دیده‌شده: "+fa(p.endings.length)+" از "+fa(3):"")+"</p>"+
   "<h3>"+escS(node[0])+"</h3><p class='de' dir='ltr' style='text-align:left;margin:0 0 8px;font-weight:800'>"+escS(node[1])+"</p>"+
   "<p class='story-text' dir='ltr'>"+richText(node[2])+"</p>"+
   "<div id='storyGloss'></div>"+
   "<div class='story-actions'>"+
   "<button class='ctl' id='storyListen' type='button'>گوش کن</button>"+
   "<button class='ctl' id='storyListenSlow' type='button'>آهسته گوش کن</button>"+
   "<button class='ctl' id='storyFaBtn' type='button'>"+(p.showFa?"پنهان‌کردن ترجمه":"ترجمه فارسی")+"</button>"+
   "<button class='ctl' id='storyRestart' type='button'>از اول</button></div>";
  if(p.showFa)html+="<p class='story-fa'>"+escS(node[3])+"</p>";
  if(node[5]){
    var endFa=node[5]==="good"?"پایان خوب: مشکل با بررسی و حرف روشن حل شد.":
      node[5]==="ok"?"پایان آرام: مشکل حل شد، ولی یک نکته برای دفعه بعد ماند.":
      "پایان آموزشی: این مسیر نتیجه خوبی نداد؛ دوباره امتحان کن و مسیر دیگری را انتخاب کن.";
    html+="<div class='story-end'><b>"+escS(endFa)+"</b></div>"+quizHtml(st,story,p)+savedHtml();
  }else{
    html+="<p class='mini' style='margin-top:14px'>تو چه کار می‌کنی؟</p><div class='story-choices'>"+
     node[4].map(function(c,i){
       return "<button type='button' class='story-choice' data-story-choice='"+i+"'><b dir='ltr'>"+escS(c[0])+"</b><span>"+escS(c[1])+"</span></button>";
     }).join("")+"</div>";
  }
  box.innerHTML=html;
  bind(st,story,p,node);
}
function quizHtml(st,story,p){
  var answered=Object.keys(p.quiz).length, score=0;
  story.quiz.forEach(function(q,i){if(p.quiz[i]===q[3])score++;});
  var html="<h4>تمرین پایانی</h4>"+story.quiz.map(function(q,i){
    var picked=p.quiz[i];
    return "<div class='ex'><p class='ex-q'><span class='de' dir='ltr'>"+escS(q[0])+"</span><br>"+escS(q[1])+"</p>"+
     q[2].map(function(o,j){
       var cls="opt"+(picked!=null?(j===q[3]?" correct":(j===picked?" wrong":"")):"");
       return "<button type='button' class='"+cls+"' data-story-quiz='"+i+":"+j+"' dir='ltr'"+(picked!=null?" disabled":"")+">"+escS(o)+"</button>";
     }).join("")+"</div>";
  }).join("");
  if(answered===story.quiz.length){
    html+="<p class='feedback show "+(score===story.quiz.length?"ok":"bad")+"'>نتیجه تمرین: "+fa(score)+" از "+fa(story.quiz.length)+
     (score===story.quiz.length?" · آفرین، داستان را کامل فهمیدی.":" · جواب‌های درست سبز شده‌اند؛ یک بار دیگر داستان را بخوان.")+"</p>"+
     "<div class='story-actions'><button class='btn btn-amber' id='storyAgain' type='button'>مسیر دیگری را امتحان کن</button></div>";
  }
  return html;
}
function savedHtml(){
  var w=savedWords();if(!w.length)return "";
  return "<h4>واژه‌های ذخیره‌شده در جعبهٔ مرور اصلی</h4><p class='mini'>این واژه‌ها در «مرور نوشتاری» جعبهٔ اشتباهات برمی‌گردند.</p><div class='story-saved'>"+
   w.map(function(x){return "<span dir='ltr'>"+escS(x.de)+"</span><span>"+escS(x.fa)+"</span>";}).join("")+"</div>";
}
function bind(st,story,p,node){
  document.querySelectorAll("[data-story-pick]").forEach(function(b){
    b.onclick=function(){
      st.current=b.getAttribute("data-story-pick");save(st);render();
      window.scrollTo({top:0,behavior:"instant"});
    };
  });
  document.querySelectorAll("[data-story-word]").forEach(function(b){
    b.onclick=function(){
      var k=b.getAttribute("data-story-word"), g=story.gloss[k];if(!g)return;
      var saved=inMainReview(g[0]);
      document.getElementById("storyGloss").innerHTML=
       "<div class='story-gloss'><b dir='ltr'>"+escS(g[0])+"</b> · "+escS(g[1])+
       "<div class='story-actions'><button class='ctl' id='storyWordSay' type='button'>تلفظ</button>"+
       "<button class='ctl' id='storyWordSave' type='button'"+(saved?" disabled":"")+">"+(saved?"در جعبهٔ مرور اصلی هست":"ذخیره در جعبهٔ مرور اصلی")+"</button></div></div>";
      document.getElementById("storyWordSay").onclick=function(){speakStory(g[0],0.8);};
      var sb=document.getElementById("storyWordSave");
      if(sb)sb.onclick=function(){
        saveToMainReview(g[0],g[1]);
        sb.disabled=true;sb.textContent="در جعبهٔ مرور اصلی هست";
      };
    };
  });
  document.querySelectorAll("[data-story-choice]").forEach(function(b){
    b.onclick=function(){
      var c=node[4][+b.getAttribute("data-story-choice")];if(!c)return;
      p.node=c[2];p.path.push(c[2]);p.showFa=false;
      var n=story.nodes[c[2]];
      if(n[5]&&p.endings.indexOf(c[2])<0)p.endings.push(c[2]);
      save(st);render();window.scrollTo({top:0,behavior:"instant"});
    };
  });
  document.querySelectorAll("[data-story-quiz]").forEach(function(b){
    b.onclick=function(){
      var parts=b.getAttribute("data-story-quiz").split(":");
      p.quiz[parts[0]]=+parts[1];save(st);
      if(Object.keys(p.quiz).length===story.quiz.length&&typeof awardXp==="function"){
        awardXp("story|"+st.current+"|"+p.node,15);
      }
      render();
    };
  });
  var L=document.getElementById("storyListen");if(L)L.onclick=function(){speakStory(plainText(node[2]),0.92);};
  var LS=document.getElementById("storyListenSlow");if(LS)LS.onclick=function(){speakStory(plainText(node[2]),0.65);};
  var F=document.getElementById("storyFaBtn");if(F)F.onclick=function(){p.showFa=!p.showFa;save(st);render();};
  var R=document.getElementById("storyRestart");if(R)R.onclick=function(){restart(st,p);};
  var A=document.getElementById("storyAgain");if(A)A.onclick=function(){restart(st,p);};
}
function restart(st,p){
  var endings=p.endings;
  var id=st.current;
  st.per[id]=freshStory();st.per[id].endings=endings;
  save(st);render();window.scrollTo({top:0,behavior:"instant"});
}
function openStory(){if(typeof showOnly==="function")showOnly("storyView");render();window.scrollTo({top:0,behavior:"instant"});}
window.openStory=openStory;
migrateSavedWords();
var back=document.getElementById("storyBack");
if(back)back.onclick=function(){showOnly("practiceView");};
var hub=document.querySelector("#practiceView .hub-list");
if(hub&&!document.getElementById("storyHub")){
  var b=document.createElement("button");b.className="hub-item";b.id="storyHub";b.type="button";
  b.innerHTML="<b>داستان شغلی تعاملی</b><span>برای هر هفت مسیر شغلی یک داستان شاخه‌ای؛ انتخاب تو پایان را عوض می‌کند</span>";
  b.onclick=openStory;
  var mission=document.getElementById("missionHub");
  if(mission&&mission.nextSibling)hub.insertBefore(b,mission.nextSibling);else hub.insertBefore(b,hub.firstChild);
}
})();
