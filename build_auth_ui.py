# -*- coding: utf-8 -*-
"""Email-OTP account UI (2026-12-29): polished account card + sync client.
Talks only to https://api.majidizahed.cv (backend/ Worker). If the API is
not deployed yet the card says so honestly; no fake login, no local trial."""
import io

s = io.open("index.html", encoding="utf-8").read()
if "auth-ui-v1" in s:
    print("already applied"); raise SystemExit

def rep(old, new, count=1):
    global s
    assert old in s, "anchor missing: " + old[:80]
    s = s.replace(old, new, count)

# CSP: allow exactly the auth API origin (was connect-src 'none').
rep("connect-src 'none';", "connect-src https://api.majidizahed.cv;")

# Server entitlement counts toward premium (local value kept for legacy trial).
rep('function premiumUntil(){try{return +localStorage.getItem("premium-until")||0;}catch(e){return 0;}}',
    'function premiumUntil(){var local=0;try{local=+localStorage.getItem("premium-until")||0;}catch(e){}'
    'return Math.max(local,window.__serverPremiumUntil||0);}')

# Trial is claimed on the server per account, never minted locally anymore.
rep('var tb=$("trialBtn"); if(tb)tb.addEventListener("click",function(){localStorage.setItem("trial-used","1");'
    'localStorage.setItem("premium-until",String(Date.now()+7*864e5));openPremium("هفته آزمایشی فعال شد؛ همه مسیرها باز است.");});',
    'var tb=$("trialBtn"); if(tb)tb.addEventListener("click",function(){if(window.__claimTrial)window.__claimTrial();});')
rep('var tb=$("trialBtn");if(tb)tb.onclick=function(){localStorage.setItem("trial-used","1");'
    'localStorage.setItem("premium-until",String(Date.now()+7*864e5));openPremium("هفته آزمایشی فعال شد؛ همه مسیرها باز است.");};',
    'var tb=$("trialBtn");if(tb)tb.onclick=function(){if(window.__claimTrial)window.__claimTrial();};')

