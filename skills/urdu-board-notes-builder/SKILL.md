---
name: "urdu-board-notes-builder"
description: "Build Urdu-language board-exam notes PDFs for Class 9, 10, 11 or 12 (per question type, plus one combined PDF) from textbook PDFs and the paper pattern; pairing scheme, model paper and item bank are optional (stars)."
---

# Urdu board-exam notes builder

Use when the user (Hafiz Abdullah Waseem, Pakistan) sends textbook chapters and wants exam notes as professional Urdu PDFs. First built for Urdu Class 10 (Punjab Board, PECTAA Smart Syllabus 2027); the same method serves Class 9, 10, 11 and 12 (and any subject), each class built strictly to its own paper pattern.

## Step 0: the paper pattern comes first
Every class and subject has its own paper pattern (9th differs from 10th: question types, marks, choices). **Do not assume the Class 10 Urdu pattern below.** The user will give the paper pattern first (text or PDF); ask for it if it has not come yet. Build the notes to that pattern: one notes PDF per paper question, with the marks, choice rules and answer length the pattern states. Then take the books/chapters one by one, asking for PDFs as needed.

**Class-wise adaptation (9th / 10th / 11th / 12th):** the pipeline (data module per lesson -> section builders -> PDFs) stays the same; only these change with the class, and each comes from the pattern the user gives: the list and marks of questions; how many shers/passages the paper asks and the choice; per-answer length (Class 9/10: 2 marks per sher, about one page or less; Class 11/12 boards: longer, 1.5-2 pages per sher and a heavier poetry/prose weight); whether underlined words and meanings are asked (Class 9/10 yes, Inter no); the heading rules. Never copy the Class 10 numbers to another class: restate the class's pattern in one line at the start of the work, take the user's confirmation only if the pattern is unclear, and write the answer lengths from it.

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
- **Q2 Ashaar tashreeh (10)**: every sher of each nazm/ghazal: difficult words with meanings, tashreeh ~60-75 words, markazi khayal; theme of whole poem at start. Paper asks 3 of 4 nazm shers + 2 of 3 ghazal shers, 2 marks each. Write every tashreeh by the "Tashreeh rules (Q2 poetry and Q3 prose)" section below.
- **Q3 Nasr tashreeh (10)**: split each prose lesson into passages the paper could pick (marks: author 1 + lesson 1 + 3 underlined words with meanings + tashreeh 5). Per passage: 3 likely underlined words with meanings, other hard words, siyaq o sabaq, tashreeh (~100-140 words, longer for early lessons ~200-240). Follow the heading order, siyaq o sabaq and expansion rules in the "Tashreeh rules (Q2 poetry and Q3 prose)" section below.
- **Q4 Short questions (10)**: answers to the exercise Q1 of every lesson, from the lesson text (with the relevant verse where needed). Follow the "Short questions (Q4) rules" section below.
- **Q5 Khulasa (5)**: ~300-360 words per prose lesson, plus guidance on how to write it.
- **Q6 Essay (15)**: outline, introduction, main points, conclusion, ayat/hadith/sher references. Book essays ~500-1100 words; tell the student to write 300-400 words using the first sentence of each paragraph. Essays absent from the book (e.g. جہیز) are written from own knowledge and flagged.
- **Q7 Tafheem e ibarat (10)**: passage with 5 questions of 2 marks each. Follow the user's own rules in the section "Tafheem e ibarat (Q7) rules" below for every answer, title, summary and central idea.
- Q1 MCQs are skipped unless asked.

