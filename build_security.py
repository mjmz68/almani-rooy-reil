# -*- coding: utf-8 -*-
"""Security hardening (2026-12-29): CSP/referrer/permissions meta, strict
backup-import sanitisation (stored-XSS via malicious progress file),
escaped SRS/dictionary rendering, one-time trial flag.
Client-only paywall cannot be made tamper-proof without a backend;
that limitation is reported, not disguised."""
import io

s = io.open("index.html", encoding="utf-8").read()
if "security-hardening-v1" in s:
    print("already applied"); raise SystemExit

def rep(old, new, count=1):
    global s
    assert old in s, "anchor missing: " + old[:80]
    s = s.replace(old, new, count)

# 1) Security meta tags (GitHub Pages cannot set response headers).
rep('<meta name="color-scheme" content="light dark">',
    '<meta name="color-scheme" content="light dark">\n'
    '<!-- security-hardening-v1 -->\n'
    '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; '
    'script-src \'self\' \'unsafe-inline\'; '
    'style-src \'self\' \'unsafe-inline\' https://fonts.googleapis.com; '
    'font-src \'self\' https://fonts.gstatic.com data:; '
    'img-src \'self\' data: blob:; media-src \'self\' data: blob:; '
    'connect-src \'none\'; object-src \'none\'; base-uri \'self\'; '
    'form-action \'self\'; frame-src \'none\'; worker-src \'none\'; '
    'manifest-src \'self\'; upgrade-insecure-requests">\n'
    '<meta name="referrer" content="strict-origin-when-cross-origin">\n'
    '<meta http-equiv="Permissions-Policy" content="camera=(), geolocation=(), '
    'payment=(), usb=(), microphone=(self)">')

# 2) Strict progress sanitiser, used on load and on backup import.
sanitiser = '''
/* ===== امنیت: پاک‌سازی داده پیشرفت (واردشده از فایل پشتیبان یا ذخیره قدیمی) =====
   فقط کلیدها و نوع‌های شناخته‌شده می‌مانند؛ رشته‌ها و شمارها سقف دارند و
   کلیدهای خطرناک (__proto__ و مانند آن) حذف می‌شوند تا فایل پشتیبان
   دست‌کاری‌شده نتواند اسکریپت ذخیره‌شده اجرا کند. */
function sanitizeProgress(d){
  if(!d || typeof d!=="object" || Array.isArray(d)) return null;
  function badKey(k){ return k==="__proto__"||k==="constructor"||k==="prototype"; }
  function trueMap(o){
    var out={};
    if(o && typeof o==="object" && !Array.isArray(o)){
      Object.keys(o).slice(0,20000).forEach(function(k){
        if(!badKey(k) && k.length<=300 && o[k]===true) out[k]=true;
      });
    }
    return out;
  }
  function num(v,max){ return (typeof v==="number" && isFinite(v) && v>=0) ? Math.min(v,max) : 0; }
  function day(v){ return (typeof v==="string" && /^[0-9-]{0,20}$/.test(v)) ? v : ""; }
  function str(v){ return (typeof v==="string") ? v.slice(0,500) : ""; }
  var srs={};
  if(d.srs && typeof d.srs==="object" && !Array.isArray(d.srs)){
    Object.keys(d.srs).slice(0,20000).forEach(function(k){
      var r=d.srs[k];
      if(badKey(k) || k.length>300 || !r || typeof r!=="object" || Array.isArray(r)) return;
      var e={level:Math.min(4,Math.floor(num(r.level,4))),
             due:num(r.due,4102444800000),
             wrong:Math.floor(num(r.wrong,10000))};
      if(r.story && typeof r.story==="object" && !Array.isArray(r.story)){
        e.story={de:str(r.story.de),fa:str(r.story.fa),
                 plural:str(r.story.plural),example:str(r.story.example)};
        if(!e.story.de && !e.story.fa) delete e.story;
      }
      srs[k]=e;
    });
  }
  return {
    version:2,
    correct:trueMap(d.correct), known:trueMap(d.known),
    xp:num(d.xp,10000000), streak:Math.floor(num(d.streak,100000)),
    lastPlayDay:day(d.lastPlayDay), dailyDoneDay:day(d.dailyDoneDay),
    playDone:trueMap(d.playDone), srs:srs,
    grammarCorrect:trueMap(d.grammarCorrect),
    careerCorrect:trueMap(d.careerCorrect),
    writingCorrect:trueMap(d.writingCorrect),
    jobsCorrect:trueMap(d.jobsCorrect),
    theme:(d.theme==="dark"||d.theme==="light") ? d.theme : undefined
  };
}
'''
rep('function loadSavedKey(key){', sanitiser + 'function loadSavedKey(key){')
rep('return (data && typeof data === "object" && !Array.isArray(data)) ? data : null;',
    'return sanitizeProgress(data);')

