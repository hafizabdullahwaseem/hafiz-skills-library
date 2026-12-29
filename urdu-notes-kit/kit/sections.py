# -*- coding: utf-8 -*-
import sys, glob, json, importlib.util, importlib
import os
KIT = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("URDU_DATA", os.path.join(KIT, "..", "data", "class10"))
sys.path[:0] = [KIT, DATA]
from common import *
from norm import norm
import bank, extra_q4, extra_q6, extra_q7
from data import CH
import q7_data
import q4_heads
import q3x, q4x

STOP = set("کیا کی کے کو میں ہے ہیں سے تھا تھی تھے کا اور نے پر کہ ایک جس کس کون کسے کر کریں لکھیں ہوتا ہوتی ہو گیا تو بھی کیوں سبق".split())
def toks(s, stop=True): return {w for w in norm(s).split() if len(w) > 1 and (not stop or w not in STOP)}
def cov(b, m, stop=True):
    tb, tm = toks(b, stop), toks(m, stop)
    return len(tb & tm) / max(1, len(tb))
WARN = []

# ---------------- load data ----------------
POEMS = []
for f in sorted(glob.glob(os.path.join(DATA, "poems", "p0*.py"))):
    s = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); POEMS.append(m.P)
LES = [("akhlaq", "۳", "akhlaq.json"), ("sirsyed", "۴", "sirsyed.json"), ("kaffara", "۶", "kaffara.json"),
       ("sawere", "۷", "sawere.json"), ("dosti", "۸", "dosti.json"), ("gaon", "۹", "gaon.json")]
LESSONS = []
for k, n, f in LES:
    d = json.load(open(os.path.join(DATA, "lessons", f), encoding="utf-8")); d["key"] = k; d["num"] = n; LESSONS.append(d)
ESS = []
for mod in ["q6_p1", "q6_p2", "q6_p3", "q6_p4", "q6_p5"]:
    ESS += importlib.import_module(mod).E
ESS += extra_q6.E
Q7 = list(q7_data.P) + [dict(title=p["title"], text=p["text"], qa=p["qa"], src=p["src"]) for p in extra_q7.P]
Q7EXTRA_TESTS = [p["tests"] for p in extra_q7.P]

# ---------------- star mapping ----------------
# Q2 shers
SH_T = {}
for t, tests in bank.SHERS:
    best = (0, None)
    for pi, p in enumerate(POEMS):
        for j, a in enumerate(p["ashaar"]):
            c = cov(t, " ".join(a["lines"]), stop=False)
            if c > best[0] + 1e-9: best = (c, (pi, j))
    if best[0] < 0.8:
        # bank item may be two shers (a band) -> match each half separately
        w = t.split(); h = len(w) // 2
        for part in (" ".join(w[:h]), " ".join(w[h:])):
            b2 = (0, None)
            for pi, p in enumerate(POEMS):
                for j, a in enumerate(p["ashaar"]):
                    c = cov(part, " ".join(a["lines"]), stop=False)
                    if c > b2[0] + 1e-9: b2 = (c, (pi, j))
            if b2[0] >= 0.8: SH_T.setdefault(b2[1], set()).update(tests)
            else: WARN.append(f"sher weak {b2[0]:.2f} {part[:25]}")
        continue
    SH_T.setdefault(best[1], set()).update(tests)

# Q3 passages
PK = [("akhlaq", ["سروں پر پرند"], [1]), ("akhlaq", ["اظہار شکر", "توہین"], [11]),
      ("sirsyed", ["بیان سے مفہوم"], [2, 9]), ("sirsyed", ["اس قدر آزادی"], [7]),
      ("kaffara", ["پلند"], [3]), ("kaffara", ["درگت"], [10]),
      ("sawere", ["لالہ جی آدمی بہت شریف"], [4]), ("sawere", ["ارمان انگیز", "زلف جاناں"], [8]), ("sawere", ["خدائی فوج"], [10]),
      ("dosti", ["پھونس"], [5]), ("dosti", ["رات بھر"], [9]),
      ("gaon", ["باری باری گلے"], [6]), ("gaon", ["بڑا فرق"], [11])]
PS_T = {}
for key, phrases, tests in PK:
    L = next(l for l in LESSONS if l["key"] == key); hit = None
    for i, p in enumerate(L["passages"]):
        if any(norm(ph_) in norm(p["text"]) for ph_ in phrases): hit = i; break
    if hit is None: WARN.append(f"passage not found {key} {phrases}")
    else: PS_T.setdefault((key, hit), set()).update(tests)

# Q4 short questions
def ch_lookup(sub):
    for n, t, a, s, qs in CH:
        for i, (q, an) in enumerate(qs):
            if norm(sub) in norm(q): return (n, i)
Q4_T = {}
OVR = {"سید محمد خان کی پیدائش": "ولادت ان کے بھائی", "سرسید بچپن میں کون سے کھیل": "کس قسم کے کھیل"}
extra_q_norm = [norm(x[1]) for x in extra_q4.X]
for t, tests in bank.Q4:
    hit = None
    for k, sub in OVR.items():
        if norm(k) in norm(t): hit = ch_lookup(sub)
    if hit is None:
        best = (0, None)
        for n, ti, a, s, qs in CH:
            for i, (q, an) in enumerate(qs):
                c = cov(t, q)
                if c > best[0]: best = (c, (n, i))
        if best[0] >= 0.75: hit = best[1]
    if hit: Q4_T.setdefault(hit, set()).update(tests)
    else:
        if "لاکھ پردوں" in t: Q4_T.setdefault(("1", 1), set()).update(tests)
        elif not any(cov(t, x[1]) >= 0.55 for x in extra_q4.X): WARN.append("Q4 bank item w/o answer: " + t[:30])