## Tashreeh rules (Q2 poetry and Q3 prose) — the user's own rules
Source: board guidance the user supplied (written for FBISE / Matric). The user said: apply them according to the **Class 10 paper pattern**. Numbers in the guidance are Class 12 / FBISE figures (1.5-2 pages per sher, 21 marks, 20-25 minutes). For Class 12 / Class 11 use them as given (with the class's own pattern); for Class 10 and 9 scale down (2 marks per sher): used so far ~110-130 words per sher (two paragraphs of ~55-65 words), and the user was asked whether he wants a full page (~180-220 words); follow his answer.

**Ghazal vs nazm**
- Ghazal: each sher is an independent unit with its own theme (ishq-e-haqiqi, ishq-e-majazi, social comment), so explain every sher separately; never combine ghazal shers. A ghazal has no title: never write "غزل کا عنوان".
- Nazm: one central idea (markazi khayal) and a title (unwan). Shers may be explained singly or together (ikathi tashreeh, roughly twice the single length).

**Heading sequence (each heading centred, tashreeh followed by `:-`)**
- Nazm: نظم کا عنوان (1 mark) → شاعر کا نام (1 mark) → مفہوم (optional, 2 concise lines, must be 100% accurate or omit) → تشریح:-
- Ghazal: شاعر کا نام (1 mark) → صنفِ ادب: غزل → تشریح:- (no separate مفہوم heading; a 1-2 line core meaning may open the first paragraph).
- Prose iqtebas (Q3): سبق کا عنوان (write unwan, never "سبق کا نام") (1) → مصنف کا نام (1) → خط کشیدہ الفاظ کے معانی (kept in Class 9/10; omitted in Inter) → سیاق و سباق → تشریح:-

**Body of the tashreeh**
- Open with 5-7 lines (ghazal 3-7) on the poet's style (usloob-e-bayan) and artistic traits; no birth date, hometown or ancestry. Keep one prepared, reusable poet-intro paragraph per poet in the notes (the user wants these for weaker students to adapt).
- Line-by-line paragraphs: first misra in paragraph 1, second misra in paragraph 2 (a third short paragraph for the conclusion is fine).
- Formal academic wording: "اس شعر میں شاعر بیان کرتا ہے…", not "اس شعر کی تشریح میں شاعر کہتا ہے".
- Prose: expand the passage to about 3 times its length. Siyaq o sabaq = 4-6 lines on the flow of the text, ending with a locus statement: "تشریح طلب اقتباس سبق کے ابتدائی / درمیانی / آخری حصے سے لیا گیا ہے۔" (choose by the passage's position in the lesson).
- Within the two paragraphs make the meaning explicit in the first lines, name one or two devices, and end with the lesson of the sher.
- Quality over quantity: no filler or repetition; evaluators penalise it. Use correct spelling and real literary devices (tashbeeh, isti'ara, talmih, tazad, takrar, mubaligha, husn-e-ta'leel, muraat-un-nazeer).

**References (hawala-jat)**
- 1-2 per sher/section: reference verses, Quran-verse translations or hadith translations. Centre them with a blank line above and below. Introduce poetry with the centred tag "بقول شاعر"; put prose maxims and scripture translations in inverted commas.
- **Zero tolerance:** a wrong verse, misquoted ayat/hadith or misattributed poet loses marks heavily. If not certain of a quote, omit it.

**New tashreeh layout in the PDFs (user approved the hamd sample, then asked for it everywhere)**
- Poem intro box once per poem (title, poet, theme, poet-style paragraph); then per sher/band: the heading row (centred coloured labels: نظم کا عنوان + شاعر کا نام; ghazal: شاعر کا نام + صنفِ ادب: غزل), مفہوم (nazm only), تشریح:-, then **the sher itself centred in a box**, paragraph 1 (first misra), the **reference box**, paragraph 2 (second misra), then مرکزی خیال.
- **Reference box (hawala):** centred, highlighted, with a heading label: «حوالہ — قرآنِ مجید» or «حوالہ — حدیثِ مبارکہ» (translation in inverted commas with surah/ayat or book name), poetry: «حوالہ» + «بقول شاعر» + the lines centred. One or two per sher; none when not sure. Data module per poem (`q2new/<poem>.py`): `D = dict(title, poet, intro, sher=[dict(mafhoom, p1, p2, refs=[(tag, text)])])` with tag آیت / حدیث / شاعر; ghazal modules have no mafhoom and no title. Do not reuse the same ayat for neighbouring shers, check each ayat's number and meaning, and re-verify the quotes with the user (he checks them against the book).
- 5-line bands (e.g. a mukhammas): p1 = opening lines, p2 = remaining lines.

**Time and presentation advice (put in the intro page)**
- Practise the whole nazm question in about 25 minutes (Class 12 figure; for Class 10 scale it); split time equally among the shers; do short high-yield questions first and keep long poetry/prose tashreeh for the second half.
- Cut Marker 605 (broad nib) for question numbers and main headings, nib facing right for Urdu; Cut Marker 604 (narrow nib) for sub-headings, "شاعر کا نام" and the centred "بقول شاعر"; dark non-fading pen for the body; keep the two misras of a sher the same visual width.
- Preparation: understand difficult words and the central theme and write in own words (no rote learning); keep a notebook of reliable reference verses by theme (hamd, naat, ishq, sabr, waqt).

## Tafheem e ibarat (Q7) rules (the user's own rules; apply to every Q7 answer)
Source: board guidance the user supplied. Tafheem = fahm, understanding the writer's core message. One passage, 5 questions, 2 marks each.

**Solving steps**
1. Read the passage 1-2 times first; grasp the central topic (nafs-e-mazmoon) and overall impression (majmoo'i ta'assur) before looking at the questions.
2. **Own words, never copy.** Verbatim sentences from the passage can lose up to half the marks. Rephrase the facts; keep the language balanced (not needlessly hard, not so simple that the meaning bends).
3. **Stay inside the text.** No outside knowledge, assumptions or personal opinion. Do not distort facts.
4. **Length:** 2-3 lines per 2-mark answer (3-4 lines with elaboration), never a one-word or one-line answer. Give the direct answer in own words, then one connecting sentence of reason or consequence taken from the passage.
5. **Locating answers:** they usually follow the passage order (Q1 near the top, Q2 in the middle...). If not stated in one line, deduce from the overall impression.

**Rephrasing techniques**
- Extract the idea, do not hunt for matching words: read the answer area, ask "what fact is stated here?", then say it as if explaining to a friend.
- Swap key words for synonyms (e.g. جدوجہد → کوشش; رقابت → حسد/جلن) and reorder the clauses.
- Never start an answer with a vague pronoun (اس، ان، وہ); name the subject (e.g. مولانا الطاف حسین حالی).
- Metaphor/idiom questions (e.g. برف کے کیڑے): say who or what is meant and why, do not repeat the phrase.

**Presentation (for 10/10)** — apply it in the notes' sample answers and in the "how to write" intro page:
1. Main heading at the top: `سوال نمبر 7: تفہیمِ عبارت`.
2. A short subheading before every answer (e.g. `عنوان`, `مقابلے کا مقصد`, `برف کے کیڑے سے مراد`). **Always centre the subheading** on its own line (in the PDFs: a centred coloured label above each answer); the user says it looks more professional in presentation. Apply this to any answer heading in every question type, not only Q7.
3. Answer in numerical order 1 to 5.

**Title (عنوان)**: give 2 to 3 titles, each very short (1-3 words), never a full sentence, specific not vague (not "سبق آموز کہانی"). If the theme is unclear, read the first and last sentences and look for repeating key words (kileedi alfaaz). Example (Hali passage): مولانا حالی کی انصاف پسندی / مولانا حالی کی عالی ظرفی / حالی اور ان کے ہم عصر.

**Summary (خلاصہ), if asked**: about one third of the passage's word count (120 words → ~40). Method: take 1-2 key words or ideas from each line; condense wordy phrases; drop quotations, proverbs and examples (or rephrase without quotation marks); join into one short paragraph; own words only.

**Central idea (مرکزی خیال), if asked**: 1.5 to 2 lines, 1-2 concise sentences on the author's core message or objective; no secondary details.

**Applying it when building Q7 notes**: for each passage give 2-3 short titles, then the five questions with a subheading and a 2-3 line own-words answer, plus a summary (about one third) and a central idea (1.5-2 lines) for the passage. If the book gives no answers (practice passages), write them from the passage only. When the user later supplies more Q7 rules, add them here.

## Process (one step per lesson)
1. Task list; state the plan in one sentence; start at once (ask only if the format or scope is truly ambiguous).
2. Read one lesson, write its data file (JSON or Python module): lesson, author, passages[{text, underline[3 words, each must occur in text], words, siyaq, tashreeh}], khulasa. Validate by script (underlined words occur in text, word counts) right after writing.
2b. **Underlined-word meanings:** the meaning table must never have a blank cell. The `words` list is often in infinitive form («بغل گیر ہونا») while the underlined phrase in the text is inflected («بغل گیر»), so look up each underlined word with an exact match first, then a fuzzy match (difflib ratio >= 0.5) against `words`, and keep a small manual dictionary for the few that match nothing. Always run a check that prints every underlined word with an empty meaning; it must print nothing (49 blanks were once found only after the PDF was sent).
3. Fix scan-garbled phrases using context; list every doubtful spot for the user to check against the book. Quote facts/dates only from the book; leave a number out if it is unclear.
4. Repeat lesson by lesson. After each lesson give a 2-3 line status.
5. Item-bank analysis (only if the bank was provided): read the bank visually, transcribe every test into a notes file (test number, Q2 shers, Q3 passages, Q4 questions, Q5 lessons, Q6 titles, Q7 passages). Match against own notes by token coverage on normalised text (strip diacritics; unify ی/ے, ہ/ھ, ک/گ forms). Bands of two shers may need half-and-half matching. Bank items not in the notes get new answers (extra short questions, extra comprehension passages, extra essays), tagged "آئٹم بینک — اضافی".
6. Stars (only with the bank): ★ = appeared in the bank once, ★★ اہم = two or more times (study first), plus a separate model-paper badge. Each PDF starts with a legend and a table of the ★★ items.

## Prose tashreeh upgrade (Q3) — overlay method, one lesson at a time
Keep the original passage data untouched and add an overlay module (`q3x.py`) keyed by (lesson key, passage index): `REFS` (list of (tag, text); tag آیت / حدیث / شاعر), `EXTRA` (one analysis paragraph, inserted before the last paragraph, for passages whose tashreeh is shorter than ~1.7x the passage; it names the style/device, a quotation or the author's technique, never filler) and `CUT` (replace an inline quotation with a pointer to the reference box). The builder shows the reference box after the second paragraph. Layout per passage: passage box, centred row [سبق کا عنوان | مصنف کا نام], خط کشیدہ الفاظ کے معانی, مزید مشکل الفاظ, سیاق و سباق (ending with the locus sentence), تشریح:-. Reference choice: match the theme of that passage (envy, trust, honesty, hope...), prefer Quran ayat and well-known sahih hadith, give surah/ayat number or hadith book, never invent; if no sure reference exists leave the box out and tell the user. Length target for Class 10: about 250-350 words (a full 3x is only reachable for short passages). Report the coverage (references per passage) and the ayat/hadith the user must verify.

## Reusable code kit (use it, do not rewrite the code)
The builder code is stored in the user's GitHub library `hafizabdullahwaseem/hafiz-skills-library`, folder `urdu-notes-kit` (README inside). Start every build by attaching/cloning that repo (add_repo, then git clone) and working from it: `kit/` holds the layout/render/QA code, `data/class10/` the Class 10 content. Run `python3 kit/make_all.py <2..7|all>` (env `URDU_OUT`, `URDU_DATA`) and `python3 kit/check.py` before sending. For a new class: copy `data/class10` to `data/classNN`, write only the content (and adjust the question list/marks/intro strings in `kit/sections.py` to the user's pattern). After changing the kit, commit and push so the next session gets it. This saves the tokens otherwise spent rewriting boilerplate; token-saving habits: read scans as text first (images only when the text layer is garbled), extract each lesson once to a file, grep instead of reading big files, put corrections in small overlay modules, send only changed PDFs, one fresh chat per class.

## Short questions (Q4) rules — researched, per class
**Pattern found online (Dec 2026):** Class 9 and Class 10 Punjab boards: 8 short questions are set, the student attempts any 5, 2 marks each (10 marks). The sources state no official line limit. The FBISE (federal) guidance says to write at least 4 lines because guide-book one-liners lose marks, give each answer a heading, and draw a short ruled line after each answer. **Class 11 and Class 12: the scheme is only published as an image or PDF, nothing readable was found, so do not copy the 9/10 numbers: ask the user for the pattern (count, attempt, marks) before building.**

**Answer rules (default for a 2-mark answer; scale lines with marks, about 1.5 lines per mark for Inter if the user's pattern gives more marks)**
- Write the question first with its number, then a short centred subheading, then the answer.
- 3-4 lines, about 30-60 words. Never one word or one line, unless the question asks for a single fact; then add one supporting clause (reason, place, consequence) so it is not a bare fact.
- Start with the words of the question so the answer is a full sentence; direct answer first, one reason or example second. Name the subject, do not start with a vague pronoun.
- Own words from the lesson; do not copy whole paragraphs. Stay inside the lesson text, no outside facts.
- List questions (names, parts, kinds): numbered list, one short phrase each, plus a closing sentence if useful. Meaning/idiom/talmih questions: meaning, then story or use. Difference questions: define both, then contrast. Poetry questions: quote the sher centred when it is the answer, then explain.
- Bold the key words and names (blue marker on paper). Use a reference (ayat, hadith, sher) only where it truly supports the answer; if unsure, leave it out.
- Check by script: print every answer outside 25-60 words (lists excepted) and fix with an overlay module `q4x.py` (`FIX[(lesson number as str, index)] = new HTML`), never by editing the lesson data.
- The Q4 intro page shows these rules as a table and the pattern line; study notes still cover all questions of every lesson (the paper picks 5 of 8).

## PDF design (the user wants colourful, never plain)
- Build HTML (dir=rtl, lang=ur) and render with Python Playwright Chromium `page.pdf(prefer_css_page_size=True, print_background=True, outline=True, tagged=True)`. Font FreeSerif (Urdu digits ۰-۹).
- Per question a colour theme (CSS variables with color-mix tints). Full-bleed cover with a star pattern, question-number badge, marks, stats, description; section divider pages; intro page (how to write it in the paper); ★★ table; clickable contents page with page numbers; content pages with banner headers, boxes for text, tables for meanings; closing **contact page** (name, WhatsApp, phone, email, city) with yellow placeholders for missing items.
- Header/footer: use CSS @page margin boxes (top colour stripe, bottom page number with `counter(page, persian)`), one named page per section (`page:s2` ...) so that cover/divider pages (`@page cover{margin:0}`) stay clean. Do not use Playwright header/footer templates (they show on full-bleed pages).
- Contents page numbers: render twice. Pass 1 with `@@PG:anchor@@` placeholders, read Chromium named destinations with pypdf (`named_destinations`, `get_destination_page_number`), then fill and render again. Contents table gets its own page (`break-before:page`).
- Deliverables: one **Complete** PDF (master cover, master contents, ★★ overview, each question with divider, contact page) and one separate full PDF per question. Names: `<Subject> <Class> - 00 Complete Notes (All Questions).pdf`, `... - Q2 <Topic>.pdf` etc.
- Code layout that worked (Class 10 Urdu, reusable for any class): data modules per lesson (`q2new/` for the new-format poetry tashreeh); `common.py` (CSS, cover/divider/contact builders, badges); `sections.py` (star mapping and section builders); `make_all.py` (render per section and combined).

## Verification (last task)
Render sample pages (cover, contents, a body page of each PDF) to PNG at ~50 dpi, build a contact sheet and look at it; check pdfinfo page counts, contents page numbers, that no page is nearly empty, and that the script prints no WARN lines. Then send files.

## Final message checklist (Urdu)
What was delivered; star meaning and bank extras (only if a bank was used); placeholders the user must fill (contact details); every scan-doubtful spot to compare with the book; old PDFs are superseded; one next step.

## Updating this skill
The user will refine this procedure over time. When he gives a new preference or a step changes, update this skill (propose an edit) and keep the memory note for the Urdu notes project in sync.