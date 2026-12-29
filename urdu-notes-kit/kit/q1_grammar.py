# -*- coding: utf-8 -*-
# Builds "Q1 Grammar MCQs" PDF (5 grammar MCQs of Q1). Usage: python3 q1_grammar.py
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import make_all as M
from common import *
sys.path.insert(0, os.environ.get("URDU_DATA", "../data/class10"))
import q1_data as D

LET = ["الف", "ب", "ج", "د"]
EXTRA_CSS = """
@page q1{size:A4;margin:17mm 13mm 17mm 13mm;@top-center{content:'';width:100%;height:3mm;background:#0f6b5c;margin-top:-6mm}
@bottom-center{content:'اردو دہم • سوال ۱ قواعد کے ایم سی کیوز   |   صفحہ ' counter(page, persian);font-family:FreeSerif;font-size:9.5pt;color:#0f6b5c}}
.mq{break-inside:avoid;margin:7px 0;border:1px solid #d7e3df;border-right:5px solid var(--c);border-radius:6px;padding:5px 10px;background:#fff}
.mq .qt{font-weight:bold;font-size:13.5pt;color:#1b2a5e}.mq .qt .n{color:var(--c2);margin-left:6px}
.opts{display:flex;flex-wrap:wrap;gap:2px 0;margin:3px 0}.opts span{width:50%;font-size:13pt;padding:1px 4px;box-sizing:border-box}
.opts span.ok{background:#e1f5ea;border-radius:4px;font-weight:bold;color:#0b6b3a}
.opts span i{font-style:normal;color:var(--c2);font-weight:bold}
.why{font-size:11.5pt;color:#555;border-top:1px dashed #cfd8d5;margin-top:2px;padding-top:2px}
.cnt{display:inline-block;background:var(--g);color:#3a2a00;border-radius:12px;padding:0 10px;font-size:12pt;margin-right:8px}
"""
def mcq(i, m):
    opts = [m["a"]] + list(m["w"]); pos = (i * 3 + 1) % 4
    order = opts[1:]; order.insert(pos, m["a"])
    o = "".join(f"<span class='{'ok' if x == m['a'] else ''}'><i>({LET[k]})</i> {x}{' ✔' if x == m['a'] else ''}</span>" for k, x in enumerate(order))
    return (f"<div class='mq'><div class='qt'><span class='n'>{un(i+1)}.</span>{m['q']}{M.mbadge() if m['model'] else ''}</div>"
            f"<div class='opts'>{o}</div><div class='why'><b>وجہ:</b> {m['why']}</div></div>")