def chap_of(tag):
    m = [("حمد", "1"), ("نعت", "2"), ("اخلاق", "3"), ("سرسیّد", "4"), ("کفّارہ", "6"), ("سویرے", "7"), ("دوستی", "8"), ("میرا گاؤں", "9"),
         ("آدمی نامہ", "13"), ("نمودِ صبح", "14"), ("خطاب", "15"), ("غالب", "17"), ("مومن", "18"), ("حسرت", "19"), ("غزل — مرزا غالب", "17"), ("غزل — مومن", "18"), ("غزل — حسرت", "19")]
    for k, n in m:
        if tag.startswith(k): return n
    WARN.append("no chapter for " + tag)
EXTRA_BY_CH = {}
for x in extra_q4.X: EXTRA_BY_CH.setdefault(chap_of(x[0]), []).append(x)

# Q6 essays & Q7
def ess_tests(title): return sorted({t for k, ts in bank.Q6.items() if norm(k) in norm(title) for t in ts})
MODEL_ESS = ["اطاعت", "جہیز", "فوگ"]
Q7K = [("غزنی", [4]), ("جدوجہد", [5]), ("فاطمہ", [6]), ("کتابوں", [7]), ("ڈراما", [8]), ("سمندر", [10]), ("ہندو", [11]), ("انفرادیت", [3])]
def q7_tests(i, title):
    if i >= len(q7_data.P): return sorted(Q7EXTRA_TESTS[i - len(q7_data.P)])
    return sorted({t for k, ts in Q7K if norm(k) in norm(title) for t in ts})

# ---------------- helpers ----------------
def toc_table(rows, head=("نمبر", "عنوان", "صفحہ")):
    r = "".join(f"<tr><td style='width:12mm;text-align:center'>{un(i)}</td><td><a href='#{a}'>{E(l)}</a>{(' <span class=pv>'+E(s)+'</span>') if s else ''}</td><td class='pgn'>@@PG:{a}@@</td></tr>" for i, (l, a, s) in enumerate(rows, 1))
    return f"<div class='pg'><h2 class='s'>فہرست (کلک کریں)</h2><table class='toc'><tr><th>{head[0]}</th><th>{head[1]}</th><th>{head[2]}</th></tr>{r}</table></div>"
def underline(text, words):
    t = H.escape(text)
    for w in words:
        e = H.escape(w); t = t.replace(e, f"<u>{e}</u>", 1)
    return t
def paras(t): return "".join(f"<p>{H.escape(x)}</p>" for x in t.split("\n\n") if x.strip())
def sec_wrap(sec, html): return f"<div class='sec' style='{style(sec['color'], sec['color2'])}'>{html}</div>"
def mk(num, title, sub, marks, color, color2, stats, desc): return dict(num=num, title=title, sub=sub, marks=marks, color=color, color2=color2, stats=stats, desc=desc, hot=[], toc=[])
def finish(sec, intro, index, body):
    sec["intro"] = intro; sec["index"] = index; sec["body"] = body
    return sec
def hot_sorted(h): return sorted([x for x in h if x[1] >= 2], key=lambda x: -x[1])
HOWTO_HDR = lambda t: f"<div class='pg'><h2 class='s'>{t}</h2>"

# ================= Q2 =================
import importlib.util as _iu
Q2NEW = {}
def _load_q2new():
    import os
    names = ["hamd", "naat", "aadmi", "naumood", "khitab", "ghalib", "momin", "hasrat"]
    for i, nm in enumerate(names):
        f = os.path.join(DATA, "q2new", nm + ".py")
        if os.path.exists(f):
            sp = _iu.spec_from_file_location("q2n_" + nm, f); m = _iu.module_from_spec(sp); sp.loader.exec_module(m); Q2NEW[i] = m.D
_load_q2new()

def refs_html(refs):
    out = ""
    for tag, tx in refs:
        if tag == "شاعر":
            lines = "<br>".join(E(x) for x in tx.split(" / "))
            out += f"<div class='ref'><div class='rh'>حوالہ</div><div class='rt'>بقول شاعر</div><div class='rv'>{lines}</div></div>"
        else:
            kind = "حدیثِ مبارکہ" if tag == "حدیث" else "قرآنِ مجید"
            out += f"<div class='ref'><div class='rh'>حوالہ — {kind}</div><div class='rv'>{E(tx)}</div></div>"
    return out

def new_tashreeh(p, s, nd, k):
    """Headings + tashreeh body by the user's rules (nazm vs ghazal)"""
    h = ""
    if p["kind"].startswith("غزل") or "غزل" in p["poem"]:
        h += f"<div class='hrow'><h4>شاعر کا نام: {E(p['poet'])}</h4><h4>صنفِ ادب: غزل</h4></div><h4>تشریح:-</h4>"
    else:
        h += f"<div class='hrow'><h4>نظم کا عنوان: {E(p['poem'].split(':')[0])}</h4><h4>شاعر کا نام: {E(p['poet'])}</h4></div>"
        if nd.get("mafhoom"): h += f"<h4>مفہوم</h4><p class='mf'>{E(nd['mafhoom'])}</p>"
        h += "<h4>تشریح:-</h4>"
    h += "<div class='sher2'>" + "<br>".join(E(x) for x in s["lines"]) + "</div>" + f"<p>{E(nd['p1'])}</p>" + refs_html(nd.get("refs", [])) + f"<p>{E(nd['p2'])}</p>"
    return h

