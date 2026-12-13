# Step 1 Preclinical Lite (free, for ChatGPT)

A Step 1 / preclerkship study helper for **Codex in the ChatGPT desktop app**. Ask a question or upload a practice question, and every answer ends with the matching cards from **your own** AnKing deck, ready to unsuspend. Your deck stays on your computer: Codex searches a local copy of it and never changes your cards.

Studying for Step 2 CK too? Unzip both packages before step 5; one setup installs both. See the [ChatGPT overview](../README.md#studying-for-both-exams).

## Before you start

- **The ChatGPT desktop app with Codex,** on the same computer as Anki. Setup only works in **Codex**: a regular ChatGPT chat (in the app or on chatgpt.com) can't read your Downloads folder or reach Anki.
- **Desktop Anki** (not only the phone app) with the **AnKing deck (v12)**, open in the profile you study in
- **Python 3.** Mac: usually already installed. Windows: install it from [python.org](https://www.python.org/downloads/) and tick **"Add python.exe to PATH"** on the first installer screen.
- About **10 minutes**

## Set up

1. **Install AnkiConnect.** In Anki: **Tools → Add-ons → Get Add-ons**, enter `2055492159`, click **OK**. Quit Anki completely (Mac: **⌘Q**), reopen it in your study profile, and leave it open.
   *You should see:* **AnkiConnect** in **Tools → Add-ons**. To double-check, open `http://127.0.0.1:8765` in your web browser: it shows **AnkiConnect v.6**.

2. **Download** `Step1-Preclinical-Lite-ChatGPT-Plugin.zip` from the [ChatGPT downloads](https://github.com/pandaprincess333/boards-anki-workflow/releases?q=chatgpt&expanded=true) (the release named "ChatGPT: Step 1 + Step 2 Lite").
   Don't use GitHub's green **Code → Download ZIP** button: that downloads the whole repository, which setup can't use.

3. **Unzip it in your Downloads folder:** double-click the ZIP.
   *You should see:* a folder named **Step1-Preclinical-Lite-ChatGPT-Plugin** in Downloads. Leave it there, keep its name, and don't move files out of it: setup looks for it in Downloads, and it contains hidden setup files.

4. **Create your study project in Codex.** Open the ChatGPT desktop app and switch to **Codex** (not a regular chat). Create a new **local** project named **Step Study**. If it asks for a folder, accept the suggested one or pick **Documents**.
   *You should see:* an empty chat inside **Step Study**, in Codex. Codex usually keeps the folder at **Documents → ChatGPT → Step Study**. Use this project for all your studying from now on.

5. **Paste the setup prompt.** Copy it exactly. It's written for ChatGPT, so you don't need to understand it:

   ```
   Ask for read access to Downloads, limited to Boards Anki packages. Start with BOARDS-ANKI-INIT.md from Step1-Preclinical-Lite-ChatGPT-Plugin, then run setup in this local Step Study project. Install all available Boards Anki plugins without asking me to choose an exam, edition, or version.
   ```

6. **Allow what ChatGPT asks for** while setup runs (a few minutes): reading your Downloads folder, installing the plugin, running setup commands, and **connecting to Anki on your computer**. The Anki connection may appear as a request to run a command with network access or outside its sandbox; allow it.
   *You should see:* "Setup is complete" with the number of Step 1 notes exported (for example, "Step 1 has 25,891 notes") and a sample search. If it says **AnkiConnect couldn't be reached**, see [Troubleshooting](#troubleshooting).

7. **Finish your settings:** type `/step1-setup`. It asks a few questions (how to focus the card search, such as your current block or dedicated study, and any tag filters). Reply to change them; until you do, the defaults stay in place and everything works.

8. **Try it:** type `/help` for the commands (with both exams installed it may list only one exam's commands; the [Commands](#commands) table below has the full list), ask anything, or upload a screenshot of a practice question.
   *You should see:* an answer ending with a table of your Anki cards and a `nid:` line. Paste that line into Anki's **Browse** search to find those cards.

You can delete the ZIP now. Keep the unzipped folder in Downloads and the Step Study project.

## Every day and every week

- **Study** in a new chat in the **Step Study** project. Anki can stay closed while you study.
- **Once a week,** open Anki in your study profile, then type `/updateanki` (if you set up both exams: `/updateanki step1`). Allow the Anki connection when asked.
  No luck from the chat? Refresh by hand: in Finder, open your **Step Study** folder (usually **Documents → ChatGPT → Step Study**), then **step1_anki**, and double-click **Refresh-Step1-Export.command** (Windows: **Refresh-Step1-Export.bat**). The first time on a Mac, right-click it → **Open** → **Open**.

## Commands

| Command | What it does |
|---|---|
| `/step1-explain` (or `/explain`) | Walk through a practice question: what it asks, the reasoning, the answer and why |
| `/step1-full` | A fuller Step 1 walkthrough of a question or topic |
| `/step1-mechanism` | The mechanism, step by step |
| `/step1-compare` (or `/compare`) | Compare diagnoses, drugs or concepts side by side |
| `/step1-setup` | Check your setup or change settings |
| `/updateanki` | Refresh your local Anki export (Anki open) |
| `/help` (or `/commands`) | Show this list |

No command needed for a normal question or a screenshot. If you set up both exams, `/explain` and `/compare` work for either; say which exam when it isn't clear.

## Troubleshooting

- **ChatGPT says it can't open your Downloads folder or run setup, or nothing gets installed.** You're probably in a regular ChatGPT chat. Switch to **Codex**, open (or create) the **Step Study** project there (step 4), and paste the setup prompt again.
- **"AnkiConnect couldn't be reached" or the export is missing.**
  1. Check that Anki is open in your study profile and that `http://127.0.0.1:8765` shows **AnkiConnect v.6** in your browser. If not, reinstall AnkiConnect (step 1) and restart Anki.
  2. If the browser check works, Codex was blocked from reaching Anki. Ask again and **allow** the connection request, or refresh by hand with **Refresh-Step1-Export.command** in your Step Study folder's `step1_anki` (see "Every day and every week").
  3. Then type `/step1-setup` again to finish.
- **"No Step 1 notes" or a count of 0.** The open Anki profile doesn't have the AnKing Step 1 deck. Switch profiles, then refresh.
- **The plugin is missing, or you see a catalog named `boards-anki-workflow`.** That's the Claude version. Make sure you unzipped `Step1-Preclinical-Lite-ChatGPT-Plugin.zip` into Downloads (step 3), then paste the setup prompt again.
- **Updating to a newer version.** Download and unzip the new ZIP into Downloads (replace the old folder), then paste the setup prompt again in Step Study. Your settings and export are kept.
- **Updating an earlier Step 1 toolkit.** If a previous copy reports a custom exporter when you use the bundled one, ask Codex to rerun the Step 1 toolkit installer from this package with your existing `Step Study/step1_anki/` folder as the destination. Your settings and export are kept.

## Privacy

Setup reads only the Boards Anki packages in Downloads. The export is read-only: your cards, tags and suspensions never change. Never upload your Anki collection or export to a chat.

## Credits and license

Adapted from step1-preclinical 3.0.0, © 2026 Vivian. Version 3.2.1.

Study content and adaptations: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Python programs and launchers: MIT License.
