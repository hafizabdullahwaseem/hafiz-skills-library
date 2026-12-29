# urdu-notes-kit

Reusable code that builds the Urdu board-exam notes PDFs (cover, contents, star tables, contact page, one PDF per question plus a complete PDF). First built for **Urdu Class 10, Punjab Board, 2027**. The goal: next time only the *data* is written; the layout, rendering and checks are already here, which saves most of the tokens spent on boilerplate.

## Layout
```
kit/                code (class independent as far as possible)
  common.py         CSS, cover / divider / contact page, badges, reference box
  sections.py       one builder per question (build_q2 ... build_q7), star mapping
  make_all.py       renders PDFs: python3 kit/make_all.py <2|3|4|5|6|7|all>
  check.py          QA: blank meanings, missing references, Q4 answer lengths
  norm.py           text normaliser for matching against the item bank
data/class10/       content for Class 10 (replace/copy this folder for another class)
  lessons/*.json    prose lessons: passages, underlined words, siyaq, tashreeh, khulasa
  poems/p0*.py      poems and ghazals (words, meanings, old-format tashreeh)
  q2new/*.py        new-format poetry tashreeh (title, poet, intro, shers, references)
  q3x.py            Q3 overlay: REFS (references), EXTRA (extra paragraph), CUT
  q4x.py            Q4 overlay: FIX[(lesson, index)] = replacement answer
  data.py           Q4 exercise questions and answers per lesson
  q6_p1..5.py       essays;  q7_data.py, extra_q7.py, q7n_*.py  Tafheem e ibarat passages
  bank.py           item-bank test mapping (stars); extra_q4/6/7.py bank extras
```

## Run
```
python3 kit/make_all.py all          # the Complete PDF into ./out  (URDU_OUT=/path to change)
python3 kit/make_all.py 4            # one question only (run 2..7 for the six separate PDFs)
python3 kit/check.py                 # QA, prints only problems
```
Environment variables: `URDU_DATA` (data folder, default `data/class10`), `URDU_OUT` (output folder, default `./out`).

## Needs
Python 3 with `playwright` (Chromium installed) and `pypdf`; the FreeSerif font at `/usr/share/fonts/truetype/freefont/`. No network is needed to render.

## For a new class or subject
1. Get the paper pattern first.
2. Copy `data/class10` to `data/classNN`, replace content module by module, keep the field names.
3. Edit the question list, marks and texts in `kit/sections.py` to the new pattern (strings like "۸ سوال، ۵ حل کرنے ہیں" live in each `build_qN` intro).
4. `URDU_DATA=data/classNN python3 kit/make_all.py all`, then `python3 kit/check.py`.

Verify every ayat, hadith and verse reference against the textbook before printing: several were written from memory.