def build_q2():
    n_all = sum(len(p["ashaar"]) for p in POEMS)
    nstar = len(SH_T); nhot = sum(1 for v in SH_T.values() if len(v) >= 2)
    sec = mk(2, "اشعار کی تشریح", "نظم اور غزل کے اشعار", 10, "#4b2e83", "#c2185b",
             [(n_all, "کل اشعار"), (nstar, "★ آئٹم بینک"), (nhot, "★★ دہرائے گئے")],
             "۵ نظموں اور ۳ غزلوں کے تمام اشعار: معانی، تشریح اور مرکزی خیال")
    hot = []; toc = []; idx = ""; body = ""
    for i, p in enumerate(POEMS, 1):
        a = f"q2p{i}"; toc.append((p["poem"], a, p["poet"]))
        idx += f"<h3 class='ixh'><a href='#{a}'>{E(p['poem'])} — {E(p['poet'])}</a></h3><div>"
        body += f"<div class='pg' id='{a}'><div class='banner'><h2 class='t'>{E(p['poem'])}</h2><div class='a'>{E(p['poet'])}</div></div><div class='th'><span class='lb'>صنف:</span> {E(p['kind'])} &nbsp;|&nbsp; <span class='lb'>مرکزی خیال:</span> {E(p['theme'])}</div>" + (f"<div class='poet'><b>شاعر کے اسلوب کا تعارف (۵ تا ۷ سطر؛ ہر تشریح کے شروع میں لکھیں)</b><p>{E(Q2NEW[i-1]['intro'])}</p></div>" if (i-1) in Q2NEW else "")
        for j, s in enumerate(p["ashaar"]):
            tests = sorted(SH_T.get((i - 1, j), [])); anc = f"q2s{i}_{j+1}"
            unit = "بند" if "مخمس" in p["kind"] else "شعر"
            idx += f"<a class='chip{chipcls(tests)}' href='#{anc}'>{un(j+1)}{' ★' if tests else ''}{'★' if len(tests)>1 else ''}</a>"
            if len(tests) >= 2: hot.append((f"{p['poem'].split(':')[0]} — {unit} {un(j+1)}: {s['lines'][0][:34]}…", len(tests), anc))
            body += f"<div class='ps' id='{anc}'><h3 class='pt'><span class='pn'>{unit} {un(j+1)}</span>{mbadge() if s['model'] else ''}{badge(tests)}</h3><div class='sher'>{'<br>'.join(E(x) for x in s['lines'])}</div><h4>مشکل الفاظ کے معانی</h4><table>"
            body += "".join(f"<tr><td style='width:34%;font-weight:bold;color:#7a1d45'>{E(w)}</td><td>{E(mn)}</td></tr>" for w, mn in s["words"])
            body += ("</table>" + (new_tashreeh(p, s, Q2NEW[i-1]["sher"][j], j) if (i-1) in Q2NEW else f"<h4>تشریح</h4><p>{E(s['tashreeh'])}</p>")) + f"<div class='cn'><span class='lb'>مرکزی خیال:</span> {E(s['central'])}</div></div>"
        idx += "</div>"; body += "</div>"
    intro = HOWTO_HDR("پرچے میں اشعار کی تشریح") + """<table><tr><th>حصہ</th><th>پرچے میں کیا آئے گا</th><th>آپ نے کیا کرنا ہے</th></tr>
<tr><td>حصۂ نظم</td><td>۵ نظموں میں سے ۴ اشعار (ہر نظم سے ایک)</td><td>کوئی <b>۳</b> اشعار کی تشریح</td></tr>
<tr><td>حصۂ غزل</td><td>۳ غزلوں میں سے ۳ اشعار (ہر غزل سے ایک)</td><td>کوئی <b>۲</b> اشعار کی تشریح</td></tr>
<tr><td colspan='2'><b>کل: ۵ اشعار × ۲ نمبر</b></td><td><b>۱۰ نمبر</b></td></tr></table>
<div class='tip'><b>تشریح لکھنے کا طریقہ (۲ نمبر):</b> تقریباً ۵۰ سے ۷۰ الفاظ، چار پانچ سطریں۔ پہلے جملے میں شاعر کا نام اور مرکزی نکتہ لکھیں (\"اس شعر میں شاعر کہتا ہے کہ...\")، پھر مفہوم اپنے الفاظ میں، اور آخر میں شعر کے پیغام یا کسی صنعت (تشبیہ، تلمیح، مبالغہ وغیرہ) کا ایک جملہ لکھیں۔ شعر دوبارہ نقل نہ کریں۔</div>""" + LEGEND + hot_table(hot_sorted(hot)) + toc_table(toc, ("نمبر", "نظم / غزل", "صفحہ")) + "<h2 class='s' style='margin-top:12px'>اشعار کا اشاریہ (نمبر پر کلک کریں)</h2>" + idx + "</div>"
    sec["hot"] = hot_sorted(hot); sec["toc"] = toc
    return finish(sec, intro, "", body)

# ================= Q3 =================
def siyaq_full(p, l, i):
    n = len(l["passages"]); r = i / (n - 1) if n > 1 else 0
    where = "ابتدائی" if r < 1/3 else ("درمیانی" if r < 2/3 else "آخری")
    sy = p["siyaq"].strip()
    if len(sy.split()) < 38:
        sy = f"یہ نثر پارہ {l['author']} کے سبق «{l['lesson']}» سے لیا گیا ہے۔ " + sy
    return sy + f" تشریح طلب اقتباس سبق کے {where} حصے سے لیا گیا ہے۔"


