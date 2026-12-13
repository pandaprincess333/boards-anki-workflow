# Boards Anki Workflow for ChatGPT

Free study helpers for **Codex in the ChatGPT desktop app**. Ask a question or upload a practice question, and every answer ends with the matching cards from **your own** AnKing deck. Your deck stays on your computer.

## Choose your exam

| Exam | Shows up in ChatGPT as | Download | Setup guide |
|---|---|---|---|
| Step 1 / preclerkship | **Step 1 Preclinical Lite** (version 3.2.1) | `Step1-Preclinical-Lite-ChatGPT-Plugin.zip` | [Step 1 setup guide](./Step1-Preclinical-Lite-ChatGPT-Plugin/README.md) |
| Step 2 CK / shelf | **Step 2 CK Lite** (version 2.2.1) | `Step2-CK-Lite-ChatGPT-Plugin.zip` | [Step 2 CK setup guide](./Step2-CK-Lite-ChatGPT-Plugin/README.md) |

Everything happens in **Codex** in the ChatGPT desktop app, not in a regular ChatGPT chat. Both ZIPs are in the [ChatGPT downloads](https://github.com/pandaprincess333/boards-anki-workflow/releases?q=chatgpt&expanded=true). Follow your exam's setup guide: eight short steps, about 10 minutes, with a prompt you copy and paste.

"Lite" is the free edition. A paid ChatGPT edition isn't available.

## Studying for both exams

1. Download **both** ZIPs and unzip **both** into Downloads before you paste a setup prompt.
2. Follow either setup guide. Setup finds both packages and installs both into the same **Step Study** project, each with its own folder (`step1_anki`, `step2_anki`).
3. Then run both settings commands: `/step1-setup` and `/step2-setup`.
4. Refresh one exam at a time: `/updateanki step1` or `/updateanki step2`.
5. `/help` may list only one exam's commands; each setup guide has the full list.
6. Say which exam you mean when a question could be either (or start the chat with a Step 1 or Step 2 command).

## Common problems

| Problem | Fix |
|---|---|
| "AnkiConnect couldn't be reached" | Anki must be open in your study profile. Check `http://127.0.0.1:8765` in your browser shows **AnkiConnect v.6**. If it does, allow ChatGPT's request to connect to Anki, or double-click the **Refresh-Step1-Export** / **Refresh-Step2-Export** file in your Step Study folder. Details in each setup guide |
| ChatGPT can't open Downloads or nothing installs | You're in a regular ChatGPT chat. Switch to **Codex**, open the **Step Study** project and paste the setup prompt again |
| Setup can't find the package | Unzip the ZIP into **Downloads** and keep the folder name. Don't use GitHub's **Code → Download ZIP** |
| A catalog named `boards-anki-workflow` appears | That's the Claude version. Use the ChatGPT ZIPs above |
| "No notes" or a count of 0 | The open Anki profile doesn't have the AnKing deck for that exam. Switch profiles and refresh |

## For contributors

Development rules: [AGENTS.md](./AGENTS.md). Changes: [CHANGELOG.md](./CHANGELOG.md).

## Credits and license

Adapted from Vivian's Claude editions (Step 1 from step1-preclinical 3.0.0, Step 2 from step2-ck 2.0.0), © 2026 Vivian. ChatGPT versions are numbered separately from the Claude ones.

The [repository license](../LICENSE) covers the Python programs and launchers under MIT and everything else, including skills, templates and guides, under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Each package includes the license and attribution.
