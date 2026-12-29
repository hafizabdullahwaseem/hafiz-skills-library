# -*- coding: utf-8 -*-
import html as H, re
U = "۰۱۲۳۴۵۶۷۸۹"
def un(n): return "".join(U[int(c)] if c.isdigit() else c for c in str(n))
E = H.escape
YEAR = "۲۰۲۷"
# ---- contact details: edit here and rebuild; None => highlighted placeholder ----
CONTACT = {"name": "حافظ عبداللہ وسیم", "whatsapp": None, "phone": None, "email": None, "city": "لاہور، پاکستان"}

CSS = """
@font-face{font-family:U;src:url('file:///usr/share/fonts/truetype/freefont/FreeSerif.ttf');}
@font-face{font-family:U;font-weight:bold;src:url('file:///usr/share/fonts/truetype/freefont/FreeSerifBold.ttf');}
@page{size:A4;margin:17mm 13mm 17mm 13mm}
@page cover{size:A4;margin:0}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:U;direction:rtl;margin:0;color:#1d2433;font-size:14pt;line-height:1.7}
a{color:inherit;text-decoration:none}
p{margin:0 0 6px;text-align:justify}
h1,h2,h3,h4{margin:0;font-size:inherit}
.sec{--c:#0f5c4d;--c2:#b8336a;--g:#e0a325;--t:color-mix(in srgb,var(--c) 7%,white);--t2:color-mix(in srgb,var(--c) 15%,white);--d:color-mix(in srgb,var(--c) 60%,black)}
/* full-bleed pages */
.full{page:cover;width:210mm;height:297mm;position:relative;overflow:hidden;break-after:page;page-break-after:always;color:#fff;
 background:linear-gradient(155deg,var(--c) 0%,var(--d) 100%)}
.full svg.pat{position:absolute;inset:0;width:100%;height:100%}
.full .ribbon{position:absolute;top:0;right:0;left:0;background:var(--g);color:#3a2a00;text-align:center;padding:9px;font-size:14pt;font-weight:bold}
.full .band{position:absolute;bottom:0;right:0;left:0;height:20mm;background:rgba(0,0,0,.28);display:flex;align-items:center;justify-content:space-between;padding:0 16mm;font-size:12pt}
.cbox{position:absolute;top:50mm;right:18mm;left:18mm;background:#fff;color:#1d2433;border-radius:14px;border:3px solid var(--g);padding:14mm 12mm 10mm;text-align:center;box-shadow:0 8px 30px rgba(0,0,0,.35)}
.cbox:before{content:"";position:absolute;inset:6px;border:1.5px solid var(--c);border-radius:9px;opacity:.55}
.qb{position:absolute;top:-17mm;right:50%;transform:translateX(50%);width:34mm;height:34mm;border-radius:50%;background:var(--g);color:#3a2a00;border:4px solid #fff;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.05;box-shadow:0 4px 14px rgba(0,0,0,.3)}
.qb small{font-size:12pt}.qb b{font-size:34pt}
.cbox h1{font-size:34pt;color:var(--c);margin-top:12mm;line-height:1.3}
.cbox h2{font-size:17pt;color:var(--c2);font-weight:normal;margin:4px 0 12px}
.cbox .mk{display:inline-block;background:var(--c);color:#fff;border-radius:30px;padding:3px 20px;font-size:14pt;margin:2px}
.stats{display:flex;gap:8px;justify-content:center;margin:12px 0 8px;flex-wrap:wrap}
.stat{background:var(--t);border:1px solid var(--t2);border-radius:8px;padding:4px 14px;min-width:30mm}
.stat b{display:block;font-size:20pt;color:var(--c);line-height:1.2}.stat span{font-size:11.5pt;color:#444}
.cbox .desc{font-size:12.5pt;color:#444;margin-top:8px;text-align:center}
.cleg{margin-top:12px;background:#fff6e5;border:1px solid var(--g);border-radius:8px;padding:6px 12px;font-size:12pt;color:#5a4300;text-align:right}
.big{position:absolute;right:0;left:0;top:92mm;text-align:center}
.big .n{font-size:120pt;font-weight:bold;line-height:1;color:var(--g)}
.big h1{font-size:44pt;margin-top:6px}.big h2{font-size:20pt;font-weight:normal;opacity:.92;margin-top:8px}
.big .pill{display:inline-block;background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.5);border-radius:30px;padding:3px 22px;margin-top:16px;font-size:15pt}
/* content */
.pg{break-before:page}
.banner{background:linear-gradient(90deg,var(--c),var(--d));color:#fff;border-radius:8px;padding:9px 16px;margin-bottom:12px;display:flex;justify-content:space-between;align-items:center;border-bottom:4px solid var(--g)}
.banner .t{font-size:22pt;font-weight:bold}.banner .a{font-size:13pt;opacity:.92}
.banner .no{background:var(--g);color:#3a2a00;border-radius:50%;width:11mm;height:11mm;display:flex;align-items:center;justify-content:center;font-weight:bold;font-size:15pt;margin-left:10px}
h2.s{font-size:19pt;color:var(--c);border-bottom:3px solid var(--g);padding-bottom:3px;margin:0 0 9px}
table{width:100%;border-collapse:collapse;font-size:12.5pt;margin:4px 0 9px;line-height:1.5}
th{background:var(--c);color:#fff;padding:4px 6px}
td{border:1px solid var(--t2);padding:3px 8px}
tr:nth-child(even) td{background:var(--t)}
.tip{background:#fff6e5;border-right:5px solid var(--g);padding:6px 12px;margin:8px 0;border-radius:4px;font-size:13pt}
.tip.b{background:var(--t);border-right-color:var(--c)}
.leg{background:linear-gradient(90deg,#fff8e1,#fff);border:1.5px solid var(--g);border-radius:8px;padding:7px 12px;margin:8px 0;font-size:12.5pt}
.hot{width:100%;border-collapse:collapse;font-size:12.5pt}
.hot th{background:#a3262a}
.bk{display:inline-block;background:#ffe9a8;color:#5a3d00;border:1px solid #e0a325;border-radius:14px;padding:0 9px;font-size:11pt;font-weight:bold;white-space:nowrap;margin-right:6px;direction:rtl}
.bk.h{background:#c62828;color:#fff;border-color:#8e1b1b}
.mdl{display:inline-block;background:#5b3a9c;color:#fff;border-radius:14px;padding:0 9px;font-size:11pt;margin-right:6px}
.chip{display:inline-block;background:var(--c);color:#fff;border-radius:6px;min-width:34px;text-align:center;font-size:12.5pt;padding:0 6px;margin:2px}
.chip.st{background:var(--g);color:#3a2a00;font-weight:bold}.chip.hs{background:#c62828;color:#fff;font-weight:bold}
.ixh{color:var(--c2);font-size:14pt;margin:8px 0 2px;border-bottom:1px dashed var(--t2)}
.toc td.pgn{width:16mm;text-align:center;color:var(--c);font-weight:bold}
.ps{margin:0 0 12px}
.pt{display:flex;align-items:center;gap:6px;margin-bottom:4px;break-after:avoid}
.pn{background:var(--c2);color:#fff;border-radius:5px;padding:1px 12px;font-weight:bold;font-size:13pt}
.pv{font-size:11pt;color:#777;font-weight:normal}
.box{border:1.5px solid var(--c);border-right:6px solid var(--c);border-radius:6px;padding:7px 12px;background:var(--t);line-height:1.95;text-align:justify}
.box u{text-decoration:underline 2px var(--c2);text-underline-offset:5px;font-weight:bold;color:#7a1d45}
.meta{display:flex;gap:10px;margin:5px 0}.meta div{flex:1;background:var(--t2);border-radius:4px;padding:3px 10px;font-size:13pt}
.lb{color:var(--c);font-weight:bold}
h4{display:block;width:fit-content;margin:10px auto 5px;text-align:center;color:#fff;background:var(--c);border-radius:5px;font-size:12.5pt;break-after:avoid;padding:2px 22px}
.ul td:first-child{font-weight:bold;color:#7a1d45;width:34%}.ex td:first-child{width:34%}
.sy{background:#f3f3fb;border-right:4px solid #6b6bb0;padding:4px 10px;border-radius:4px}
.sher{border:1.5px solid var(--c);border-radius:8px;padding:6px 12px;background:linear-gradient(var(--t),#fff);text-align:center;font-size:15.5pt;line-height:1.9;color:var(--d)}
.cn{background:#f3f3fb;border-right:4px solid #6b6bb0;padding:3px 10px;border-radius:4px;margin-top:4px}
.th{background:var(--t);border:1px dashed var(--c);border-radius:6px;padding:5px 12px;margin-bottom:10px;font-size:13pt}
.q{margin:11px 0 0}.qq{break-after:avoid;background:#fff6e5;border-right:5px solid var(--g);padding:5px 10px;font-weight:bold;border-radius:4px}
.qq .r{display:inline-block;background:var(--g);color:#3a2a00;border-radius:4px;padding:0 7px;margin-left:6px;font-size:11pt;direction:ltr}
.qq.x{background:#eef3ff;border-right-color:#3d5afe}.qq.x .r{background:#3d5afe;color:#fff}
.an{padding:4px 10px 2px 4px;text-align:justify}.an:before{content:"جواب: ";color:var(--c);font-weight:bold}
.sh{text-align:center;background:var(--t);border:1px dashed var(--c);border-radius:5px;margin:5px 28px;padding:3px;line-height:1.9;color:var(--d)}
.top{display:block;text-align:left;font-size:9pt;color:#999;direction:ltr}
ol{margin:3px 0;padding-right:26px}.ol{list-style-type:persian;background:var(--t2);border-radius:6px;border-right:4px solid var(--c);padding:6px 28px 6px 10px}
.kh{border:1.5px solid var(--c);border-radius:8px;padding:10px 16px;background:linear-gradient(var(--t),#fff)}.kh p{text-indent:24px;margin-bottom:8px;line-height:2}
.es p{text-indent:20px;margin-bottom:7px;line-height:1.95}
.rf{background:#fff6e5;border-right:4px solid var(--g);padding:4px 10px;border-radius:4px;font-size:12.5pt;margin-top:8px}
.qa{margin:6px 0;border-right:4px solid var(--c);padding:3px 10px;background:var(--t);border-radius:4px;break-inside:avoid}
.qn{color:var(--c2);font-weight:bold}.qa .q2{font-weight:bold;color:var(--d);margin-bottom:2px}
.ti{background:#fff6e5;border:1px solid var(--g);border-radius:4px;padding:2px 10px;margin:5px 0}
.src{font-size:10.5pt;color:#888}
.contact{background:#fff;color:#1d2433;border-radius:14px;border:3px solid var(--g);position:absolute;top:60mm;right:22mm;left:22mm;padding:12mm 12mm 8mm;text-align:center}
.contact h1{font-size:34pt;color:var(--c)}.contact .nm{font-size:22pt;color:var(--c2);margin:6px 0 12px}
.contact .row{display:flex;justify-content:space-between;align-items:center;border-bottom:1px dashed var(--t2);padding:7px 4px;font-size:15pt}
.contact .row span:first-child{color:var(--c);font-weight:bold}
.ph{background:#fff200;color:#222;padding:0 8px;border-radius:3px;border:1px dashed #b59b00;font-size:13pt}
"""

