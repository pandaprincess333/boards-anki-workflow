---
name: step1-setup
description: "First-time setup and maintenance for the step1-preclinical workflow. Use when the student types /step1-setup, says they are new to the plugin, asks to set up, check, update or repair their step1_anki toolkit, connect their Anki deck, add course material, or change their settings (current block, course mode, personal, retire or yield tags). Installs or updates the toolkit scripts on their computer, fills in config.json with them and runs a test search."
---

## Initial setup: desktop Codex

For this individual package, prefer the copyable prompt in README.md and follow its BOARDS-ANKI-INIT.md. It identifies the starting package **Step 1 Preclinical Lite** and installs any other available Boards Anki plugins from the approved location. Do not ask which version to install. Start from the daily **Step Study** project and put a fresh toolkit in its **step1_anki** subfolder. The separate extracted-folder project is a fallback for marketplace installation only. Use the older manual steps below only as fallback; the startup file takes precedence over their default toolkit path.

For first-time setup, follow the numbered workflow in this plugin's README and the bundled ANKI-GUIDE. When a user asks to install this package or connect Anki:

1. Ask them to extract the complete ZIP, open the extracted folder as a **local project** in the ChatGPT desktop app's **Codex** mode, and trust the project only if they recognize its source. Drag the folder into the project picker, not into a cloud chat.
2. In a new local chat they can ask `Install this plugin`. Verify the enabled **Step 1 Preclinical Lite** edition in Plugins; do not infer installation from the prompt. If installation cannot be performed, direct them to the local marketplace and ask only for the specific access needed. Lite works on its own; Pro is optional.
3. Have the user open desktop Anki in the intended profile with AnkiConnect enabled. On `Connect to Anki using the AnkiConnect add-on`, use the selected local toolkit at `Documents/step1_anki` and perform the read-only setup and export. Confirm actual note count and freshness with `search_deck_step1.py info`. Do not claim success after a connection error or a zero-note refresh.
4. For daily study, guide them to a new local `Step Study` project and a new chat. On `Add my existing step1_anki folder to this project as its local Anki source`, use the existing folder in place, with only the necessary local permissions. Do not move, copy, rename, upload, or replace the toolkit or deck. If the current project cannot read that location, ask the user to open the existing folder directly as a local project instead. `/help` lists commands; it does not check the deck. Verify a small search separately.
5. Keep the raw export on the computer; use only a question-specific Matches file as the hosted or restricted fallback. The regular `/step1-setup` setup command may also be used on an already installed plugin. Do not repeat installation when the user only needs a refresh or lookup.

# Setup and settings

Studying questions requires only the study workflow. Exact Anki tables are optional. If the student asks for setup, start with how they intend to use cards. The normal export is read-only through AnkiConnect on the student's computer. Offline export from a copy of a closed desktop collection is another option. See ANKI-GUIDE.txt for both routes.

Ask about the current block (or Dedicated) and own/retired/yield tags only as needed. Weekly refresh keeps card status current. Tag and inclusion changes need a new export. The local toolkit reports version, export age, count and settings with its info command. Use a small topic to test search and table rendering. Give the actual result or identify the failed step. Workflow settings stated in chat apply to this conversation. Only say a disk setting was saved after a successful write.

The toolkit template lives in this skill's assets/ folder when this edition supplies it. With a genuinely local executor and the student's selected study directory, run python3 install_toolkit.py --destination <chosen folder> from the assets directory (Windows: py -3). Without local access, the student can extract a copy of the plugin ZIP, open this skill's assets folder on their computer, and run Install-or-Update. The default output is Documents/step1_anki. The updater merges missing settings, protects exports and course files, and keeps custom refresh scripts. If the student asks you to change a setting locally, read the current JSON object and update only the requested keys, writing atomically. In a hosted chat, show the exact field/value and have the student edit their installed config.json. Never claim that a cloud command updated their computer.

