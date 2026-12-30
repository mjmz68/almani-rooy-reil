#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Move the account card off the home screen into its own view.

Home stays for today's learning; the account (sign-in, sync, logout,
delete) lives behind a small header button. Original change, no content
copied from anywhere.
"""
import pathlib, re, sys

p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "account-move-v1" in s:
    print("already applied"); raise SystemExit

def must(old, new, label):
    global s
    if old not in s:
        print("NOT FOUND:", label); sys.exit(1)
    s = s.replace(old, new, 1)

# 1) CSS for the header account button + account view spacing
CSS = """
<style>
/* account-move-v1 */
#accountOpen{gap:6px}
#accountView .account-card{margin-top:14px}
.account-card .account-head h2{color:#f2f7fb}
@media(max-width:520px){#accountOpen{padding:6px 11px}#accountOpen .account-open-label{display:none}
 .app-controls-inner{gap:8px;padding:10px 12px}.brand{font-size:1.02rem}
 #themeToggle{padding:6px 11px}#themeLabel{display:none}}
</style>
</head>"""
must("</head>", CSS, "head close")

# 2) Header button before the theme toggle
BTN = ('<button class="pill-btn" id="accountOpen" type="button" aria-label="حساب کاربری">'
       '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/>'
       '<path d="M4 21c1.5-4 5-5.5 8-5.5s6.5 1.5 8 5.5"/></svg>'
       '<span class="account-open-label">حساب من</span></button>\n      ')
must('<button class="pill-btn" id="themeToggle"', BTN + '<button class="pill-btn" id="themeToggle"', "theme toggle")

# 3) Cut the account card out of homeView
m = re.search(r'<!-- auth-ui-v1 -->\n<section class="account-card" id="accountCard".*?</section>\n', s, re.S)
if not m:
    print("account card not found"); sys.exit(1)
card = m.group(0)
s = s[:m.start()] + s[m.end():]

# 4) Re-home it in its own view right before grammarView
view = ('<!-- account-move-v1 -->\n'
        '<div id="accountView" class="hidden"><div class="wrap" style="padding-top:10px">\n'
        '<button class="back-btn" id="accountBack" type="button">\u2192 برگشت</button>\n'
        + card +
        '</div></div>\n')
must('<div id="grammarView"', view + '<div id="grammarView"', "grammarView")

# 5) showOnly knows the new view (no bottom-nav item lights up for it)
must('"roadmapView"].forEach', '"roadmapView","accountView"].forEach', "showOnly list")

# 6) arrangeHome no longer pins the account card to the home wrap
must(''' var account=$("accountCard");
 Array.prototype.slice.call(wrap.children).forEach(function(ch){
   if(ch===today||ch===short||ch===lib||ch===account)return;
   lib.appendChild(ch);
 });
 if(account)wrap.appendChild(account);''',
''' Array.prototype.slice.call(wrap.children).forEach(function(ch){
   if(ch===today||ch===short||ch===lib)return;
   lib.appendChild(ch);
 });''', "arrangeHome account pin")

# 7) Trial claim sends a signed-out learner to the account view, not home
must('''  if(!me){
    showOnly("homeView");
    var card=document.getElementById("accountCard");
    if(card)card.scrollIntoView({behavior:"smooth",block:"center"});''',
'''  if(!me){
    showOnly("accountView");''', "claimTrial redirect")

# 8) Wire header button + back button (appended before </body>)
JS = """
<script>
/* account-move-v1 */
(function(){
 var open=document.getElementById("accountOpen");
 if(open)open.addEventListener("click",function(){showOnly("accountView");});
 var back=document.getElementById("accountBack");
 if(back)back.addEventListener("click",function(){showOnly("homeView");if(typeof updateProgress==="function")updateProgress();});
})();
</script>
</body>"""
must("</body>", JS, "body close")

p.write_text(s, encoding="utf-8")
print("applied, new size", len(s.encode("utf-8")))
