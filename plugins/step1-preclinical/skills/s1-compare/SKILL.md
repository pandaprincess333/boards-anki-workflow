---
name: s1-compare
description: STEP1-COMPARE mode. Use when the student types /s1-compare, says STEP1-COMPARE, or asks to compare or tell apart two or more look-alike items side by side (nephritic vs nephrotic, members of a drug class, bugs that look alike, enzyme deficiencies, hypersensitivity types). Outputs a compare table, then the Anki block. For a full condition or drug comparison entry, use s1-condition or s1-drug (Type C, Pro add-on) instead when available.
---

# STEP1-COMPARE

Input = the items to compare. If fewer than two are named, ask which ones in one line and stop.
Follow the s1-core skill (load it first if it isn't loaded). Course material follows s1-core §3. Never use cloze syntax.

Search the deck for each compared item separately (one `search` per item), then run `table` once with all chosen cards.

Output:
1. One compare table: | Feature | Item A | Item B | (Item C…) |
   Rows (when applicable): mechanism / pathophysiology · etiology, gene or organism · classic population · buzzword or classic presentation · key lab · key histology / pathology · key discriminator · complication · treatment or drug of choice (MOA) · classic adverse effect. Restate identical features in each cell; **bold** what differs. Tag course facts 📘 when course material is in scope.
2. Under the table, one line per item: "Pick [item] when the stem shows [single most discriminating clue]."
3. The Anki block (s1-core §5).
