# step2-ck (free core, v3.0.0)

A USMLE Step 2 CK / shelf study workflow for the Claude desktop app. Each student connects their **own** AnKing deck. Nothing deck-related is bundled in the plugin.

## What's inside (free)

| Part | What it does |
|---|---|
| s2-core | Decision-first reasoning model, deck search, Anki block, pre-send check. Used for every Step 2 reply |
| /s2-qa | Basic question walkthrough: task, decision pivot, the answer and why, educational objective, Anki block |
| /s2-full · /s2-algorithm · /s2-compare | Stem analysis + decision table · algorithm table only · side-by-side compare |
| /s2-setup | Installs or updates the toolkit on the student's computer, fills in settings, runs a test |
| Stop hook | Desktop app / Claude Code only: blocks a reply that contains cloze syntax, or NIDs when the table script wasn't run |
| toolkit/ | The scripts copied into each student's `step2_anki` folder by /s2-setup |

Type `/s2-help` for a list of every command, what it outputs and the built-in features (`/s2-help <command>` for details).

## Pro add-on (step2-ck-pro)

Installed on top of this plugin. Adds the full walkthrough (answer-choice table with trap types, Gap Assessment with proposed cards), the condition, drug, nextstep, physiology, anatomy, procedure/testing-modality and score/criteria entries, and `/s2-flowchart` dark-mode PNG cards. See the repository README for how to get it.

## Requirements (per student)

- Claude desktop app (Mac or Windows) on a paid plan, with this plugin installed
- Anki with the AnKing deck (v12, Step 2 tags) and the AnkiConnect add-on (`2055492159`)
- Python 3 on the computer (for the weekly deck refresh)
- The `step2_anki` folder connected to the chat with + → Add folder

## Updating

Edit the skill files, bump `version` in `.claude-plugin/plugin.json` (and `VERSION` in the toolkit scripts if they changed), repackage. Students reinstall and run `/s2-setup`, which updates their scripts and adds new settings without touching their config values or deck export.