SVGPAT = ("<svg class='pat' xmlns='http://www.w3.org/2000/svg'><defs><pattern id='p' width='56' height='56' patternUnits='userSpaceOnUse'>"
 "<rect x='14' y='14' width='28' height='28' fill='none' stroke='rgba(255,255,255,.16)' stroke-width='1.2'/>"
 "<rect x='14' y='14' width='28' height='28' transform='rotate(45 28 28)' fill='none' stroke='rgba(255,255,255,.16)' stroke-width='1.2'/>"
 "<circle cx='28' cy='28' r='3' fill='rgba(255,255,255,.12)'/></pattern></defs><rect width='100%' height='100%' fill='url(#p)'/></svg>")

def style(c, c2="#b8336a"): return f"--c:{c};--c2:{c2}"

def badge(tests):
    """tests = list of bank test numbers where this item appeared"""
    n = len(tests)
    if not n: return ""
    ts = "، ".join(un(t) for t in sorted(tests))
    if n >= 2: return f"<span class='bk h'>★★ اہم — آئٹم بینک میں {un(n)} بار (ٹیسٹ {ts})</span>"
    return f"<span class='bk'>★ آئٹم بینک (ٹیسٹ {ts})</span>"
def chipcls(tests): return " hs" if len(tests) >= 2 else (" st" if tests else "")
def mbadge(): return "<span class='mdl'>ماڈل پیپر</span>"