def intro():
    rows = "".join(f"<tr><td>{s['title']}</td><td style='text-align:center'>{s['pages']}</td><td style='text-align:center'>{un(len(s['mcqs']))}</td></tr>" for s in D.SECS)
    return ("<div class='pg'><h2 class='s'>سوال نمبر ۱ — قواعد کے ایم سی کیوز (۵ میں سے ۵)</h2>"
      "<div class='tip b'><b>پرچے کی ترتیب:</b> سوال نمبر ۱ میں ۱۵ ایم سی کیوز، ۱۵ نمبر، وقت ۲۰ منٹ۔ ان میں ۱۰ نصابی کتاب سے (نثر ۷، نظم ۲، غزل ۱) اور <b>۵ قواعد سے</b> آتے ہیں۔</div>"
      "<table><tr><th>قواعد کا حصہ</th><th>تعداد (پرچے میں)</th><th>کتاب کے صفحات</th></tr>"
      "<tr><td>ذومعنی / مماثل و متشابہ الفاظ</td><td style='text-align:center'>۱</td><td style='text-align:center'>۳۱ تا ۳۳</td></tr>"
      "<tr><td>تلفظ / اعراب</td><td style='text-align:center'>۱</td><td style='text-align:center'>۴۷ تا ۴۹</td></tr>"
      "<tr><td>تشبیہ / استعارہ</td><td style='text-align:center'>۱</td><td style='text-align:center'>۶۲ تا ۶۴</td></tr>"
      "<tr><td>صرف و نحو (اسم، فعل، حرف اور ان کی اقسام)</td><td style='text-align:center'>۲</td><td style='text-align:center'>۱ تا ۱۱ اور ۲۰ تا ۲۸</td></tr></table>"
      "<h2 class='s' style='margin-top:12px'>اس PDF میں کیا ہے</h2><table><tr><th>حصہ</th><th>صفحات</th><th>مشقی ایم سی کیوز</th></tr>" + rows + "</table>"
      "<h2 class='s' style='margin-top:12px'>ایم سی کیو حل کرنے کے طریقے</h2>"
      "<div class='tip'>۱) ہر سوال کو ایک منٹ سے کم دیں؛ آسان پہلے حل کریں۔<br>۲) غلط آپشن کاٹتے جائیں (elimination) اور باقی میں سے سب سے درست چنیں۔<br>۳) صرف ایک آپشن کا دائرہ لگائیں؛ کاٹ کر دوبارہ لکھنے سے گریز کریں۔<br>۴) ذومعنی لفظ میں <b>دونوں معنی</b> درست ہوں تب ہی آپشن چنیں۔<br>۵) پرچے پر چھپی ہدایات کو ہمیشہ مقدم سمجھیں۔</div>"
      "<div class='tip b'><b>نوٹ:</b> ایم سی کیوز حل کرنے کے اصولوں پر بورڈ کی کوئی مستند آن لائن ہدایت نہیں ملی؛ اس لیے مواد نصابی کتاب «اردو قواعد و انشا» اور ماڈل پیپر کے انداز پر بنایا گیا ہے۔ مشقی سوالات کے آپشن میرے بنائے ہوئے ہیں، درست جواب اور وجہ کتاب سے ہے — کتاب سے ایک بار ملا لیں۔</div></div>")

def section(s):
    h = (f"<div class='pg'><div class='banner' style='--d:{s['color']}'><span class='t'>{s['title']}</span><span class='a'>کتاب: {s['pages']} <span class='cnt'>{un(len(s['mcqs']))} مشقی سوال</span></span></div>"
         f"{s['notes']}<h2 class='s'>مشقی ایم سی کیوز (✔ = درست جواب)</h2>")
    h += "".join(mcq(i, m) for i, m in enumerate(s["mcqs"])) + "</div>"
    return f"<div class='sec' style='{style(s['color'], '#b8336a')};page:q1'>" + h + "</div>"

def run():
    cov = cover(1, "قواعد کے ایم سی کیوز", "ذومعنی الفاظ • تلفظ • تشبیہ و استعارہ • اسم • فعل • حرف", 5,
                [(5, "پرچے میں سوال"), (len(D.SECS), "حصے"), (sum(len(s["mcqs"]) for s in D.SECS), "مشقی سوال")],
                "اردو قواعد و انشا کی کتاب کے مطابق مختصر نوٹس اور ہر نوٹ کے بعد مشقی ایم سی کیوز، درست جواب اور وجہ کے ساتھ۔", legend=False)
    cov = cov.replace("<div class='cbox'>", "<div class='cbox' style='--c:#0f6b5c'>")
    def h(pg):
        body = (f"<div class='sec' style='{style('#0f6b5c', '#b8336a')}'>{cov}</div>" + f"<div class='sec' style='{style('#0f6b5c', '#b8336a')};page:q1'>{intro()}</div>"
                + "".join(section(s) for s in D.SECS) + f"<div class='sec' style='{style('#0f6b5c', '#b8336a')}'>{contact_page()}</div>")
        return f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{CSS}{M.pagecss()}{EXTRA_CSS}</style></head><body>{body}</body></html>"
    out = M.OUT + "Urdu 10th - Q1 Grammar MCQs.pdf"
    M.build(h, out, "#0f6b5c"); print(out)
if __name__ == "__main__": run()
