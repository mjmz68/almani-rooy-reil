#!/usr/bin/env python3
"""لایه ساده گرامر: مثال واقعی + قانون یک‌جمله‌ای + دو مثال + اشتباه رایج،
و جزئیات کامل فعلی زیر «جزئیات کامل (اختیاری)». idempotent."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
INDEX = ROOT / "index.html"
DATA = json.loads((ROOT / "grammar-simple-data.json").read_text(encoding="utf-8"))

CSS = """
/* grammar-simple-v1 */
.gs-card{background:linear-gradient(160deg,#12314e,#0d2236);color:#f3efe4;border-radius:18px;padding:16px;margin:12px 0;border:1px solid rgba(233,229,220,.25)}
.gs-card .gs-tag{display:inline-block;background:#d66a36;color:#fff;border-radius:999px;padding:2px 12px;font-size:.85rem;font-weight:700}
.gs-ex{margin:12px 0;padding:12px;background:rgba(255,255,255,.08);border-radius:12px}
.gs-ex .de{font-size:1.12rem;font-weight:800}
.gs-rule{font-size:1.05rem;line-height:2;margin:10px 0}
.gs-more{margin:8px 0}
.gs-more .example-line{background:rgba(255,255,255,.06);border-radius:10px;padding:8px 12px;margin:6px 0}
.gs-mistake{background:rgba(214,106,54,.18);border:1px solid rgba(214,106,54,.55);border-radius:12px;padding:10px 12px;line-height:1.9;margin-top:10px}
.gs-details{margin:12px 0;border:1.5px dashed var(--line,#c9c2b2);border-radius:14px;padding:10px 14px}
.gs-details>summary{cursor:pointer;font-weight:800;padding:6px 0}
"""

JS_TEMPLATE = """
<script>
/* ===== grammar-simple-v1: لایه ساده نکته‌های دستوری ===== */
(function(){
var GS = __DATA__;
function gsEsc(x){return String(x==null?"":x).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}
function gsHtml(key){
  var g=GS[key]; if(!g) return "";
  return "<div class='gs-card'><span class='gs-tag'>ساده‌اش اینه</span>"
    +"<div class='gs-ex'><div class='de' dir='ltr'>"+gsEsc(g.ex[0])+"</div><div>"+gsEsc(g.ex[1])+"</div></div>"
    +"<p class='gs-rule'><b>قانون:</b> "+gsEsc(g.rule)+"</p>"
    +"<div class='gs-more'>"+g.more.map(function(e){
        return "<div class='example-line'><div class='de' dir='ltr'>"+gsEsc(e[0])+"</div><div>"+gsEsc(e[1])+"</div></div>";
      }).join("")+"</div>"
    +"<div class='gs-mistake'><b>اشتباه رایج:</b> "+gsEsc(g.mistake)+"</div></div>";
}
window.__grammarSimpleHtml = gsHtml;

/* جعبه‌ابزار و بسته تازه: کارت ساده بالای بخش دستوری + توضیح بلند کارت‌ها داخل جزئیات اختیاری */
function decorate(bodyId){
  var body=document.getElementById(bodyId); if(!body) return;
  var h3=body.querySelector("h3"); if(!h3) return;
  var title=h3.textContent.replace(/\\s+(A1|A2|B1|B2|A1–A2|A2–B1|A2–B2|B1–B2)\\s*$/,"").trim();
  if(!GS[title] || body.querySelector(".gs-card")) return;
  var intro=h3.nextElementSibling;
  var wrap=document.createElement("div"); wrap.innerHTML=gsHtml(title);
  if(intro && intro.tagName==="P") intro.after(wrap); else h3.after(wrap);
  body.querySelectorAll(".phrase-card > p.mini").forEach(function(p){
    if(p.textContent.trim().length<90 || p.closest("details")) return;
    var d=document.createElement("details"); d.className="gs-details";
    var s=document.createElement("summary"); s.textContent="جزئیات کامل (اختیاری)";
    p.replaceWith(d); d.appendChild(s); d.appendChild(p);
  });
}
["batchBody","queueBody"].forEach(function(id){
  var body=document.getElementById(id); if(!body) return;
  new MutationObserver(function(){ decorate(id); }).observe(body,{childList:true});
  decorate(id);
});
})();
</script>
"""


def main():
    s = INDEX.read_text(encoding="utf-8")
    orig = s

    if "grammar-simple-v1" not in s:
        s = s.replace("</style>", CSS + "</style>", 1)

        # گرامر پایه A1: کارت ساده بعد از عنوان، توضیح+جدول+مثال‌ها داخل جزئیات اختیاری
        old = '''  $("grammarDetail").innerHTML="<section class='detail-box'><h3>"+faNum(i+1)+". "+m[1]+"</h3><div class='de'>"+m[2]+"</div><p>"+m[3]+"</p>"+
    "<table>"+m[4].map(function(r){return "<tr><td>"+r[0]+"</td><td>"+r[1]+"</td></tr>";}).join("")+"</table>"+
    m[5].map(function(e){return "<div class='example-line'><div class='de'>"+e[0]+"</div><div>"+e[1]+"</div></div>";}).join("")+'''
        new = '''  $("grammarDetail").innerHTML="<section class='detail-box'><h3>"+faNum(i+1)+". "+m[1]+"</h3><div class='de'>"+m[2]+"</div>"
    +(window.__grammarSimpleHtml?window.__grammarSimpleHtml(m[0]):"")
    +"<details class='gs-details'><summary>جزئیات کامل (اختیاری)</summary><p>"+m[3]+"</p>"
    +"<table>"+m[4].map(function(r){return "<tr><td>"+r[0]+"</td><td>"+r[1]+"</td></tr>";}).join("")+"</table>"
    +m[5].map(function(e){return "<div class='example-line'><div class='de'>"+e[0]+"</div><div>"+e[1]+"</div></div>";}).join("")
    +"</details>"+'''
        assert old in s, "openGrammar anchor not found"
        s = s.replace(old, new, 1)

        # مسیر کامل، بخش گرامر: کارت ساده اول، بلوک‌ها داخل جزئیات اختیاری
        old2 = '''  var html="<section class='detail-box'><h3>"+esc(it.title_fa)+"</h3><div class='de'>"+esc(it.title_de)+" · "+esc(it.level)+"</div>";
  it.blocks.forEach(function(bl,bi){html+=blockHtml(bl,bi);});'''
        new2 = '''  var html="<section class='detail-box'><h3>"+esc(it.title_fa)+"</h3><div class='de'>"+esc(it.title_de)+" · "+esc(it.level)+"</div>";
  var gsSimple=(sec.id==="grammatik"&&window.__grammarSimpleHtml)?window.__grammarSimpleHtml(it.id):"";
  if(gsSimple){ html+=gsSimple+"<details class='gs-details'><summary>جزئیات کامل (اختیاری)</summary>";
    it.blocks.forEach(function(bl,bi){html+=blockHtml(bl,bi);}); html+="</details>"; }
  else it.blocks.forEach(function(bl,bi){html+=blockHtml(bl,bi);});'''
        assert old2 in s, "openCourseItem anchor not found"
        s = s.replace(old2, new2, 1)

        js = JS_TEMPLATE.replace("__DATA__", json.dumps(DATA, ensure_ascii=False))
        s = s.replace("</body>", js + "\n</body>", 1)

    if s == orig:
        print("no change (already applied)")
        return
    INDEX.write_text(s, encoding="utf-8")
    print(f"applied grammar-simple-v1 with {len(DATA)} entries")


if __name__ == "__main__":
    main()