LEGEND = ("<div class='leg'><b>ستاروں کی رہنمائی:</b> یہ نوٹس بورڈ (PECTAA) کے <b>آئٹم بینک</b> (۱۱ ٹیسٹ: ٹیسٹ ۱ تا ۸ مختصر ٹیسٹ اور ٹیسٹ ۹ تا ۱۱ مکمل کتاب کے پرچے) اور ماڈل پیپر سے ملائے گئے ہیں۔ "
 "<span class='bk'>★ آئٹم بینک</span> = ایک بار آیا؛ <span class='bk h'>★★ اہم</span> = دو یا زیادہ بار دہرایا گیا (پہلے تیار کریں)؛ <span class='mdl'>ماڈل پیپر</span> = ماڈل پیپر میں آیا۔</div>")

def cover(num, title, sub, marks, stats, desc, mcount=None, legend=True):
    st = "".join(f"<div class='stat'><b>{un(a)}</b><span>{b}</span></div>" for a, b in stats)
    return f"""<div class='full'>{SVGPAT}<div class='ribbon'>سمارٹ سلیبس {YEAR} &nbsp;•&nbsp; پنجاب بورڈ (PECTAA) &nbsp;•&nbsp; جماعت دہم</div>
<div class='cbox'><div class='qb'><small>سوال نمبر</small><b>{un(num)}</b></div><h1>{title}</h1><h2>{sub}</h2>
<span class='mk'>کل نمبر {un(marks)}</span><span class='mk' style='background:var(--c2)'>اردو برائے جماعت دہم</span>
<div class='stats'>{st}</div><div class='desc'>{desc}</div>
{"<div class='cleg'>★ آئٹم بینک میں آیا ہوا سوال &nbsp;|&nbsp; ★★ دو یا زیادہ بار دہرایا گیا &nbsp;|&nbsp; ماڈل پیپر کا نشان الگ ہے</div>" if legend else ""}</div>
<div class='band'><span>تیار کردہ: {CONTACT['name']}</span><span>مکمل نوٹس بورڈ کے طرزِ پرچہ کے مطابق</span></div></div>"""

