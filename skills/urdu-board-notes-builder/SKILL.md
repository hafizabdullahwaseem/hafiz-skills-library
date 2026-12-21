---
name: "urdu-board-notes-builder"
description: "Build Urdu-language board-exam notes PDFs (per question type, plus one combined PDF) from textbook PDFs, pairing scheme, model paper and board item bank, with star marks."
---

# Urdu board-exam notes builder

Use when the user (Hafiz Abdullah Waseem, Pakistan) sends textbook chapters and wants exam notes as professional Urdu PDFs. First built for Urdu Class 10 (Punjab Board, PECTAA Smart Syllabus 2027); reuse for any subject or class.

## Step 0: the paper pattern comes first
Every class and subject has its own paper pattern (9th differs from 10th: question types, marks, choices). **Do not assume the Class 10 Urdu pattern below.** The user will give the paper pattern first (text or PDF); ask for it if it has not come yet. Build the notes to that pattern: one notes PDF per paper question, with the marks, choice rules and answer length the pattern states. Then take the books/chapters one by one, asking for PDFs as needed.

## Standing rules (from the user)
- Reply in Urdu, short and direct. Do the work, do not suggest it. After finishing: one-two sentence outcome, list of things to verify, one next step.
- **Never use sub-agents.** Work step by step, one lesson / one item at a time, saving each to a file before moving on.
- Deliver PDFs with SendUserFile. Do not paste URLs. File names: letters, digits, spaces and `. _ -` only.
- Where something is unreadable or unknown (scan blur, contact details), show an explicit highlighted placeholder (yellow box) and tell the user; never guess silently.
- Free plan: no network in Bash, no pip/npm installs. No Nastaliq font; use FreeSerif (Naskh) and say so once.

## Inputs
**Required:** the paper pattern and the textbook chapter PDFs (scans: the text layer is often garbled, so check with pdftotext first, otherwise render pages to PNG with pdftoppm -r 170..210 and read crops visually, 3-4 crops per page).

**Optional: use each only if the user provides it; if not provided, skip that step silently and do not ask for it.** They stay part of the procedure and switch on when the file arrives:
- Smart Syllabus (PECTAA): compare with the lessons sent; report deleted, missing or extra lessons.
- Pairing scheme: marks and question types per paper question; which items the paper may choose from.
- Model paper: mark the items that appeared with a model-paper badge.
- Board item bank (PECTAA Student Preparation Item Bank, past/practice tests): enables the item-bank analysis and stars (process steps 5-6). Without it: no stars and no bank-extra items.
- Extra books (e.g. grammar book for essays and comprehension passages).

## Question types and how to answer (reference: the Urdu Class 10 pattern used before; follow the user's current pattern instead if it differs)
- **Q2 Ashaar tashreeh (10)**: every sher of each nazm/ghazal: difficult words with meanings, tashreeh ~60-75 words, markazi khayal; theme of whole poem at start. Paper asks 3 of 4 nazm shers + 2 of 3 ghazal shers, 2 marks each.
- **Q3 Nasr tashreeh (10)**: split each prose lesson into passages the paper could pick (marks: author 1 + lesson 1 + 3 underlined words with meanings + tashreeh 5). Per passage: 3 likely underlined words with meanings, other hard words, siyaq o sabaq, tashreeh (~100-140 words, longer for early lessons ~200-240).
- **Q4 Short questions (10)**: answers to the exercise Q1 of every lesson, from the lesson text (with the relevant verse where needed).
- **Q5 Khulasa (5)**: ~300-360 words per prose lesson, plus guidance on how to write it.
- **Q6 Essay (15)**: outline, introduction, main points, conclusion, ayat/hadith/sher references. Book essays ~500-1100 words; tell the student to write 300-400 words using the first sentence of each paragraph. Essays absent from the book (e.g. جہیز) are written from own knowledge and flagged.
- **Q7 Tafheem e ibarat (10)**: each passage with a title and 5 answered questions; if the book gives no answers (practice passages), write them from the passage only.
- Q1 MCQs are skipped unless asked.

## Process (one step per lesson)
1. Task list; state the plan in one sentence; start at once (ask only if the format or scope is truly ambiguous).
2. Read one lesson, write its data file (JSON or Python module): lesson, author, passages[{text, underline[3 words, each must occur in text], words, siyaq, tashreeh}], khulasa. Validate by script (underlined words occur in text, word counts) right after writing.
3. Fix scan-garbled phrases using context; list every doubtful spot for the user to check against the book. Quote facts/dates only from the book; leave a number out if it is unclear.
4. Repeat lesson by lesson. After each lesson give a 2-3 line status.
5. Item-bank analysis (only if the bank was provided): read the bank visually, transcribe every test into a notes file (test number, Q2 shers, Q3 passages, Q4 questions, Q5 lessons, Q6 titles, Q7 passages). Match against own notes by token coverage on normalised text (strip diacritics; unify ی/ے, ہ/ھ, ک/گ forms). Bands of two shers may need half-and-half matching. Bank items not in the notes get new answers (extra short questions, extra comprehension passages, extra essays), tagged "آئٹم بینک — اضافی".
6. Stars (only with the bank): ★ = appeared in the bank once, ★★ اہم = two or more times (study first), plus a separate model-paper badge. Each PDF starts with a legend and a table of the ★★ items.

## PDF design (the user wants colourful, never plain)
- Build HTML (dir=rtl, lang=ur) and render with Python Playwright Chromium `page.pdf(prefer_css_page_size=True, print_background=True, outline=True, tagged=True)`. Font FreeSerif (Urdu digits ۰-۹).
- Per question a colour theme (CSS variables with color-mix tints). Full-bleed cover with a star pattern, question-number badge, marks, stats, description; section divider pages; intro page (how to write it in the paper); ★★ table; clickable contents page with page numbers; content pages with banner headers, boxes for text, tables for meanings; closing **contact page** (name, WhatsApp, phone, email, city) with yellow placeholders for missing items.
- Header/footer: use CSS @page margin boxes (top colour stripe, bottom page number with `counter(page, persian)`), one named page per section (`page:s2` ...) so that cover/divider pages (`@page cover{margin:0}`) stay clean. Do not use Playwright header/footer templates (they show on full-bleed pages).
- Contents page numbers: render twice. Pass 1 with `@@PG:anchor@@` placeholders, read Chromium named destinations with pypdf (`named_destinations`, `get_destination_page_number`), then fill and render again. Contents table gets its own page (`break-before:page`).
- Deliverables: one **Complete** PDF (master cover, master contents, ★★ overview, each question with divider, contact page) and one separate full PDF per question. Names: `<Subject> <Class> - 00 Complete Notes (All Questions).pdf`, `... - Q2 <Topic>.pdf` etc.
- Code layout that worked: data modules per lesson; `common.py` (CSS, cover/divider/contact builders, badges); `sections.py` (star mapping and section builders); `make_all.py` (render per section and combined).

## Verification (last task)
Render sample pages (cover, contents, a body page of each PDF) to PNG at ~50 dpi, build a contact sheet and look at it; check pdfinfo page counts, contents page numbers, that no page is nearly empty, and that the script prints no WARN lines. Then send files.

## Final message checklist (Urdu)
What was delivered; star meaning and bank extras (only if a bank was used); placeholders the user must fill (contact details); every scan-doubtful spot to compare with the book; old PDFs are superseded; one next step.

## Updating this skill
The user will refine this procedure over time. When he gives a new preference or a step changes, update this skill (propose an edit) and keep the memory note for the Urdu notes project in sync.