import difflib
MEAN_FIX = {
 "پھینکنا شروع کر دیا": "ڈالنا یا برسانا شروع کر دیا",
 "آئے دن دو چار ہوتے رہتے ہیں": "روزانہ سامنا کرتے رہتے ہیں",
 "عورتوں اور بچوں": "گھر کی خواتین اور چھوٹے بچے",
 "حالات دیکھیں": "صورتِ حال کا جائزہ لیں",
 "مناسب ہوا": "موزوں وقت آ گیا",
 "یکا یک منظر بدل گیا": "اچانک نظارا اور ماحول بدل گیا",
}
def meaning_of(w, words):
    um = {a: b for a, b in words}
    if um.get(w, "").strip(): return um[w]
    if w in MEAN_FIX: return MEAN_FIX[w]
    best = max(words, key=lambda x: difflib.SequenceMatcher(None, w, x[0]).ratio())
    if difflib.SequenceMatcher(None, w, best[0]).ratio() >= 0.5: return best[1]
    return ""

def tash_html(p, k, i):
    t = p['tashreeh']
    for o, n in q3x.CUT.get((k, i), []):
        assert o in t, (k, i, o[:30]); t = t.replace(o, n)
    ps = [x for x in t.split("\n\n") if x.strip()]
    ex = q3x.EXTRA.get((k, i))
    if ex: ps.insert(max(len(ps) - 1, 1), ex)
    rf = refs_html(q3x.REFS.get((k, i), []))
    out = ""
    for j, x in enumerate(ps):
        out += f"<p>{H.escape(x)}</p>"
        if j == 1 or (len(ps) == 1): out += rf
    if len(ps) < 2: pass
    return out

def build_q3():
    tot = sum(len(l["passages"]) for l in LESSONS)
    nstar = len(PS_T)
    sec = mk(3, "نثر پارے کی تشریح", "چھے نثری اسباق", 10, "#0f5c4d", "#b8336a",
             [(tot, "کل نثر پارے"), (len(LESSONS), "نثری اسباق"), (nstar, "★ آئٹم بینک")],
             "اخلاقِ نبوی، سرسیّد کا بچپن، کفّارہ، سویرے جو کل آنکھ میری کھلی، دوستی کا پھل، میرا گاؤں")
    hot = []; toc = []; idx = ""; body = ""
    for l in LESSONS:
        k = l["key"]; a = f"q3L{k}"; toc.append((f"سبق {l['num']}: {l['lesson']}", a, l["author"]))
        idx += f"<h3 class='ixh'><a href='#{a}'>سبق {l['num']}: {l['lesson']}</a></h3><div>"
        body += f"<div class='pg' id='{a}'><div class='banner'><h2 class='t'>سبق {l['num']}: {l['lesson']}</h2><div class='a'>{l['author']}</div></div>"
        for i, p in enumerate(l["passages"]):
            tests = sorted(PS_T.get((k, i), [])); anc = f"q3P{k}_{i+1}"
            model = ("طباع" in norm(p["text"]) and "ذکی" in norm(p["text"]))
            idx += f"<a class='chip{chipcls(tests)}' href='#{anc}'>{un(i+1)}{' ★' if tests else ''}{'★' if len(tests)>1 else ''}</a>"
            if len(tests) >= 2: hot.append((f"{l['lesson']} — نثر پارہ {un(i+1)}", len(tests), anc))
            under = p["underline"]; extra = [w for w in p["words"] if w[0] not in under]; um = {w: mm for w, mm in p["words"]}
            body += f"""<div class='ps' id='{anc}'><h3 class='pt'><span class='pn'>نثر پارہ {un(i+1)}</span>{mbadge() if model else ''}{badge(tests)}<span class='pv'>{H.escape(' '.join(p['text'].split()[:7]))} ...</span></h3>
<div class='box'>{underline(p['text'], under)}</div><div class='hrow'><h4>سبق کا عنوان: {l['lesson']}</h4><h4>مصنف کا نام: {l['author']}</h4></div>
<h4>خط کشیدہ الفاظ کے معانی</h4><table class='ul'><tr><th>لفظ / ترکیب</th><th>معنی</th></tr>"""
            body += "".join(f"<tr><td>{H.escape(w)}</td><td>{H.escape(meaning_of(w, p['words']))}</td></tr>" for w in under) + "</table>"
            if extra: body += "<h4 style='font-size:13pt'>مزید مشکل الفاظ</h4><table class='ex'>" + "".join(f"<tr><td>{H.escape(w)}</td><td>{H.escape(mm)}</td></tr>" for w, mm in extra) + "</table>"
            body += f"<h4>سیاق و سباق</h4><div class='sy'>{paras(siyaq_full(p, l, i))}</div><h4>تشریح:-</h4>{tash_html(p, k, i)}</div>"
        idx += "</div>"; body += "</div>"
    intro = HOWTO_HDR("پرچے میں تشریح لکھنے کا طریقہ") + """<p>پیئرنگ اسکیم کے مطابق چھے نثری اسباق میں سے دو نثر پارے دیے جائیں گے، آپ نے <b>کسی ایک</b> کی تشریح کرنی ہے۔ ہر نثر پارے میں تین الفاظ یا تراکیب خط کشیدہ ہوں گی۔</p>
<table><tr><th>حصہ</th><th>نمبر</th><th>کیا لکھنا ہے</th></tr><tr><td>مصنف کا نام</td><td>۱</td><td>مکمل اور درست نام</td></tr><tr><td>سبق کا عنوان</td><td>۱</td><td>سبق کا درست نام</td></tr>
<tr><td>خط کشیدہ الفاظ کے معانی</td><td>۳</td><td>ہر لفظ یا ترکیب کا معنی (۱+۱+۱)</td></tr><tr><td>تشریح</td><td>۵</td><td>سیاق و سباق کے بعد عبارت کا مطلب اپنے الفاظ میں</td></tr><tr><td colspan='2'><b>کل</b></td><td><b>۱۰ نمبر</b></td></tr></table>
<div class='tip'><b>پیش کش:</b> حوالۂ متن (سبق اور مصنف)، پھر خط کشیدہ الفاظ کے معانی، پھر <b>سیاق و سباق</b> دو تین سطروں میں، اور آخر میں <b>تشریح</b> دو یا تین پیراگراف میں (تقریباً ۱ سے ڈیڑھ صفحہ)۔ عبارت دوبارہ نقل نہ کریں۔</div>
<div class='tip b'><b>اس PDF میں:</b> ہر نثر پارے میں سرخ لکیر والے تین الفاظ وہ ہیں جن کے خط کشیدہ ہونے کا زیادہ امکان ہے، ساتھ مزید مشکل الفاظ بھی ہیں۔ کل نثر پارے: """ + un(tot) + "</div>" + LEGEND + hot_table(hot_sorted(hot)) + toc_table(toc, ("نمبر", "سبق", "صفحہ")) + "<h2 class='s' style='margin-top:12px'>نثر پاروں کا اشاریہ (نمبر پر کلک کریں)</h2>" + idx + "</div>"
    sec["hot"] = hot_sorted(hot); sec["toc"] = toc
    return finish(sec, intro, "", body)

