# -*- coding: utf-8 -*-
import asyncio, re, sys, os, subprocess
from playwright.async_api import async_playwright
import sections as S
from common import *
def pagecss():
    cols = {s["num"]: s["color"] for s in SECS}; cols["sm"] = "#1b2a5e"
    out = ""
    for k, c in cols.items():
        out += ("@page s%s{size:A4;margin:17mm 13mm 17mm 13mm;"
                "@top-center{content:'';width:100%%;height:3mm;background:%s;margin-top:-6mm}"
                "@bottom-center{content:'اردو دہم • سمارٹ سلیبس ۲۰۲۷   |   صفحہ ' counter(page, persian);font-family:FreeSerif;font-size:9.5pt;color:%s;border-top:1.2px solid %s;padding-top:2mm;width:100%%;text-align:center}}\n" % (k, c, c, c))
    return out
OUT = os.environ.get("URDU_OUT", os.path.join(os.getcwd(), "out")) + "/"; os.makedirs(OUT, exist_ok=True)
SECS = S.build_all()
NAMES = {2: "Q2 Ashaar Ki Tashreeh", 3: "Q3 Nasr Tashreeh", 4: "Q4 Short Questions", 5: "Q5 Khulasa", 6: "Q6 Mazmoon", 7: "Q7 Tafheem e Ibarat"}

def wrap(inner, c="#1b2a5e", c2="#c2185b"):
    return f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{CSS}{pagecss()}</style></head><body><div class='sec' style='{style(c, c2)};page:sm'>{inner}</div></body></html>"

def sec_html(s, with_cover=True):
    h = f"<div class='sec' style='{style(s['color'], s['color2'])};page:s{s['num']}'>"
    h += (cover(s["num"], s["title"], s["sub"], s["marks"], s["stats"], s["desc"]) if with_cover else divider(s["num"], s["title"], s["sub"], s["marks"]))
    h += s["intro"] + s["index"] + s["body"] + "</div>"
    return h

def master_toc():
    rows = "".join(f"<tr><td style='width:14mm;text-align:center'><b>{un(s['num'])}</b></td><td><a href='#sec{s['num']}'>{s['title']}</a> <span class=pv>{s['sub']}</span></td><td style='text-align:center'>{un(s['marks'])} نمبر</td><td class='pgn'>@@PG:sec{s['num']}@@</td></tr>" for s in SECS)
    t = f"<div class='pg'><h2 class='s'>مکمل فہرست</h2><table class='toc'><tr><th>سوال</th><th>عنوان</th><th>نمبر</th><th>صفحہ</th></tr>{rows}</table>"
    t += LEGEND
    allhot = []
    for s in SECS:
        for l, n, a in s["hot"]: allhot.append((f"سوال {un(s['num'])}: {l}", n, a))
    allhot.sort(key=lambda x: -x[1])
    t += hot_table(allhot[:40]) + "</div>"
    return t

def master_cover():
    stats = [(sum(len(s["toc"]) for s in SECS), "عنوانات/اسباق"), (6, "سوالات"), (sum(len(s["hot"]) for s in SECS), "★★ اہم")]
    return cover("2 تا 7", "مکمل نوٹس", "اردو دہم — سوال ۲ تا ۷ (ایم سی کیوز کے علاوہ)", 60, stats,
                 "اشعار، نثر پارے، مختصر سوالات، خلاصہ، مضمون نویسی اور تفہیمِ عبارت — بورڈ کے آئٹم بینک اور ماڈل پیپر کے نشانات کے ساتھ")

def sec_with_id(s, with_cover):
    return f"<div id='sec{s['num']}'></div>" + sec_html(s, with_cover)

def fill_pages(html, pages):
    return re.sub(r"@@PG:([^@]+)@@", lambda m: str(pages.get(m.group(1), "")) and un(pages[m.group(1)]) or "", html)

def footer(c):
    return f"<div style='width:100%;font-family:FreeSerif;font-size:9pt;color:#fff;background:{c};padding:2px 12mm;display:flex;justify-content:space-between;direction:rtl;-webkit-print-color-adjust:exact'><span>اردو دہم • سمارٹ سلیبس ۲۰۲۷</span><span class='pageNumber'></span></div>"
def header(c):
    return f"<div style='width:100%;height:5px;background:{c};-webkit-print-color-adjust:exact'></div>"

async def render(html, path, c):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.set_content(html, wait_until="load"); await pg.wait_for_timeout(500)
        await pg.pdf(path=path, prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
        await b.close()

def dest_pages(path):
    from pypdf import PdfReader
    r = PdfReader(path); out = {}
    try:
        for name, d in r.named_destinations.items():
            out[str(name).lstrip("/")] = r.get_destination_page_number(d) + 1
    except Exception as e: print("dest err", e)
    return out

def build(html_fn, path, c):
    html = html_fn({})
    tmp = path + ".tmp.pdf"
    asyncio.run(render(fill_pages(html, {}), tmp, c))
    pages = dest_pages(tmp); print(os.path.basename(path), "dests:", len(pages))
    if pages:
        asyncio.run(render(fill_pages(html, pages), path, c))
    else:
        os.replace(tmp, path); return
    os.remove(tmp)

def run(which):
    if which == "all":
        h = lambda pg: wrap(master_cover() + master_toc() + "".join(sec_with_id(s, False) for s in SECS) + contact_page())
        build(h, OUT + "Urdu 10th - 00 Complete Notes (All Questions).pdf", "#1b2a5e")
    else:
        s = [x for x in SECS if x["num"] == which][0]
        h = lambda pg: f"<!doctype html><html lang='ur' dir='rtl'><head><meta charset='utf-8'><style>{CSS}{pagecss()}</style></head><body>{sec_html(s)}{'<div class=sec style=' + chr(34) + style(s['color'], s['color2']) + chr(34) + '>' + contact_page() + '</div>'}</body></html>"
        build(h, OUT + f"Urdu 10th - {NAMES[which]}.pdf", s["color"])
if __name__ == "__main__":
    for w in sys.argv[1:]: run(int(w) if w.isdigit() else w)