# 3) Import: size cap + sanitised write only.
rep('''$("importProgress").addEventListener("change",function(){
  var f=this.files[0]; if(!f) return;
  f.text().then(function(t){
    var d=JSON.parse(t);
    if(!d || typeof d!=="object" || Array.isArray(d)) throw new Error("bad");
    localStorage.setItem(STORAGE_KEY, JSON.stringify(d));
    location.reload();
  }).catch(function(){ alert("فایل پشتیبان معتبر نیست."); });
});''',
'''$("importProgress").addEventListener("change",function(){
  var f=this.files[0]; if(!f) return;
  if(f.size>5*1024*1024){ alert("فایل پشتیبان بیش از حد بزرگ است."); this.value=""; return; }
  f.text().then(function(t){
    var d=JSON.parse(t);
    if(!d || typeof d!=="object" || Array.isArray(d)) throw new Error("bad");
    var known=["version","correct","known","xp","streak","srs","playDone",
      "grammarCorrect","careerCorrect","writingCorrect","jobsCorrect"];
    if(!known.some(function(k){ return k in d; })) throw new Error("bad");
    var clean=sanitizeProgress(d);
    if(!clean) throw new Error("bad");
    localStorage.setItem(STORAGE_KEY, JSON.stringify(clean));
    location.reload();
  }).catch(function(){ alert("فایل پشتیبان معتبر نیست."); });
});''')

# 4) Escape SRS card + dictionary rendering (defence in depth).
rep('function srsDueItems(){',
    'function escHtml(x){return String(x==null?"":x).replace(/&/g,"&amp;")'
    '.replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}\n'
    'function srsDueItems(){')
rep("""box.innerHTML='<p>معنی: <b>'+v[3]+'</b>""",
    """box.innerHTML='<p>معنی: <b>'+escHtml(v[3])+'</b>""")
rep("""return '<div class="dict-hit"><span class="de"><b>'+h.v[0]+" "+h.v[1]+'</b></span> · '+h.v[3]+
      '<br><span class="mini">جمع: <span class="de">'+h.v[2]+'</span> · '+h.l.title+'</span>'+
      '<br><span class="de">'+h.v[4]+'</span><br>'+h.v[5]+'</div>';""",
    """return '<div class="dict-hit"><span class="de"><b>'+escHtml(h.v[0]+" "+h.v[1])+'</b></span> · '+escHtml(h.v[3])+
      '<br><span class="mini">جمع: <span class="de">'+escHtml(h.v[2])+'</span> · '+escHtml(h.l.title)+'</span>'+
      '<br><span class="de">'+escHtml(h.v[4])+'</span><br>'+escHtml(h.v[5])+'</div>';""")

# 5) One-time trial: no endless re-activation after expiry.
rep('function isPremium(){return premiumUntil()>Date.now();}',
    'function isPremium(){return premiumUntil()>Date.now();}\n'
    'function trialUsed(){try{return localStorage.getItem("trial-used")==="1"'
    '||(premiumUntil()>0&&!isPremium());}catch(e){return false;}}\n'
    'function trialButtonHtml(html){return trialUsed()'
    '?\'<p class="mini">هفته آزمایشی قبلاً استفاده شده است؛ بخش رایگان، پیشرفت و مرور همچنان باز است.</p>\':html;}')
rep('''"<button class='btn btn-amber' id='trialBtn' type='button'>فعال‌کردن ۷ روز آزمایشی رایگان</button><p class='mini'>بدون اطلاعات کارت؛ بعد از ۷ روز آرام به نسخه رایگان برمی‌گردی و پیشرفتت می‌ماند.</p>")''',
    '''trialButtonHtml("<button class='btn btn-amber' id='trialBtn' type='button'>فعال‌کردن ۷ روز آزمایشی رایگان</button><p class='mini'>بدون اطلاعات کارت؛ بعد از ۷ روز آرام به نسخه رایگان برمی‌گردی و پیشرفتت می‌ماند.</p>"))''')
rep('''"<div class='p0-actions'><button class='btn btn-amber' id='trialBtn' type='button'>فعال‌کردن ۷ روز آزمایشی رایگان</button><button class='ctl' id='p0FreeStart' type='button'>شروع رایگان همین حالا</button></div><p class='mini'>بدون اطلاعات کارت و بدون تمدید خودکار؛ بعد از ۷ روز پیشرفتت می‌ماند.</p>")''',
    '''trialButtonHtml("<div class='p0-actions'><button class='btn btn-amber' id='trialBtn' type='button'>فعال‌کردن ۷ روز آزمایشی رایگان</button><button class='ctl' id='p0FreeStart' type='button'>شروع رایگان همین حالا</button></div><p class='mini'>بدون اطلاعات کارت و بدون تمدید خودکار؛ بعد از ۷ روز پیشرفتت می‌ماند.</p>"))''')
assert s.count('localStorage.setItem("premium-until",String(Date.now()+7*864e5))') == 2
s = s.replace('localStorage.setItem("premium-until",String(Date.now()+7*864e5))',
              'localStorage.setItem("trial-used","1");'
              'localStorage.setItem("premium-until",String(Date.now()+7*864e5))')

io.open("index.html", "w", encoding="utf-8").write(s)
print("applied security hardening v1")
