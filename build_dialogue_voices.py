#!/usr/bin/env python3
"""Dialogue voices: distinct male/female per speaker in every career.
Fixes: all career dialogue lines were spoken as "passenger" (female),
and a manually chosen device voice overrode both dialogue roles."""
import pathlib, sys
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "dialogue-voices-v1" in s:
    print("already applied"); sys.exit(0)

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

# 1) speak(): male/female roles; chosen device voice only for neutral speech;
#    strong pitch separation when the phone exposes a single German voice.
rep('''  if(role === "attendant"){
    u.voice = chosen || picked.male || undefined;
    u.pitch = distinct && !chosen ? 0.98 : 0.92;
    u.rate = 0.86;
  }else if(role === "passenger"){
    u.voice = chosen || picked.female || undefined;
    u.pitch = 1.0;
    u.rate = 0.9;
  }else{''',
'''  if(role === "attendant" || role === "male"){
    u.voice = picked.male || undefined;
    u.pitch = distinct ? 0.95 : 0.72;
    u.rate = 0.85;
  }else if(role === "passenger" || role === "female"){
    u.voice = picked.female || undefined;
    u.pitch = distinct ? 1.05 : 1.18;
    u.rate = 0.9;
  }else{''')

# 2) speaker -> voice map, inserted after speak()
anchor = "var phraseAudio = null, phraseAudioLoading = null;"
helper = '''/* dialogue-voices-v1: صدای جدا برای هر گوینده در همهٔ مسیرهای شغلی */
var DIALOGUE_VOICES = {
  pflege:{ "پرستار":"female", "بیمار":"male", "پزشک":"male", "همکار":"female" },
  it:{ "مشتری":"female", "پشتیبانی":"male" },
  design:{ "مشتری":"male", "طراح":"female" },
  bau:{ "مدیر کارگاه":"male", "مدیر":"male", "مهندس":"female", "سرکارگر":"male", "همکار":"female", "کارفرما":"female", "بازرس":"male" },
  rail:{ "مهماندار":"male", "مسافر":"female" },
  service:{ "مشتری":"female", "فروشنده":"male" },
  holz:{ "مشتری":"female", "نجار":"male", "همکار":"female", "استادکار":"male", "کارآموز":"female" }
};
var CAREER_PRO_VOICE = { pflege:"female", it:"male", design:"female", bau:"female", rail:"male", service:"male", holz:"male" };
function dialogueVoiceRole(careerId, speaker){
  var map = DIALOGUE_VOICES[careerId] || {};
  if(map[speaker]) return map[speaker];
  return CAREER_PRO_VOICE[careerId] || "female";
}
'''
rep(anchor, helper + anchor)

# 3) career role-play + chapter sentences/dialogue
rep('''    document.querySelectorAll("[data-role-speak]").forEach(function(b){b.onclick=function(){speak(m[8][+b.getAttribute("data-role-speak")][1],"passenger");};});
    document.querySelectorAll("[data-ch-speak]").forEach(function(b){b.onclick=function(){var a=b.getAttribute("data-ch-speak").split("-");speak(chapters[+a[0]][5][+a[1]][0],"passenger");};});''',
'''    document.querySelectorAll("[data-role-speak]").forEach(function(b){b.onclick=function(){var r=m[8][+b.getAttribute("data-role-speak")];speak(r[1],dialogueVoiceRole(m[0],r[0]));};});
    document.querySelectorAll("[data-ch-speak]").forEach(function(b){b.onclick=function(){var a=b.getAttribute("data-ch-speak").split("-");speak(chapters[+a[0]][5][+a[1]][0],CAREER_PRO_VOICE[m[0]]||"female");};});
    document.querySelectorAll("[data-ch-dialog-speak]").forEach(function(b){b.onclick=function(){var a=b.getAttribute("data-ch-dialog-speak").split("-");var r=chapters[+a[0]][6][+a[1]];speak(r[1],dialogueVoiceRole(m[0],r[0]));};});''')

# 4) chapter dialogue lines get a listen button (previously none)
rep('''else if(sub==="dialog")body=c[6].map(function(r){return "<div class='role-line'><div class='who'>"+r[0]+"</div><div class='body'><div class='de'>"+r[1]+"</div><div>"+r[2]+"</div></div></div>";}).join("");''',
'''else if(sub==="dialog")body=c[6].map(function(r,k){return "<div class='role-line'><div class='who'>"+r[0]+"</div><div class='body'><div class='de'>"+r[1]+"</div><div>"+r[2]+"</div></div><button class='speak-mini' data-ch-dialog-speak='"+j+"-"+k+"' type='button'>▶ بشنو</button></div>";}).join("");''')

# 5) daily mission dialogue
rep('''      if(typeof speak==="function")speak(d.dialogue[+b.getAttribute("data-mission-say")][1],"passenger");};});''',
'''      var r=d.dialogue[+b.getAttribute("data-mission-say")];
      if(typeof speak==="function")speak(r[1],typeof dialogueVoiceRole==="function"?dialogueVoiceRole(jobId,r[0]):"female");};});''')

p.write_text(s, encoding="utf-8")
print("dialogue voices applied")
