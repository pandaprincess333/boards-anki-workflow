# Changelog

## step1-preclinical 4.3.0 · step2-ck 3.3.0
- Deck search: new --must "topic" option keeps generic search words (ultrasound, pregnancy, histology, inheritance) on topic, so every result also mentions the topic. Run /s1-setup or /s2-setup once to update your search script (search_deck_step1.py 2.3.0, search_deck.py 1.3.0).
- Deck search: new show command prints the full text and Extra field of chosen cards, so Claude checks what a card covers without opening your deck export. Search results mark cards that matched only in Extra.
- The core skills pair generic search words with the topic, so suggested cards stay on topic.
- Typing a Pro command without the Pro add-on (for example /s2-condition DKA) now gets the free answer, the Anki block and one line about Pro, instead of a "not installed" message.
- /s2-help lists /s2-in-house, the new Pro command that plans entries from clerkship documents.
- /s1-pathway and /s2-flowchart cards (Pro) are now dark-mode PNGs to drag into Anki; the help pages and READMEs say so.

## step1-preclinical 4.2.0 · step2-ck 3.2.0
- New /s1-help and /s2-help: lists every command, what it outputs and the built-in features. Add a command or topic for details (for example /s2-help criteria, /s2-help settings).
- Core skills now know the new Pro entries (step1-preclinical: procedure; step2-ck: anatomy, procedure, criteria) and send those requests to them when the Pro add-on is installed.
- Deck export: each card record now also stores AnKing's own yield tier, ignoring personal override tags. Nothing uses it yet, so there's no need to re-export your deck.
- Builds no longer include Python cache files.

## step1-preclinical 4.0.0 · step2-ck 3.0.0
- New command names: every Step 1 command starts with /s1- and every Step 2 command with /s2- (for example /s1-condition, /s2-nextstep). The question walkthrough is now /s1-qa and /s2-qa.
- Internal skills renamed to match (s1-core, s2-core, s1-setup, s2-setup). Plain-English requests work as before.
- Use with step1-preclinical-pro 2.0.0 / step2-ck-pro 2.0.0 or later; older Pro add-ons look for the old skill names.

## step1-preclinical 3.0.1 · step2-ck 2.0.1
- Maintainer sandbox support: if STEP1_ANKI_DIR / STEP2_ANKI_DIR is set, deck search and setup use only that folder. No change for students.
- step2-ck: the rotation setting is optional. With none set, Claude works out the shelf from each question and never asks; /step2-setup no longer asks for a rotation.

## step1-preclinical 3.0.0 · step2-ck 2.0.0 (free cores)
- Split into a free core (this repository) and a Pro add-on.
- Free: deck search + Anki block, basic question walkthrough, full / mechanism / compare (Step 1) and full / algorithm / compare (Step 2) modes, setup command, reply check.
- Moved to Pro: full walkthrough with answer-key check and Gap Assessment, all entry templates, course material and lecture mode (Step 1), SVG flowchart cards.
- Toolkit scripts unchanged (Step 1 toolkit 2.0.0, Step 2 toolkit 1.0.0); no need to re-export your deck.
