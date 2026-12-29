#!/usr/bin/env python3
"""Audit-2 fixes: bidi lists, numeral colon, XP labels, remaining emoji, tab wrap.
Idempotent: second run prints 'already applied'."""
import pathlib, sys
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
if "audit2-v1" in s:
    print("already applied"); sys.exit(0)

def rep(old, new, count=1):
    global s
    assert old in s, "NOT FOUND: " + old[:90]
    s = s.replace(old, new, count)

# 1) Bidi: Latin sequences joined by Persian separators (· ، و یا) keep
#    first-mentioned item rightmost (dir=rtl isolate); numeral+trailing
#    colon/dot/paren renders digit-first in RTL (dir=rtl isolate).
rep(
'''  var RE=new RegExp(
    "("+LATIN+"(?:(?:[ ]*(?:[,.;:?!…\\/()«»„“”'’-]|[–—]|___)+[ ]*|[ ]+)"+LATIN+")*(?:[.,!?…](?=$|[ ]))?)" +                      // 1 latin phrase (+colon)
    "|([0-9\\\\u06F0-\\\\u06F9]+(?:[.,/:-][0-9\\\\u06F0-\\\\u06F9]+)*[%\\\\u066A]?[.:)]?)" + // 2 numeral run
    "|([%\\\\u066A][0-9\\\\u06F0-\\\\u06F9]+)", "g");            // 3 percent-first''',
'''  var RE=new RegExp(
    "("+LATIN+"(?:[ ]*(?:·|،|…|\\.\\.\\.)[ ]*"+LATIN+"|[ ]+(?:و|یا|با|در|از|به|تا)[ ]+"+LATIN+")+)" + // 1 latin list, Persian separators (audit2-v1)
    "|("+LATIN+"(?:(?:[ ]*(?:[,.;:?!…\\/()«»„“”'’-]|[–—]|___)+[ ]*|[ ]+)"+LATIN+")*(?:[.,!?…](?=$|[ ]))?)" + // 2 latin phrase
    "|([0-9\\\\u06F0-\\\\u06F9]+(?:[.,/:-][0-9\\\\u06F0-\\\\u06F9]+)*[%\\\\u066A]?[.:)]?)" + // 3 numeral run
    "|([%\\\\u066A][0-9\\\\u06F0-\\\\u06F9]+)", "g");            // 4 percent-first''')
rep('''      var b=document.createElement("bdi");
      b.className="iso"+(m[1]?"":" num");
      b.setAttribute("dir", "ltr"); // bidi-score-fix-v1: digit order */
      if(m[2]&&/[\\u0600-\\u06FF]/.test(text)) tok=tok.replace(/[0-9]/g,function(d){return "۰۱۲۳۴۵۶۷۸۹"[+d];});''',
'''      var b=document.createElement("bdi");
      b.className="iso"+((m[1]||m[2])?"":" num");
      // audit2-v1: Persian-separated Latin lists and numeral+colon/dot
      // read digit/item first in RTL, so isolate them dir=rtl.
      var rtlTok = !!m[1] || (m[3] && /[.:)]$/.test(tok) && !/[:][0-9\\u06F0-\\u06F9]/.test(tok));
      b.setAttribute("dir", rtlTok ? "rtl" : "ltr");
      if(m[3]&&/[\\u0600-\\u06FF]/.test(text)) tok=tok.replace(/[0-9]/g,function(d){return "۰۱۲۳۴۵۶۷۸۹"[+d];});''')

# 2) XP labels read backwards in RTL chips/sentences -> Persian word.
rep('>XP: \'+fa(state.xp||0)', '>امتیاز: \'+fa(state.xp||0)')
rep('"<p>XP این هفته‌ات: <b>"+fa(gained)+"</b>',
    '"<p>امتیاز این هفته‌ات: <b>"+fa(gained)+"</b>')
s = s.replace('+" XP مانده."', '+" امتیاز مانده."')
s = s.replace('+" XP هفتگی</div>"', '+" امتیاز هفتگی</div>"')
s = s.replace("ده سؤال مخلوط با زمان‌سنج و XP روزانه", "ده سؤال مخلوط با زمان‌سنج و امتیاز روزانه")
s = s.replace("XP واقعی هفته‌ات و سطح‌های برنزی تا الماسی", "امتیاز واقعی هفته‌ات و سطح‌های برنزی تا الماسی")
s = s.replace("XP این چالش روزی یک بار داده می‌شود", "امتیاز این چالش روزی یک بار داده می‌شود")

# 3) Remaining emoji: warning/check/box/cross in body text + podcast speakers.
rep('''"settings": "<svg class=\\"lucide lucide-settings\\"''',
    '''"triangle-alert": "<svg class=\\"lucide lucide-triangle-alert\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <path d=\\"m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3\\" /> <path d=\\"M12 9v4\\" /> <path d=\\"M12 17h.01\\" />", "square": "<svg class=\\"lucide lucide-square\\" xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\" viewBox=\\"0 0 24 24\\" fill=\\"none\\" stroke=\\"currentColor\\" stroke-width=\\"2\\" stroke-linecap=\\"round\\" stroke-linejoin=\\"round\\" > <rect width=\\"18\\" height=\\"18\\" x=\\"3\\" y=\\"3\\" rx=\\"2\\" />", "settings": "<svg class=\\"lucide lucide-settings\\"''')
rep('''var EMOJI={"🔊":"volume-2"''',
    '''var EMOJI={"⚠️":"triangle-alert","⚠":"triangle-alert","⬜":"square","✗":"x","🔊":"volume-2"''')
# extend emoji replacement beyond buttons to body text nodes
rep('''  root.querySelectorAll(".hub-item:not([data-hub-ico])").forEach(function(b){''',
    '''  // audit2-v1: warning/check/box emoji in paragraphs and cards too
  (function(){
    var walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),nodes=[],n;
    while((n=walker.nextNode())){
      var p=n.parentElement;
      if(!p||["SCRIPT","STYLE","TEXTAREA","INPUT","SELECT","OPTION","SVG"].indexOf(p.tagName)>-1) continue;
      if(p.closest(".ico")||p.closest("button")) continue;
      if(/[⚠✅❌⬜✗✓]/.test(n.nodeValue)) nodes.push(n);
    }
    nodes.forEach(function(node){
      var text=node.nodeValue, html=text.replace(/&/g,"&amp;").replace(/</g,"&lt;");
      ["⚠️","⚠","✅","❌","⬜","✗","✓"].forEach(function(e){
        if(html.indexOf(e)>-1) html=html.split(e).join(ico(EMOJI[e]));
      });
      var span=document.createElement("span"); span.innerHTML=html;
      node.parentNode.replaceChild(span,node);
    });
  })();
  root.querySelectorAll(".hub-item:not([data-hub-ico])").forEach(function(b){''')
s = s.replace('(l[0]==="F"?"👩":"👨")', '(l[0]==="F"?"زن":"مرد")')

# 4) Lesson tab "فلش‌کارت" split mid-word; level tag wrap; story chips cut.
rep("</style>", """/* audit2-v1 */
.tabs .tab{white-space:nowrap;font-size:.86rem;padding-inline:2px}
h3 small{white-space:nowrap}
.story-picker{flex-wrap:wrap;overflow-x:visible}
</style>""", 1)

p.write_text(s, encoding="utf-8")
print("audit2-v1 applied")
