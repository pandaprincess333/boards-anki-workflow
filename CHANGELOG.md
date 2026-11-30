# Changelog

## step1-preclinical 3.0.1 · step2-ck 2.0.1
- Maintainer sandbox support: if STEP1_ANKI_DIR / STEP2_ANKI_DIR is set, deck search and setup use only that folder. No change for students.
- step2-ck: the rotation setting is optional. With none set, Claude works out the shelf from each question and never asks; /step2-setup no longer asks for a rotation.

## step1-preclinical 3.0.0 · step2-ck 2.0.0 (free cores)
- Split into a free core (this repository) and a Pro add-on.
- Free: deck search + Anki block, basic question walkthrough, full / mechanism / compare (Step 1) and full / algorithm / compare (Step 2) modes, setup command, reply check.
- Moved to Pro: full walkthrough with answer-key check and Gap Assessment, all entry templates, course material and lecture mode (Step 1), SVG flowchart cards.
- Toolkit scripts unchanged (Step 1 toolkit 2.0.0, Step 2 toolkit 1.0.0); no need to re-export your deck.