# ================= Q4 =================
ROM = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii"]
def build_q4():
    nq = sum(len(c[4]) for c in CH); nx = len(extra_q4.X)
    nstar = len(Q4_T) + nx
    sec = mk(4, "مختصر سوالات کے جوابات", "ہر سبق کی مشق: سوال نمبر ۱", 10, "#1f5f9e", "#e65100",
             [(len(CH), "اسباق"), (nq + nx, "کل سوالات"), (nstar, "★ آئٹم بینک")],
             "۱۴ اسباق کی مشق کے مختصر سوالات اور بورڈ آئٹم بینک کے اضافی سوالات کے مکمل جوابات")
    hot = []; toc = []; idx = ""; body = ""
    for n, t, au, s_, qs in CH:
        a = f"q4c{n}"; toc.append((f"سبق {un(n)}: {t}", a, au))
        idx += f"<h3 class='ixh'><a href='#{a}'>سبق {un(n)}: {t}</a></h3><ol style='margin:0;padding-right:24px;font-size:12pt;line-height:1.5'>"
        body += f"<div class='pg' id='{a}'><div class='banner'><div style='display:flex;align-items:center'><div class='no'>{un(n)}</div><h2 class='t'>{t}</h2></div><div class='a'>{au}</div></div><div style='color:var(--c2);margin:0 2px 8px'>{s_} — مختصر سوالات کے جوابات</div>"
        for i, (q, an) in enumerate(qs):
            tests = sorted(Q4_T.get((n, i), [])); qa = f"q4q{n}_{i}"
            idx += f"<li><a href='#{qa}'>{q}</a>{(' ' + ('★★' if len(tests)>1 else '★')) if tests else ''}</li>"
            if len(tests) >= 2: hot.append((f"{t}: {q[:46]}", len(tests), qa))
            body += f"<div class='q' id='{qa}'><h3 class='qq'><span class='r'>{ROM[i]}</span>{q}{badge(tests)}</h3><div class='sh'>{E(q4_heads.H[f'{n}.{i}'])}</div><div class='an'>{q4x.FIX.get((str(n), i), an)}</div></div>"
        for k, x in enumerate(EXTRA_BY_CH.get(n, [])):
            qa = f"q4x{n}_{k}"; tests = sorted(x[3]); r = ROM[len(qs) + k] if len(qs) + k < len(ROM) else str(len(qs) + k + 1)
            idx += f"<li><a href='#{qa}'>{E(x[1])}</a> {'★★' if len(tests)>1 else '★'} <span class='pv'>(اضافی)</span></li>"
            if len(tests) >= 2: hot.append((f"{t}: {x[1][:46]}", len(tests), qa))
            body += f"<div class='q' id='{qa}'><h3 class='qq x'><span class='r'>{r}</span>{E(x[1])}<span class='mdl' style='background:#3d5afe'>آئٹم بینک — اضافی سوال</span>{badge(tests)}</h3><div class='sh'>{E(q4_heads.X[extra_q4.X.index(x)])}</div><div class='an'>{x[2]}</div></div>"
        idx += "</ol>"; body += "</div>"
    intro = HOWTO_HDR("پرچے میں مختصر سوالات") + """<div class='tip'>پرچے میں ۸ مختصر سوالات دیے جائیں گے، ان میں سے <b>کوئی ۵</b> حل کرنے ہیں (۵ × ۲ = ۱۰ نمبر)۔ ہر جواب ۳ سے ۴ سطروں (تقریباً ۳۰ سے ۶۰ الفاظ) میں لکھیں۔</div>
<table><tr><th>اصول</th><th>کیا کرنا ہے</th></tr>
<tr><td>سوال لکھیں</td><td>جواب سے پہلے سوال نمبر کے ساتھ سوال پورا نقل کریں، اور اس کے نیچے مختصر عنوان درمیان میں لکھیں۔</td></tr>
<tr><td>پورا جملہ</td><td>جواب کا آغاز سوال کے الفاظ دہرا کر کریں (مثلاً \"مصنف نے ... سے درخواست کی تھی\")، صرف ایک لفظ کا جواب نہ لکھیں۔</td></tr>
<tr><td>صرف پوچھی بات</td><td>پہلے جملے میں سیدھا جواب، دوسرے میں ایک وجہ یا مثال۔ سبق کے لمبے پیراگراف ہو بہو نقل نہ کریں۔</td></tr>
<tr><td>فہرست والے سوال</td><td>جہاں نام، اجزا یا اقسام پوچھے جائیں وہاں نمبر وار فہرست لکھیں، ہر نکتے کے ساتھ ایک مختصر جملہ۔</td></tr>
<tr><td>وضاحت / فرق</td><td>پہلے ایک جملے میں تعریف، پھر مثال یا سبق کا حوالہ، جہاں مناسب ہو شعر یا آیت درمیان میں۔</td></tr>
<tr><td>صفائی</td><td>ہر جواب کے بعد چھوٹی لکیر کھینچیں؛ کلیدی لفظ، نام اور اشعار نیلے مارکر سے نمایاں کریں۔</td></tr></table>
<div class='tip b'><b>پیٹرن:</b> نہم اور دہم میں ۸ سوال دیے جاتے ہیں، ۵ حل کرنے ہیں، ہر ایک ۲ نمبر کا؛ طوالت کی کوئی سرکاری حد نہیں، اس لیے ۳ سے ۴ سطریں محفوظ ہیں (وفاقی بورڈ کی رہنمائی: کم از کم ۴ سطریں)۔</div>
<div class='tip b'><b>اس PDF میں:</b> ہر سبق کی مشق کے سوال نمبر ۱ کے تمام جوابات ہیں۔ ساتھ <span class='mdl' style='background:#3d5afe'>آئٹم بینک — اضافی سوال</span> کے نشان والے وہ سوالات بھی ہیں جو بورڈ کے آئٹم بینک میں آئے لیکن مشق کے سوال نمبر ۱ میں نہیں تھے۔</div>""" + LEGEND + hot_table(hot_sorted(hot)) + toc_table(toc, ("نمبر", "سبق", "صفحہ")) + "<h2 class='s' style='margin-top:12px'>سوالات کا فوری اشاریہ (سوال پر کلک کریں)</h2>" + idx + "</div>"
    sec["hot"] = hot_sorted(hot); sec["toc"] = toc
    return finish(sec, intro, "", body)

