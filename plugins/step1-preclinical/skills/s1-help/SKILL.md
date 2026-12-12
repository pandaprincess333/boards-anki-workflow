---
name: s1-help
description: "HELP for the Step 1 / preclerkship workflow. Use when the student types /s1-help, or asks what Step 1 commands, modes or entries exist, what a command does, which command to use for something, or what the workflow's built-in features are (Anki block, Gap Assessment, course material, settings, deck refresh). With a command or topic after it (e.g., /s1-help drug, /s1-help settings), explains just that one. Logistics only: no Anki block."
---

# Step 1 HELP

This is a logistics reply: no Anki block, no Gap Assessment, no medical content. Speak to the student as "you". Don't show file paths or script commands unless they ask.

## 1. What to show

- `/s1-help` with nothing after it → the full overview (section 2), in the order given, and nothing else. End with one line: "Type /s1-help followed by a command or topic (e.g., /s1-help procedure, /s1-help settings) for details."
- `/s1-help <command>` (with or without the slash or the `s1-` prefix, e.g., "drug", "/s1-drug", "qa") → the detail card (section 3) for that one command.
- `/s1-help <topic>` where the topic is one of the built-in features in section 2d (anki, gap, course, settings, refresh, check, markers) → that feature's row expanded into 3–6 bullets, using only what the table and the core skills say.
- "Which command should I use for X?" → name the one best command (and one alternative if close) in 1–2 lines, using the Notion Type map in 2c when the student names a Type letter.
- Anything else → the full overview.

Availability marks: before showing the tables, check which skills are available in this session (the skill list). Mark each command ✅ if its skill is listed, 🔒 if it is a Pro command and the step1-preclinical-pro add-on's skills are not listed ("Pro add-on — see the README"). Never mark a free command 🔒. If the Pro skills are listed, /s1-qa shows the full walkthrough row only; otherwise the basic row only.

## 2. Full overview

### 2a. Question walkthroughs and modes

| Command | Also triggered by | What you get | Plan |
|---|---|---|---|
| /s1-qa (basic) | pasting a question stem or screenshot, "explain", STEP1-EXPLAIN | Task + hop chain, the answer and why, educational objective, Anki block | Free |
| /s1-qa (full) | same as above (replaces basic when Pro is installed) | Answer-key check, task + hop chain, answer-choice table (why each wrong answer is wrong), objective, Anki block, Gap Assessment | Pro |
| /s1-full | STEP1-FULL | Stem decoding, hop chain, mechanism, summary table, Anki block | Free |
| /s1-mechanism | STEP1-MECHANISM, "just the mechanism" | Mechanism chain table only, Anki block | Free |
| /s1-compare | STEP1-COMPARE, "X vs Y", "how do I tell apart…" | Side-by-side compare table, Anki block | Free |
| (no command) | any Step 1 question typed normally | Direct mechanism-first answer, Anki block | Free |

### 2b. Entries (structured templates for your canonical tables)

| Command | Notion Type | For | Sections | Plan |
|---|---|---|---|---|
| /s1-condition | F | A disease, syndrome, class of conditions or comparison | 0–11 | Pro |
| /s1-drug | D | A drug, drug class, comparison, or the drugs for a condition | 0–10 | Pro |
| /s1-physiology | T | A control system, hormone axis, reflex or homeostatic variable and its disorders | 0–12 | Pro |
| /s1-anatomy | G | A region, structure, nerve, vessel or plexus (incl. lab-practical prep) | 0–10 | Pro |
| /s1-molecular | C | A metabolic, genetic, signaling, immune or cell-biology mechanism | 0–10 | Pro |
| /s1-procedure | B | A test, assay, lab technique, procedure or imaging modality | 0–10 | Pro |

Every entry: interprets the search term as single (Type A), class with members (Type B) or comparison (Type C); searches your deck first so a mnemonic card can set the order; ends with the Anki block and a Gap Assessment; adds your course material (section 0 and the last section) when it is in scope.

### 2c. Visuals, lectures and setup

| Command | What you get | Plan |
|---|---|---|
| /s1-pathway | SVG pathway/flowchart card to paste into the Anki HTML editor (Notion Type E), then the Anki block | Pro |
| /s1-lecture | From pasted/attached slides or a lecture in your courses folder: board-relevant objectives, a canonical table, lecture-only vs board-tested content, Anki block | Pro |
| /s1-setup | Install, update or repair the toolkit on your computer, connect your Anki deck, change settings, add course material | Free |
| /s1-help | This list | Free |

Notion Type → command: F → /s1-condition · D → /s1-drug · T → /s1-physiology · G → /s1-anatomy · C → /s1-molecular · B → /s1-procedure · E → /s1-pathway · S (score/criteria) → no Step 1 entry; use /s1-full or /s1-compare · Y (next steps) → Step 2 only.

### 2d. Built-in features (happen automatically)

| Feature | What it does | How you control it |
|---|---|---|
| Anki block | Every medical reply ends with a card table and one NID search string, pasted from the deck search script, never typed by hand. Retire candidates get their own table and string | Nothing to do; needs your step1_anki folder connected to the chat |
| No cloze | Proposed cards and every reply are plain sentences; you add clozes in Anki | — |
| Gap Assessment (Pro) | After walkthroughs and entries: proposes up to 3 new cards only when no existing card covers a tested fact | — |
| Course material (Pro) | Uses your school's slides/notes: 📘 source tags, course-only facts flagged, course vs board conflicts called out | Attach files (always used); say "with my course material"; or set course mode to auto |
| Settings | Current block (weights examples and cards), course mode (on request / auto), own-card tag, retire tags, yield tags | Say "I'm on Renal now", or run /s1-setup |
| Deck refresh | Searches use an export of your Anki deck; a STALE warning means it's old | Run the "Refresh Step 1 Export" shortcut with Anki open |
| Reply check | In Cowork / Claude Code, a check blocks replies with cloze syntax or NIDs that didn't come from the script | Automatic |
| Markers | ⭐ MULTI-SYSTEM = tested in 2+ systems; 📘 = from your course material | — |

## 3. Detail card (one command)

Find that command's skill file: the `SKILL.md` in the folder named for the skill, either in this plugin's skills folder (this skill's base directory → `..`) or in the step1-preclinical-pro plugin's skills folder (a sibling of this plugin's folder). Read it; do not load it with the Skill tool (that would run it). Then show:

| Field | Content |
|---|---|
| Command | /s1-… (and any plain-language triggers) |
| Use it for | 1 line |
| Input | What to type after the command (search term, pasted stem, attached slides) |
| Output | The section list, one line per section (number + title only) |
| Interpretation | Type A / B / C rule in one line, if the skill has one |
| Ends with | Anki block, Gap Assessment, course integration (whichever apply) |
| Plan | Free or Pro (✅ / 🔒 as in section 1) |
| Example | One example invocation |

If the file can't be found (Pro not installed), fill the card from section 2 and mark it 🔒.
