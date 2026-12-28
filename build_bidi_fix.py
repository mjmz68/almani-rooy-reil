#!/usr/bin/env python3
"""Bidi fix: isolate Latin tokens and numerals inside Persian (RTL) text.

Problem reported by user: numbers/letters mixed up, e.g. "A1 تا B2"
rendered as "B2 تا A1", "درس ۱ از ۱۰" reversed, "A1، A2 و B1" scrambled.
Cause: Latin letters (L) and Persian digits (AN) are weak-directional;
inside an RTL paragraph with neutral separators (· ، . :) the bidi
algorithm reorders them. Fix: wrap every Latin phrase / numeral run in
<bdi> (unicode-bidi:isolate) so each token keeps its place in RTL flow.
A MutationObserver re-applies it after every dynamic render.
Content, IDs and progress keys are untouched.
"""
import pathlib

P = pathlib.Path(__file__).with_name("index.html")
s = P.read_text(encoding="utf-8")
MARK = "/* bidi-fix-v1 */"
if MARK in s:
    print("already applied")
    raise SystemExit

CSS = """
/* bidi-fix-v1 */
bdi.iso{unicode-bidi:isolate}
.num{unicode-bidi:isolate;font-variant-numeric:tabular-nums}
"""

JS = r"""
<script>
/* bidi-fix-v1: isolate Latin phrases and numerals in RTL text */
(function(){
  "use strict";
  var SKIP_TAGS={SCRIPT:1,STYLE:1,TEXTAREA:1,INPUT:1,SELECT:1,OPTION:1,SVG:1,TEXT:1};
  // Latin phrase: words joined by single spaces/punct, e.g. "Deutsch für den Beruf",
  // "A1", "telc B2", "XP". Stops at Persian text so "A1 تا B2" stays two tokens.
  var LATIN="[A-Za-z\\u00C0-\\u00FF][A-Za-z\\u00C0-\\u00FF0-9]*(?:[./_-][A-Za-z0-9]+)*";
  var RE=new RegExp(
    "("+LATIN+"(?:[ ]"+LATIN+")*)" +                       // 1 latin phrase
    "|([0-9\\u06F0-\\u06F9]+(?:[.,/:-][0-9\\u06F0-\\u06F9]+)*[%\\u066A]?[.:)]?)" + // 2 numeral run
    "|([%\\u066A][0-9\\u06F0-\\u06F9]+)", "g");            // 3 percent-first
  function inLtr(node){
    var el=node.parentElement;
    while(el && el!==document.body){
      if(el.getAttribute && el.getAttribute("dir")==="ltr") return true;
      if(el.classList && (el.classList.contains("de")||el.classList.contains("template-box")||
         el.classList.contains("news-text")||el.classList.contains("news-title-de")||
         el.classList.contains("cw-word")||el.classList.contains("play-q")||
         el.classList.contains("token-bank")||el.classList.contains("token-built")||
         el.classList.contains("write-area"))) return true;
      el=el.parentElement;
    }
    return false;
  }
  function fixText(node){
    var text=node.nodeValue;
    if(!text || !/[A-Za-z0-9\u06F0-\u06F9]/.test(text)) return;
    RE.lastIndex=0;
    if(!RE.test(text)) return;
    RE.lastIndex=0;
    var frag=document.createDocumentFragment(), last=0, m;
    while((m=RE.exec(text))){
      var tok=m[0];
      // A lone trailing '.' or ':' after a numeral only belongs to the
      // token in list markers like "۱. مسیر"; keep it, it renders inside.
      if(m.index>last) frag.appendChild(document.createTextNode(text.slice(last,m.index)));
      var b=document.createElement("bdi");
      b.className="iso"+(m[1]?"":" num");
      b.setAttribute("dir", m[1] ? "ltr" : (/[\u06F0-\u06F9]/.test(tok)?"rtl":"ltr"));
      b.textContent=tok;
      frag.appendChild(b);
      last=m.index+tok.length;
    }
    if(last<text.length) frag.appendChild(document.createTextNode(text.slice(last)));
    node.parentNode.replaceChild(frag,node);
  }
  var busy=false;
  function fix(root){
    if(busy||!root) return; busy=true;
    try{
      var walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{
        acceptNode:function(n){
          var p=n.parentElement;
          if(!p||SKIP_TAGS[p.tagName]) return NodeFilter.FILTER_REJECT;
          if(p.closest && p.closest("bdi.iso")) return NodeFilter.FILTER_REJECT;
          if(inLtr(n)) return NodeFilter.FILTER_REJECT;
          return NodeFilter.FILTER_ACCEPT;
        }});
      var nodes=[],n;
      while((n=walker.nextNode())) nodes.push(n);
      nodes.forEach(fixText);
    }catch(e){}
    busy=false;
  }
  fix(document.body);
  var pending=false;
  new MutationObserver(function(){
    if(busy||pending) return; pending=true;
    requestAnimationFrame(function(){pending=false;fix(document.body);});
  }).observe(document.body,{childList:true,subtree:true,characterData:true});
})();
</script>
"""

assert "</style>" in s and "</body>" in s
s = s.replace("</style>", CSS + "</style>", 1)
s = s.replace("</body>", JS + "</body>", 1)
P.write_text(s, encoding="utf-8")
print("bidi fix applied, size", len(s))