# ================= Q5 =================
def build_q5():
    sec = mk(5, "سبق کا خلاصہ", "چھے نثری اسباق", 5, "#c4601d", "#1565c0",
             [(len(LESSONS), "اسباق"), (sum(1 for k in bank.Q5), "★ آئٹم بینک"), (sum(1 for v in bank.Q5.values() if len(v) >= 2), "★★ دہرائے گئے")],
             "چھے نثری اسباق کے خلاصے، ہر ایک تقریباً ایک سے ڈیڑھ صفحہ")
    hot = []; toc = []; body = ""
    for l in LESSONS:
        k = l["key"]; a = f"q5K{k}"; tests = sorted(bank.Q5[k]); toc.append((f"خلاصہ سبق {l['num']}: {l['lesson']}", a, l["author"]))
        if len(tests) >= 2: hot.append((f"خلاصہ: {l['lesson']}", len(tests), a))
        model = k in ("kaffara", "dosti")
        body += f"<div class='pg' id='{a}'><div class='banner'><h2 class='t'>خلاصہ سبق {l['num']}: {l['lesson']}</h2><div class='a'>{l['author']}</div></div><p style='margin-bottom:8px'>{mbadge() if model else ''}{badge(tests)}</p><div class='kh'>{paras(l['khulasa'])}</div><p style='color:#888;font-size:11pt;margin-top:6px'>الفاظ: تقریباً {un(len(l['khulasa'].split()))}</p></div>"
    intro = HOWTO_HDR("خلاصہ لکھنے کا طریقہ") + """<p>پرچے میں دو نثری اسباق (۲ میں سے ۱) دیے جائیں گے، آپ نے <b>کسی ایک</b> کا خلاصہ لکھنا ہے (۵ نمبر)۔ ماڈل پیپر میں: <b>کفّارہ</b> اور <b>دوستی کا پھل</b>۔</p>
<div class='tip'><b>طوالت:</b> تقریباً ۲۵۰ سے ۳۰۰ الفاظ، یعنی پرچے کا ایک سے ڈیڑھ صفحہ۔</div>
<div class='tip'><b>انداز:</b> اپنے الفاظ میں، واقعات کی ترتیب سے، ماضی کے صیغے میں۔ مکالمے، اشعار یا لمبے اقتباسات نقل نہ کریں۔ آخر میں سبق کا مرکزی پیغام ایک دو جملوں میں لکھیں۔</div>
<div class='tip b'><b>عنوان:</b> سب سے اوپر \"خلاصہ سبق: ...\" لکھ کر مصنف کا نام بھی لکھ دیں۔</div>""" + LEGEND + hot_table(hot_sorted(hot)) + toc_table(toc, ("نمبر", "سبق", "صفحہ")) + "</div>"
    sec["hot"] = hot_sorted(hot); sec["toc"] = toc
    return finish(sec, intro, "", body)

