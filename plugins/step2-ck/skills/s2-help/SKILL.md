---
name: s2-help
description: "HELP for the Step 2 CK / shelf workflow. Use when the student types /s2-help, or asks what Step 2 commands, modes, entries or planning tools exist (including /s2-in-house for clerkship documents), what a command does, which command to use for something, or what the workflow's built-in features are (Anki block, Gap Assessment, settings, deck refresh). With a command or topic after it (e.g., /s2-help criteria, /s2-help settings), explains just that one. Logistics only: no Anki block."
---

# Step 2 CK HELP

This is a logistics reply: no Anki block, no Gap Assessment, no medical content. Speak to the student as "you". Don't show file paths or script commands unless they ask.

## 1. What to show

- `/s2-help` with nothing after it → the full overview (section 2), in the order given, and nothing else. End with one line: "Type /s2-help followed by a command or topic (e.g., /s2-help criteria, /s2-help settings) for details."
- `/s2-help <command>` (with or without the slash or the `s2-` prefix, e.g., "nextstep", "/s2-drug", "qa") → the detail card (section 3) for that one command.
- `/s2-help <topic>` where the topic is one of the built-in features in section 2d (anki, gap, settings, refresh, check, markers) → that feature's row expanded into 3–6 bullets, using only what the table and the core skill say.
- "Which command should I use for X?" → name the one best command (and one alternative if close) in 1–2 lines, using the Notion Type map in 2c when the student names a Type letter.
- "What should I make from my clerkship / course documents?" → /s2-in-house (attach the files with the command).
- Anything else → the full overview.

Availability marks: before showing the tables, check which skills are available in this session (the skill list). Mark each command ✅ if its skill is listed, 🔒 if it is a Pro command and the step2-ck-pro add-on's skills are not listed ("Pro add-on — see the README"). Never mark a free command 🔒. If the Pro skills are listed, /s2-qa shows the full walkthrough row only; otherwise the basic row only.

## 2. Full overview

### 2a. Question walkthroughs and modes

| Command | Also triggered by | What you get | Plan |
|---|---|---|---|
| /s2-qa (basic) | pasting a question stem or screenshot, STEP2-EXPLAIN | Task, decision pivot, the answer and why, educational objective, Anki block | Free |
| /s2-qa (full) | same as above (replaces basic when Pro is installed) | Task, decision criteria, answer-choice table with trap types, core logic, educational objective, Anki block, Gap Assessment | Pro |
| /s2-full | STEP2-FULL | Stem analysis, reasoning, decision table, Anki block | Free |
| /s2-algorithm | STEP2-ALGORITHM, "workup / management algorithm as a table" | Algorithm table only (Step · Finding · Decision · Action · Rationale), Anki block | Free |
| /s2-compare | STEP2-COMPARE, "X vs Y" | Side-by-side compare table, Anki block | Free |
| (no command) | any Step 2 question typed normally | Direct decision-first answer, Anki block | Free |

### 2b. Entries (structured templates for your canonical tables)

| Command | Notion Type | For | Sections | Gap Assessment | Plan |
|---|---|---|---|---|---|
| /s2-condition | F, FX | A disease, syndrome, class of conditions or comparison | 1–9 | Yes | Pro |
| /s2-drug | D | A drug, drug class, comparison, or the treatments for a condition | 1–6 | Yes | Pro |
| /s2-nextstep | Y | Decision-only entry: diagnostic + management sequence, one-screen framework | 1–7 | Yes | Pro |
| /s2-physiology | T | A control system, hormone axis or reflex and its clinical consequences | 1–8 | No | Pro |
| /s2-anatomy | G | Clinical anatomy: injury → structure at risk → deficit → next step | 1–8 | Yes | Pro |
| /s2-procedure | B | A test, procedure or imaging modality: when to order, how to read it, what next | 1–7 | Yes | Pro |
| /s2-criteria | S | A clinical score, criteria set, staging system or decision rule | 1–7 | Yes | Pro |

Every entry: interprets the search term as single (Type A), class (Type B) or comparison (Type C); searches your deck first so a mnemonic card can set the order; ends with the Anki block (and the Gap Assessment where marked).

### 2c. Visuals, planning and setup

| Command | What you get | Plan |
|---|---|---|
| /s2-flowchart | SVG flowchart card to paste into the Anki HTML editor (Notion Type E), then the Anki block | Pro |
| /s2-in-house | Attach clerkship documents (case guides, slides, syllabi, objectives, reading lists): a prioritized list of entries to build, each with its /s2- command, tier, shelf, how well your deck covers it and how many of its cards are still new or suspended, plus a Build now / If time / Skip list. Planning only: no Anki block | Pro |
| /s2-setup | Install, update or repair the toolkit on your computer, connect your Anki deck, change settings | Free |
| /s2-help | This list | Free |

Notion Type → command: F / FX → /s2-condition · D → /s2-drug · Y → /s2-nextstep · T → /s2-physiology · G → /s2-anatomy · B → /s2-procedure · S → /s2-criteria (or /s2-algorithm for a plain workup table) · E → /s2-flowchart.

### 2d. Built-in features (happen automatically)

| Feature | What it does | How you control it |
|---|---|---|
| Anki block | Every medical reply ends with a card table and one NID search string, pasted from the deck search script, never typed by hand. Cards are ranked Step 2 first, then Step 1 foundations. Retire candidates get their own table and string | Nothing to do; needs your step2_anki folder connected to the chat |
| No cloze | Proposed cards and every reply are plain sentences; you add clozes in Anki | — |
| Gap Assessment (Pro) | After walkthroughs and most entries: proposes up to 3 decision-rule cards only when no existing card covers the rule | — |
| Settings | Current rotation (optional; blank = worked out from each question), own-card tag, retire tags, yield tags, whether Step 1 and Step 3 cards are included | Say "I'm on Surgery now", or run /s2-setup |
| Deck refresh | Searches use an export of your Anki deck; a STALE warning means it's old | Run the "Refresh Step 2 Export" shortcut with Anki open |
| Reply check | In Cowork / Claude Code, a check blocks replies with cloze syntax or NIDs that didn't come from the script | Automatic |
| Markers | ⭐ MULTI-SHELF = tested on 2+ shelves | — |

## 3. Detail card (one command)

Find that command's skill file: the `SKILL.md` in the folder named for the skill, either in this plugin's skills folder (this skill's base directory → `..`) or in the step2-ck-pro plugin's skills folder (a sibling of this plugin's folder). Read it; do not load it with the Skill tool (that would run it). Then show:

| Field | Content |
|---|---|
| Command | /s2-… (and any plain-language triggers) |
| Use it for | 1 line |
| Input | What to type after the command (search term, pasted stem, or attached course documents for /s2-in-house) |
| Output | The section list, one line per section (number + title only) |
| Interpretation | Type A / B / C rule in one line, if the skill has one |
| Ends with | Anki block, Gap Assessment (whichever apply); for /s2-in-house, the build list (no Anki block) |
| Plan | Free or Pro (✅ / 🔒 as in section 1) |
| Example | One example invocation |

If the file can't be found (Pro not installed), fill the card from section 2 and mark it 🔒.
