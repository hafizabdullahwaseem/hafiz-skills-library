# -*- coding: utf-8 -*-
"""QA before sending PDFs. Run: python3 kit/check.py   (prints only problems)"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sections as S, q4x
T = lambda a: re.sub("<[^>]+>", "", a)
bad = 0
# 1. underlined words with blank meaning, passages without a reference
for l in S.LESSONS:
    k = l["key"]
    for i, p in enumerate(l["passages"]):
        for w in p["underline"]:
            if not S.meaning_of(w, p["words"]).strip():
                print(f"BLANK MEANING {k} #{i+1}: {w}"); bad += 1
        if not S.q3x.REFS.get((k, i)):
            print(f"NO REFERENCE   {k} #{i+1}"); bad += 1
# 2. Q4 answers outside 25-60 words (lists/poetry excepted by eye)
for n, t, au, s_, qs in S.CH:
    for i, (q, a) in enumerate(qs):
        a = q4x.FIX.get((str(n), i), a); w = len(T(a).split())
        if w < 25 or w > 60: print(f"Q4 LENGTH (advisory, check by eye) {n}.{i} = {w} words: {q[:50]}"); bad += 1
print("warnings from builder:", S.WARN)
print("done, issues:", bad)