# ================= Q6 =================
def build_q6():
    nstar = sum(1 for e in ESS if ess_tests(e["title"]))
    sec = mk(6, "مضمون نویسی", "کتاب «اردو قواعد و انشا» ص ۱۰۵–۱۴۵", 15, "#a3262a", "#00695c",
             [(len(ESS), "کل مضامین"), (nstar, "★ آئٹم بینک"), (3, "ماڈل پیپر")],
             "خاکہ، تمہید، مرکزی نکات، حوالے اور خاتمہ کے ساتھ مکمل مضامین")
    hot = []; toc = []; body = ""
    for i, e in enumerate(ESS, 1):
        a = f"q6M{i}"; tests = ess_tests(e["title"]); model = any(norm(k) in norm(e["title"]) for k in MODEL_ESS)
        toc.append((e["title"], a, e["tag"]))
        if len(tests) + (1 if model else 0) >= 2: hot.append((e["title"], len(tests) + (1 if model else 0), a))
        body += f"<div class='pg' id='{a}'><div class='banner'><h2 class='t'>{E(e['title'])}</h2><div class='a'>{E(e['tag'])}</div></div><p style='margin-bottom:6px'>{mbadge() if model else ''}{badge(tests)}</p><h4>خاکہ</h4><ol class='ol'>" + "".join(f"<li>{E(o)}</li>" for o in e["outline"]) + "</ol><h4>مضمون</h4><div class='es'>"
        body += "".join(f"<p>{E(part)}</p>" for p in e["paras"] for part in p.split("\n")) + "</div><div class='rf'><b>حوالے:</b> " + "، ".join(E(r) for r in e["refs"]) + "</div></div>"
    intro = HOWTO_HDR("مضمون لکھنے کا طریقہ") + """<p>پرچے میں کتاب (ص ۱۰۵ تا ۱۴۵) کے عنوانات میں سے تین عنوان دیے جائیں گے، آپ نے کسی ایک پر مضمون لکھنا ہے (۱۵ نمبر)۔ ماڈل پیپر میں: <b>اطاعتِ والدین، جہیز ایک لعنت، فوگ اور سموگ</b>۔</p>
<table><tr><th>حصہ</th><th>کیا لکھنا ہے</th></tr><tr><td>خاکہ</td><td>مضمون کے شروع میں ۵ سے ۷ نکات (یہی نکات آگے ترتیب سے لکھنے ہیں)</td></tr><tr><td>تمہید</td><td>موضوع کا تعارف، ۳–۴ سطریں</td></tr><tr><td>مرکزی حصہ</td><td>ہر نکتے پر ایک پیراگراف، آیت، حدیث یا شعر کے حوالے کے ساتھ</td></tr><tr><td>خاتمہ</td><td>نتیجہ، پیغام یا دعا</td></tr><tr><td>زبان و بیان</td><td>درست املا، صاف جملے، رموزِ اوقاف</td></tr></table>
<div class='tip'><b>طوالت:</b> پرچے میں مضمون تقریباً ۲ صفحے (۳۰۰ سے ۴۰۰ الفاظ) کا لکھیں۔ اس PDF کے مضامین تفصیلی ہیں؛ ہر پیراگراف کا پہلا جملہ اس کا مرکزی خیال ہے، وقت کم ہو تو وہی جملے اور حوالے لکھ دیں۔</div>
<div class='tip b'><b>حوالے یاد کریں:</b> ہر مضمون کے آخر میں قرآنی، حدیثی اور شعری حوالے الگ لکھے ہیں۔ ایک آیت، حدیث یا شعر ضرور لکھیں۔ ★ والے عنوانات بورڈ کے آئٹم بینک میں آ چکے ہیں اور آخری تین مضامین (دہشت گردی، زمینی آلودگی، اردو ہے جس کا نام) صرف آئٹم بینک سے لیے گئے ہیں۔</div>""" + LEGEND + hot_table(hot_sorted(hot)) + toc_table(toc, ("نمبر", "عنوان", "صفحہ")) + "</div>"
    sec["hot"] = hot_sorted(hot); sec["toc"] = toc
    return finish(sec, intro, "", body)