CSS = """
/* ===== auth-ui-v1: حساب کاربری ===== */
.account-card{position:relative;overflow:hidden;border-radius:22px;margin:16px 0;padding:20px;
 background:linear-gradient(145deg,var(--navy) 0%,var(--navy2) 62%,var(--teal) 130%);
 color:#f2f7fb;box-shadow:0 16px 38px rgba(10,32,50,.28);border:1px solid rgba(255,255,255,.14)}
.account-card::after{content:"";position:absolute;inset:auto -70px -110px auto;width:230px;height:230px;
 border-radius:50%;background:radial-gradient(circle,rgba(242,160,7,.34),transparent 68%);pointer-events:none}
.account-head{display:flex;gap:14px;align-items:center;position:relative;z-index:1}
.account-avatar{flex:0 0 auto;width:54px;height:54px;border-radius:18px;display:grid;place-items:center;
 background:rgba(255,255,255,.1);border:1.5px solid rgba(242,160,7,.75);color:#ffd27a}
.account-avatar svg{width:28px;height:28px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.account-head h2{margin:0;font-size:1.18rem;line-height:1.5}
.account-head p{margin:2px 0 0;color:#c7d8e4;font-size:.9rem;line-height:1.8}
.account-chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px;position:relative;z-index:1}
.account-chips span{font-size:.8rem;font-weight:800;padding:5px 11px;border-radius:999px;
 background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2);color:#eaf3f9}
.account-body{position:relative;z-index:1;margin-top:14px}
.account-label{display:block;font-weight:800;font-size:.9rem;margin-bottom:7px;color:#eaf3f9}
.account-input{width:100%;box-sizing:border-box;min-height:52px;border-radius:14px;padding:12px 14px;
 border:1.5px solid rgba(255,255,255,.32);background:rgba(255,255,255,.96);color:#122b3a;
 font:inherit;font-weight:700;text-align:left}
.account-input:focus{outline:3px solid rgba(242,160,7,.55);outline-offset:1px;border-color:var(--amber)}
.account-input.otp{font-size:1.55rem;letter-spacing:.42em;text-align:center;padding-inline-start:calc(14px + .42em)}
.account-btn{width:100%;min-height:52px;margin-top:12px;border:0;border-radius:14px;cursor:pointer;
 background:linear-gradient(180deg,#ffb51e,var(--amber));color:#231600;font:inherit;font-weight:900;
 box-shadow:0 10px 24px rgba(242,160,7,.3)}
.account-btn:disabled{opacity:.62;cursor:wait}
.account-btn.ghost{background:rgba(255,255,255,.1);color:#f2f7fb;border:1.5px solid rgba(255,255,255,.3);box-shadow:none}
.account-row{display:flex;gap:10px}.account-row>*{flex:1}
.account-msg{display:none;margin-top:12px;padding:11px 13px;border-radius:12px;line-height:1.9;font-size:.92rem;font-weight:700}
.account-msg.show{display:block}
.account-msg.ok{background:rgba(29,138,86,.24);border:1px solid rgba(110,231,170,.55);color:#d9ffe9}
.account-msg.err{background:rgba(214,69,65,.22);border:1px solid rgba(255,150,145,.6);color:#ffe3e1}
.account-msg.info{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.28);color:#eaf3f9}
.account-note{margin-top:11px;color:#b9cfdd;font-size:.82rem;line-height:1.9}
.account-link{background:none;border:0;color:#ffd27a;font:inherit;font-weight:900;cursor:pointer;padding:8px 2px}
.account-link:disabled{color:#93a9ba;cursor:default}
.account-danger{background:none;border:0;color:#ffb4b0;font:inherit;font-size:.85rem;font-weight:800;cursor:pointer;padding:8px 2px}
.account-email{font-weight:900;word-break:break-all}
.account-spin{display:inline-block;width:15px;height:15px;border-radius:50%;vertical-align:-2px;margin-inline-end:7px;
 border:2.5px solid rgba(35,22,0,.25);border-top-color:#231600;animation:accountSpin .7s linear infinite}
@keyframes accountSpin{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.account-spin{animation:none}}
"""

CARD = """
<!-- auth-ui-v1 -->
<section class="account-card" id="accountCard" aria-label="حساب کاربری">
  <div class="account-head">
    <div class="account-avatar" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 5-5.5 8-5.5s6.5 1.5 8 5.5"/></svg></div>
    <div><h2>حساب کاربری تو</h2><p id="accountSub">با ایمیل وارد شو؛ بدون رمز عبور. پیشرفتت روی همهٔ دستگاه‌هایت می‌ماند.</p></div>
  </div>
  <div class="account-chips" aria-hidden="true"><span>بدون رمز عبور</span><span>همگام‌سازی پیشرفت</span><span>هفتهٔ آزمایشی روی حساب</span></div>
  <div class="account-body" id="accountBody"></div>
</section>
"""

