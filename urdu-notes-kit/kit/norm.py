# -*- coding: utf-8 -*-
import re, difflib
DIAC = re.compile("[\u064b-\u065f\u0670\u06d6-\u06ed\u0640]")
def norm(s):
    s = DIAC.sub("", s)
    s = s.replace("ي","ی").replace("ى","ی").replace("ك","ک").replace("ہ","ہ").replace("ھ","ہ").replace("ۂ","ہ").replace("ۃ","ہ").replace("ے","ی").replace("ئ","ی").replace("أ","ا").replace("آ","ا").replace("ؤ","و").replace("ٰ","")
    s = re.sub(r"[^\w\s]", " ", s)
    s = re.sub(r"[\d۰-۹a-zA-Z_]", "", s)
    s = s.replace("ﷺ","")
    return re.sub(r"\s+"," ",s).strip()
def sim(a,b): return difflib.SequenceMatcher(None,norm(a),norm(b)).ratio()