# ================= Q7 =================
import q7n_a, q7n_b, q7n_c, q7n_fix
Q7N = {}
for _m in (q7n_a, q7n_b, q7n_c): Q7N.update(_m.N)
for _i, _s in q7n_fix.FIX.items(): Q7N[_i]["summary"] = _s
def build_q7():
    sec = mk(7, "تفہیمِ عبارت", "عبارت پر پانچ سوالات", 10, "#2e7d32", "#6a1b9a",
             [(len(Q7), "عبارات"), (sum(1 for i, p in enumerate(Q7) if q7_tests(i, p["title"])), "★ آئٹم بینک"), (5, "سوالات × ۲ نمبر")],
             "ہر عبارت کے عنوان، پانچوں سوالات کے ذیلی عنوان کے ساتھ جوابات، خلاصہ اور مرکزی خیال")
    hot = []; toc = []; body = ""
    for i, p in enumerate(Q7, 1):
        n = Q7N[i - 1]
        a = f"q7E{i}"; tests = q7_tests(i - 1, p["title"]); model = "زبانوں کے خاندان" in p["title"]
        toc.append((p["title"], a, p["src"]))
        if len(tests) + (1 if model else 0) >= 2: hot.append((p["title"], len(tests) + (1 if model else 0), a))
        wc = len(p["text"].split()); sw = len(n["summary"].split())
        titles = "".join(f"<span class='chip'>{E(t)}</span>" for t in n["titles"])
        body += f"<div class='pg' id='{a}'><div class='banner'><h2 class='t'>عبارت {un(i)}</h2><div class='a'>{E(p['src'])}</div></div><p style='margin-bottom:6px'>{mbadge() if model else ''}{badge(tests)}</p><div class='box'>{paras(p['text'].replace(chr(10), chr(10)*2))}</div><div class='ti'><span class='lb'>عنوان (۲ سے ۳ میں سے لکھیں):</span> {titles}</div><h4>سوالات و جوابات</h4>"
        for k, ((q, _old), (hd, an)) in enumerate(zip(p["qa"], n["ans"]), 1):
            body += f"<div class='qa'><div class='q2'><span class='qn'>({un(k)})</span> {E(q)}</div><div class='sh'>{E(hd)}</div><div><p>{E(an)}</p></div></div>"
        body += f"<div class='sum'><b>خلاصہ</b> <small>(عبارت کے {un(wc)} الفاظ کا تقریباً ایک تہائی، {un(sw)} الفاظ)</small><p>{E(n['summary'])}</p></div><div class='sum idea'><b>مرکزی خیال</b> <small>(ڈیڑھ سے دو سطر)</small><p>{E(n['idea'])}</p></div></div>"
    intro = HOWTO_HDR("تفہیمِ عبارت حل کرنے کا طریقہ") + """<p>پرچے میں ایک عبارت اور اس کے پانچ سوالات ہوں گے۔ پانچوں حل کرنے ہیں، ہر سوال کے ۲ نمبر (کل ۱۰)۔</p>
<div class='tip'><b>حل کرنے کے مراحل:</b> (۱) پہلے عبارت ایک دو بار پڑھیں اور مرکزی موضوع سمجھیں۔ (۲) جواب <b>اپنے الفاظ میں</b> لکھیں، عبارت کا جملہ ہو بہو نقل نہ کریں، ایسا کرنے سے آدھے نمبر تک کٹ سکتے ہیں۔ (۳) صرف عبارت کی معلومات پر رہیں، باہر کی بات یا ذاتی رائے نہ لکھیں۔ (۴) ہر جواب ۲ سے ۳ سطر کا ہو، ایک سطر یا ایک لفظ کا نہیں۔ (۵) جواب عام طور پر عبارت کی ترتیب سے آتے ہیں: پہلا سوال اوپر، دوسرا درمیان میں۔ اگر ایک سطر میں نہ ملے تو پوری عبارت کے تاثر سے سمجھیں۔</div>
<div class='tip b'><b>بدل کر لکھنے کے طریقے:</b> (۱) پہلے خیال سمجھیں، پھر اسے ایسے بیان کریں جیسے دوست کو سمجھا رہے ہوں۔ (۲) الفاظ کی جگہ ہم معنی الفاظ لائیں (جیسے جدوجہد ← کوشش، رقابت ← حسد) اور جملے کی ترتیب بدلیں۔ (۳) جواب کے آخر میں عبارت کے مطابق وجہ یا نتیجہ ایک جملے میں جوڑ دیں۔ (۴) جواب کا آغاز "اس"، "ان" یا "وہ" سے نہ کریں، موضوع کا نام لیں۔</div>
<div class='tip'><b>پرچے کی ترتیب (پورے ۱۰ نمبر کے لیے):</b> سب سے اوپر نمایاں عنوان <b>«سوال نمبر ۷: تفہیمِ عبارت»</b> لکھیں۔ ہر جواب سے پہلے چھوٹا ذیلی عنوان دیں (جیسے <u>مقابلے کا مقصد</u>، <u>برف کے کیڑے سے مراد</u>) اور جوابات ۱ سے ۵ تک ترتیب سے لکھیں۔</div>
<div class='tip b'><b>عنوان:</b> ۲ سے ۳ عنوان لکھیں، ہر ایک ۱ سے ۳ الفاظ کا۔ عنوان جملہ نہیں ہوتا اور مبہم نہیں ہوتا (جیسے "سبق آموز کہانی" نہیں)۔ اگر سمجھ نہ آئے تو عبارت کی پہلی اور آخری سطر دیکھیں اور بار بار آنے والے کلیدی الفاظ تلاش کریں۔<br><b>خلاصہ</b> (اگر پوچھا جائے): عبارت کے الفاظ کا تقریباً ایک تہائی، مثلاً ۱۲۰ الفاظ کی عبارت کا تقریباً ۴۰ الفاظ۔ ہر سطر سے ایک دو کلیدی الفاظ یا خیال لیں، لمبے جملے مختصر کریں، مثالیں اور اقتباسات چھوڑ دیں اور سب کو ایک چھوٹے پیراگراف میں جوڑ دیں۔<br><b>مرکزی خیال</b> (اگر پوچھا جائے): ڈیڑھ سے دو سطر میں مصنف کا بنیادی پیغام، ثانوی تفصیل کے بغیر۔</div>
<div class='tip'><b>اس PDF میں:</b> کتاب کی ۱۲ عبارات (چھے حل شدہ اور چھے مشق کی) اور آئٹم بینک کی تین اضافی عبارات (غالب کی مکتوب نگاری، چاند بی بی کی جرأت، مولانا حالی کی انصاف پسندی)۔ ہر عبارت کے ساتھ ۳ عنوان، پانچوں سوالات کے ذیلی عنوان والے جوابات، خلاصہ اور مرکزی خیال دیا ہے۔ جن عبارات کے جوابات کتاب میں نہیں تھے، وہ میں نے عبارت سے لکھے ہیں۔</div>""" + LEGEND + hot_table(hot_sorted(hot)) + toc_table(toc, ("نمبر", "موضوع", "صفحہ")) + "</div>"
    sec["hot"] = hot_sorted(hot); sec["toc"] = toc
    return finish(sec, intro, "", body)

def build_all():
    return [build_q2(), build_q3(), build_q4(), build_q5(), build_q6(), build_q7()]
if __name__ == "__main__":
    S = build_all()
    print("WARN:", *WARN, sep="\n  ")
    for s in S: print(s["num"], s["title"], len(s["body"]), "hot:", len(s["hot"]), [(h[0][:20], h[1]) for h in s["hot"]][:4])