def divider(num, title, sub, marks):
    return f"""<div class='full'>{SVGPAT}<div class='ribbon'>سمارٹ سلیبس {YEAR} &nbsp;•&nbsp; اردو برائے جماعت دہم</div>
<div class='big'><div class='n'>{un(num)}</div><h1>سوال نمبر {un(num)}</h1><h2>{title}</h2><span class='pill'>{sub}</span><br><span class='pill'>کل نمبر {un(marks)}</span></div></div>"""

def ph(v, label):
    return E(v) if v else f"<span class='ph'>[{label}]</span>"
def contact_page():
    c = CONTACT
    return f"""<div class='full'>{SVGPAT}<div class='ribbon'>سمارٹ سلیبس {YEAR} &nbsp;•&nbsp; اردو برائے جماعت دہم</div>
<div class='contact'><h1>رابطہ</h1><div class='nm'>{E(c['name'])}</div>
<div class='row'><span>واٹس ایپ</span><span>{ph(c['whatsapp'],'نمبر یہاں لکھیں')}</span></div>
<div class='row'><span>فون</span><span>{ph(c['phone'],'نمبر یہاں لکھیں')}</span></div>
<div class='row'><span>ای میل</span><span style='direction:ltr'>{ph(c['email'],'ای میل یہاں لکھیں')}</span></div>
<div class='row'><span>شہر</span><span>{E(c['city'])}</span></div>
<p style='margin-top:14px;font-size:12.5pt;color:#555;text-align:center'>کسی غلطی کی نشان دہی یا مزید نوٹس کے لیے رابطہ کریں۔ تیاری کے دوران حتمی تصدیق ہمیشہ نصابی کتاب اور استاد کی رہنمائی سے کر لیں۔</p></div>
<div class='band'><span>اللہ تعالیٰ آپ کو امتحان میں کام یابی عطا فرمائے۔ آمین!</span><span>★ دعاؤں میں یاد رکھیں</span></div></div>"""