JS = r"""
<script>
/* ===== auth-ui-v1: ورود با کد ایمیلی + همگام‌سازی پیشرفت =====
   سرور: api.majidizahed.cv (backend/). اگر سرور هنوز وصل نشده باشد،
   کارت صادقانه می‌گوید و هیچ ورود ساختگی‌ای اتفاق نمی‌افتد. */
(function(){
var API="https://api.majidizahed.cv";
var body=document.getElementById("accountBody");
if(!body) return;
var me=null, pendingEmail="", resendTimer=null, lastPushed="";

function escA(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function api(path,opts){
  opts=opts||{};
  return fetch(API+path,{method:opts.method||"GET",credentials:"include",
    headers:{"Content-Type":"application/json","X-Requested-With":"almani-app"},
    body:opts.body?JSON.stringify(opts.body):undefined})
    .then(function(r){return r.json().catch(function(){return{};}).then(function(j){return{status:r.status,j:j};});});
}
function msg(kind,text){
  var m=document.getElementById("accountMsg");
  if(m){m.className="account-msg show "+kind;m.textContent=text;}
}
function busy(btn,on,label){
  if(!btn)return; btn.disabled=!!on;
  btn.innerHTML=on?'<span class="account-spin" aria-hidden="true"></span>'+escA(label||"در حال انجام…"):escA(btn.getAttribute("data-label")||label||"");
}
function serverDown(){
  msg("info","سرور ورود هنوز وصل نشده است؛ پیشرفتت فعلاً روی همین مرورگر امن می‌ماند و به محض وصل‌شدن سرور، همین‌جا وارد می‌شوی.");
}

function renderLogin(){
  me=null;
  body.innerHTML=
   '<label class="account-label" for="accountEmail">ایمیل تو</label>'
  +'<input class="account-input" id="accountEmail" type="email" dir="ltr" autocomplete="email" inputmode="email" placeholder="name@example.com">'
  +'<button class="account-btn" id="accountSend" type="button" data-label="فرستادن کد ورود">فرستادن کد ورود</button>'
  +'<div class="account-msg" id="accountMsg" role="status" aria-live="polite"></div>'
  +'<p class="account-note">کد شش‌رقمی به ایمیلت می‌آید و ۱۰ دقیقه معتبر است. رمز عبوری ساخته یا ذخیره نمی‌شود.</p>';
  var input=document.getElementById("accountEmail"), btn=document.getElementById("accountSend");
  function send(){
    var email=input.value.trim();
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)){msg("err","ایمیل را کامل و درست بنویس.");input.focus();return;}
    busy(btn,true,"در حال فرستادن کد…");
    api("/auth/request-code",{method:"POST",body:{email:email}}).then(function(r){
      busy(btn,false);
      if(r.status===200){pendingEmail=email;renderCode();}
      else if(r.status===429)msg("err","درخواست‌ها زیاد شده؛ کمی صبر کن و دوباره تلاش کن.");
      else if(r.status===503)msg("err","فرستادن ایمیل فعلاً ممکن نیست؛ کمی بعد دوباره تلاش کن.");
      else msg("err","نشد؛ ایمیل را بررسی کن و دوباره تلاش کن.");
    }).catch(function(){busy(btn,false);serverDown();});
  }
  btn.addEventListener("click",send);
  input.addEventListener("keydown",function(e){if(e.key==="Enter")send();});
}
function renderCode(){
  body.innerHTML=
   '<p style="margin:0 0 10px;line-height:1.9">کد ورود به <span class="account-email" dir="ltr">'+escA(pendingEmail)+'</span> فرستاده شد.</p>'
  +'<label class="account-label" for="accountCode">کد شش‌رقمی</label>'
  +'<input class="account-input otp" id="accountCode" dir="ltr" inputmode="numeric" autocomplete="one-time-code" maxlength="6" placeholder="------">'
  +'<button class="account-btn" id="accountVerify" type="button" data-label="ورود">ورود</button>'
  +'<div class="account-row"><button class="account-link" id="accountResend" type="button" disabled>ارسال دوبارهٔ کد</button>'
  +'<button class="account-link" id="accountChange" type="button">تغییر ایمیل</button></div>'
  +'<div class="account-msg" id="accountMsg" role="status" aria-live="polite"></div>';
  var input=document.getElementById("accountCode"), btn=document.getElementById("accountVerify");
  input.focus();
  var left=60, resend=document.getElementById("accountResend");
  function tick(){resend.textContent=left>0?("ارسال دوبارهٔ کد تا "+left.toLocaleString("fa-IR")+" ثانیهٔ دیگر"):"ارسال دوبارهٔ کد";resend.disabled=left>0;if(left>0)left--;}
  tick(); clearInterval(resendTimer); resendTimer=setInterval(tick,1000);
  resend.addEventListener("click",function(){
    resend.disabled=true;
    api("/auth/request-code",{method:"POST",body:{email:pendingEmail}}).then(function(r){
      if(r.status===200){left=60;tick();msg("ok","کد تازه فرستاده شد.");}
      else{msg("err","ارسال دوباره ممکن نشد؛ کمی صبر کن.");left=15;tick();}
    }).catch(serverDown);
  });
  document.getElementById("accountChange").addEventListener("click",function(){clearInterval(resendTimer);renderLogin();});
  function verify(){
    var code=input.value.replace(/\D/g,"");
    if(code.length!==6){msg("err","کد شش‌رقمی را کامل وارد کن.");input.focus();return;}
    busy(btn,true,"در حال ورود…");
    api("/auth/verify",{method:"POST",body:{email:pendingEmail,code:code}}).then(function(r){
      busy(btn,false);
      if(r.status===200){clearInterval(resendTimer);onSignedIn(r.j,true);}
      else msg("err","کد درست نیست یا منقضی شده؛ دوباره بررسی کن یا کد تازه بگیر.");
    }).catch(function(){busy(btn,false);serverDown();});
  }
  btn.addEventListener("click",verify);
  input.addEventListener("keydown",function(e){if(e.key==="Enter")verify();});
}
function premiumLine(){
  if(me&&me.premiumUntil>Date.now())
    return "دسترسی کامل روی حسابت فعال است تا "+new Date(me.premiumUntil).toLocaleDateString("fa-IR")+".";
  return "حسابت فعال است؛ بخش رایگان و پیشرفتت همیشه باز می‌ماند.";
}
function renderAccount(){
  body.innerHTML=
   '<p style="margin:0;line-height:1.9">وارد شده‌ای با <span class="account-email" dir="ltr">'+escA(me.email)+'</span></p>'
  +'<p class="account-note" id="accountSyncLine">'+escA(premiumLine())+'</p>'
  +'<div class="account-row"><button class="account-btn" id="accountSync" type="button" data-label="همگام‌سازی پیشرفت">همگام‌سازی پیشرفت</button>'
  +'<button class="account-btn ghost" id="accountLogout" type="button" data-label="خروج">خروج</button></div>'
  +'<div class="account-msg" id="accountMsg" role="status" aria-live="polite"></div>'
  +'<button class="account-danger" id="accountDelete" type="button">حذف حساب و داده‌های سرور</button>';
  document.getElementById("accountSync").addEventListener("click",function(){syncNow(true);});
  document.getElementById("accountLogout").addEventListener("click",function(){
    api("/auth/logout",{method:"POST",body:{}}).catch(function(){}).then(function(){
      window.__serverPremiumUntil=0;renderLogin();msg("ok","خارج شدی؛ پیشرفت روی همین مرورگر می‌ماند.");
    });
  });
  var del=document.getElementById("accountDelete"), armed=false;
  del.addEventListener("click",function(){
    if(!armed){armed=true;del.textContent="مطمئنی؟ برای حذف نهایی دوباره بزن";setTimeout(function(){armed=false;del.textContent="حذف حساب و داده‌های سرور";},5000);return;}
    api("/auth/account",{method:"DELETE"}).then(function(r){
      if(r.status===200){window.__serverPremiumUntil=0;renderLogin();msg("ok","حسابت حذف شد؛ پیشرفت روی همین مرورگر دست‌نخورده ماند.");}
      else msg("err","حذف حساب انجام نشد؛ دوباره تلاش کن.");
    }).catch(serverDown);
  });
}
function localProgress(){
  try{return JSON.parse(localStorage.getItem(STORAGE_KEY)||"{}");}catch(e){return{};}
}
function mergeProgress(server){
  var clean=sanitizeProgress(server); if(!clean) return;
  ["correct","known","playDone","grammarCorrect","careerCorrect","writingCorrect","jobsCorrect"].forEach(function(k){
    Object.keys(clean[k]||{}).forEach(function(key){state[k][key]=true;});
  });
  state.xp=Math.max(state.xp||0,clean.xp||0);
  state.streak=Math.max(state.streak||0,clean.streak||0);
  Object.keys(clean.srs||{}).forEach(function(k){
    var a=state.srs[k], b=clean.srs[k];
    if(!a||(b.level||0)>(a.level||0)) state.srs[k]=b;
  });
  saveProgress(); updateProgress();
}
function pushProgress(){
  if(!me) return Promise.resolve();
  var payload=localProgress(), text=JSON.stringify(payload);
  if(text===lastPushed) return Promise.resolve();
  return api("/progress",{method:"PUT",body:{progress:payload}}).then(function(r){
    if(r.status===200) lastPushed=text;
  }).catch(function(){});
}
function syncNow(manual){
  if(!me) return;
  var btn=document.getElementById("accountSync"); busy(btn,true,"در حال همگام‌سازی…");
  api("/progress").then(function(r){
    if(r.status===200&&r.j.progress) mergeProgress(r.j.progress);
    lastPushed=""; return pushProgress();
  }).then(function(){
    busy(btn,false);
    var line=document.getElementById("accountSyncLine");
    if(line)line.textContent=premiumLine()+" پیشرفت همگام شد ✓";
    if(manual)msg("ok","پیشرفتت روی حسابت ذخیره شد.");
  }).catch(function(){busy(btn,false);if(manual)serverDown();});
}
function onSignedIn(j,justLoggedIn){
  me={email:j.email,premiumUntil:j.premiumUntil||0,trialUsed:!!j.trialUsed};
  window.__serverPremiumUntil=me.premiumUntil;
  renderAccount();
  if(justLoggedIn)msg("ok","خوش آمدی! پیشرفت این دستگاه با حسابت یکی می‌شود.");
  syncNow(false);
}
window.__claimTrial=function(){
  if(!me){
    showOnly("homeView");
    var card=document.getElementById("accountCard");
    if(card)card.scrollIntoView({behavior:"smooth",block:"center"});
    msg("info","برای هفتهٔ آزمایشی اول با ایمیل وارد شو تا روی حسابت فعال شود و با تعویض گوشی از بین نرود.");
    return;
  }
  api("/trial/claim",{method:"POST",body:{}}).then(function(r){
    if(r.status===200){
      me.premiumUntil=r.j.premiumUntil;window.__serverPremiumUntil=me.premiumUntil;
      openPremium("هفتهٔ آزمایشی روی حسابت فعال شد؛ همهٔ مسیرها باز است.");
    }else if(r.status===409){
      me.premiumUntil=r.j.premiumUntil||me.premiumUntil;window.__serverPremiumUntil=me.premiumUntil;
      openPremium("هفتهٔ آزمایشی این حساب قبلاً استفاده شده است؛ بخش رایگان، پیشرفت و مرور همچنان باز است.");
    }else openPremium("فعال‌کردن هفتهٔ آزمایشی ممکن نشد؛ کمی بعد دوباره تلاش کن.");
  }).catch(function(){openPremium("سرور ورود هنوز وصل نشده است؛ هفتهٔ آزمایشی به محض وصل‌شدن سرور روی حسابت فعال می‌شود.");});
};
document.addEventListener("visibilitychange",function(){if(document.hidden)pushProgress();});
setInterval(pushProgress,60000);
renderLogin();
api("/auth/me").then(function(r){if(r.status===200)onSignedIn(r.j,false);}).catch(function(){});
})();
</script>
"""

rep("</style>", CSS + "\n</style>")
rep('<section class="news-card"', CARD + '<section class="news-card"')
rep("</body>", JS + "\n</body>")

io.open("index.html", "w", encoding="utf-8").write(s)
print("auth-ui-v1 applied")