def hot_table(items):
    """items: [(label, n, anchor)] with n>=2 sorted"""
    if not items: return ""
    r = "".join(f"<tr><td><a href='#{a}'>{E(l)}</a></td><td style='text-align:center'>{un(n)} بار</td></tr>" for l, n, a in items)
    return f"<h2 class='s' style='margin-top:12px'>★★ سب سے زیادہ دہرائے گئے (پہلے یاد کریں)</h2><table class='hot'><tr><th>آئٹم</th><th style='width:24mm'>آئٹم بینک میں</th></tr>{r}</table>"

CSS += """
.sh{display:block;width:fit-content;margin:5px auto 5px;text-align:center;background:var(--c);color:#fff;border-radius:4px;padding:2px 16px;font-size:11.5pt;font-weight:bold}
.sum{margin:9px 0 0;border:1.2px solid var(--c);border-radius:6px;background:var(--t);padding:6px 12px;break-inside:avoid}
.sum b{color:var(--d)} .sum small{color:#666} .sum p{margin:3px 0 0}
.sum.idea{background:color-mix(in srgb,var(--c2) 8%,white);border-color:var(--c2)} .sum.idea b{color:var(--c2)}
"""

CSS += """
.ref{text-align:center;margin:8px 20px;padding:4px 10px;border-right:3px solid var(--c2);border-left:3px solid var(--c2);background:color-mix(in srgb,var(--c2) 6%,white);break-inside:avoid}
.ref .rt{font-size:10.5pt;font-weight:bold;color:var(--c2);margin-bottom:2px}
.poet{margin:6px 0 10px;border:1.2px dashed var(--c);border-radius:6px;padding:5px 12px;background:var(--t);break-inside:avoid}
.poet b{color:var(--c)} .poet p{margin:3px 0 0}
p.mf{margin:2px 0 4px}
"""

CSS += ".hrow{display:flex;justify-content:center;gap:12px;flex-wrap:wrap} .hrow h4{margin:8px 0 4px}"

CSS += """
.ref .rh{display:inline-block;background:var(--c2);color:#fff;border-radius:4px;padding:0 14px;font-size:10.5pt;font-weight:bold;margin-bottom:3px}
.ref .rt{font-size:10.5pt;font-weight:bold;color:var(--c2);margin:2px 0}
.ref .rv{font-size:12.5pt;line-height:1.9}
.sher2{text-align:center;margin:6px 30px 8px;padding:4px 8px;border-bottom:1px solid var(--g);font-size:13pt;line-height:2;color:var(--d)}
"""
