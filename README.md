# Boards Anki Workflow

Free USMLE study helpers for **Step 1 / preclerkship** and **Step 2 CK / shelf exams**. Ask a question or paste a practice question, and your AI assistant explains it the way UWorld and NBME test it, then lists the matching cards from **your own** AnKing deck so you know what to unsuspend.

Your deck never leaves your computer: small scripts on your computer search a copy of it and show only the matching cards.

## Which one do you use?

| I study with… | Step 1 | Step 2 CK | Then |
|---|---|---|---|
| **Claude** (desktop app) | [⬇ Download Step 1 for Claude](https://github.com/pandaprincess333/boards-anki-workflow/releases/latest/download/Step1-Free-for-Claude.plugin) | [⬇ Download Step 2 for Claude](https://github.com/pandaprincess333/boards-anki-workflow/releases/latest/download/Step2-Free-for-Claude.plugin) | [Set up on Claude ↓](#set-up-on-claude) |
| **ChatGPT** (desktop app, Codex) | [ChatGPT downloads](https://github.com/pandaprincess333/boards-anki-workflow/releases?q=chatgpt&expanded=true) | [ChatGPT downloads](https://github.com/pandaprincess333/boards-anki-workflow/releases?q=chatgpt&expanded=true) | [Set up on ChatGPT ↓](#set-up-on-chatgpt) |

Studying for both exams? Download both files for your assistant. Each exam works on its own.

---

## Before you start (both assistants, about 10 minutes)

1. **Anki on your computer** (not only on your phone), with the **AnKing deck (v12)**.
2. **The AnkiConnect add-on.** In Anki: **Tools → Add-ons → Get Add-ons**, type `2055492159`, click **OK**, then quit and reopen Anki.
   *You should see:* "AnkiConnect" in the list under **Tools → Add-ons**.
3. **Python 3.**
   - **Mac:** usually already there. If it isn't, the first refresh makes macOS offer to install "command line developer tools": click **Install**, wait, then run the refresh again.
   - **Windows:** install it from [python.org](https://www.python.org/downloads/). On the first installer screen, tick **"Add python.exe to PATH"**.
4. **Leave Anki open** while you set up.

---

## Set up on Claude

You need the **Claude desktop app** (Mac or Windows) on a paid Claude plan.

| | Step 1 | Step 2 CK |
|---|---|---|
| File you downloaded | `Step1-Free-for-Claude.plugin` | `Step2-Free-for-Claude.plugin` |
| Setup command | `/s1-setup` | `/s2-setup` |
| Folder it creates in Documents | `step1_anki` | `step2_anki` |
| Refresh shortcut in that folder | **Refresh Step 1 Export** | **Refresh Step 2 Export** |
| List of commands | `/s1-help` | `/s2-help` |

1. **Install the file.** In the Claude desktop app, open **Plugins** in the sidebar (called **Customize** in some versions) and install the file you downloaded.
   *You should see:* a plugin named **step1-preclinical** (Step 1) or **step2-ck** (Step 2), switched on.
2. **Start a new chat and type the setup command** (`/s1-setup` or `/s2-setup`).
3. **Allow the folder.** Claude asks to use your **Documents** folder so it can create the `step1_anki` / `step2_anki` folder. Click **Allow**.
4. **Run the refresh once,** with Anki open. Open that folder in Documents and double-click **Refresh Step 1 Export** (or **Step 2**).
   - **Mac, first time only:** macOS may block the file. Close the message, open **System Settings → Privacy & Security**, scroll down to **Security** and click **Open Anyway**. (On macOS 14 or earlier, you can right-click the file → **Open** → **Open** instead.)
   - **Windows:** double-click the file ending in **(Windows)**.

   *You should see:* a window that says **"Wrote … notes"** and ends with **"Done"**. Then tell Claude "done".
5. **Answer Claude's few questions** (your current block or rotation, and any personal tags). Skip anything you don't use.
   *You should see:* a test table of **your own** Anki cards. You're set up.

**Every day:** ask questions in a normal chat, or paste a practice question or screenshot. Every answer ends with a table of your matching cards.
**Once a week:** run the refresh again (step 4) so new reviews and unsuspends show up.
**Updating:** download the new file from the links above and install it the same way. It replaces the old one. Run the setup command once if the release notes say so.

<details>
<summary><b>Optional: a Claude project for each exam</b> (recommended if you study for both)</summary>

A project keeps Step 1 and Step 2 answers from mixing. In Claude, create a **Project** for each exam, open its **instructions**, paste the matching text, and start your study chats inside it.

**Step 1 project:**

```
For any medical or basic-science question, load the step1-preclinical:s1-core
skill before answering and follow it. For a pasted question or screenshot, use
/s1-qa. Never use step2-ck or step2-ck-pro skills in this project.
Questions about setup or this workflow need no Anki table.
```

**Step 2 project:**

```
For any medical question, load the step2-ck:s2-core skill before answering and
follow it. For a pasted question or screenshot, use /s2-qa. Never use
step1-preclinical or step1-preclinical-pro skills in this project.
Questions about setup or this workflow need no Anki table.
```

</details>

### Pro (optional)

Pro adds full question walkthroughs with answer-choice tables, structured entries (condition, drug, physiology, anatomy, molecular and procedure for Step 1; condition, drug, next step, physiology, anatomy, procedure and criteria for Step 2), Gap Assessments with proposed new cards, lecture breakdowns and flowchart cards. **Get Pro:** [Patreon](https://www.patreon.com/cw/PandaPrincess333). You install the Pro file the same way, after the free one.

---

## Set up on ChatGPT

You need the **ChatGPT desktop app** and its **Codex** mode: setup doesn't work in a regular ChatGPT chat or on chatgpt.com. Setup takes about 10 minutes.

1. **Download** the ZIP for your exam from the [ChatGPT downloads](https://github.com/pandaprincess333/boards-anki-workflow/releases?q=chatgpt&expanded=true): `Step1-Preclinical-Lite-ChatGPT-Plugin.zip` and/or `Step2-CK-Lite-ChatGPT-Plugin.zip`.
2. **Follow the setup guide for your exam.** It walks you through unzipping into Downloads, creating a **Step Study** project in **Codex** and pasting one setup prompt:
   - [Step 1 for ChatGPT: setup guide](./chatgpt/Step1-Preclinical-Lite-ChatGPT-Plugin/README.md)
   - [Step 2 CK for ChatGPT: setup guide](./chatgpt/Step2-CK-Lite-ChatGPT-Plugin/README.md)

In ChatGPT the plugins are called **Step 1 Preclinical Lite** and **Step 2 CK Lite** ("Lite" = free). Studying for both exams? Unzip both ZIPs first, then follow either guide: see [Studying for both exams](./chatgpt/README.md#studying-for-both-exams). The ChatGPT editions have their own commands; type `/help` in ChatGPT to see them.

---

## What you get for free

| What you want | Claude · Step 1 | Claude · Step 2 CK | ChatGPT | What you get |
|---|---|---|---|---|
| **Walk through a practice question** | `/s1-qa`, or just paste the question or a screenshot | `/s2-qa`, or just paste it | Step 1: `/step1-explain` · Step 2: `/explain`, or upload a screenshot | What the question is really asking, the key clue (Step 1: the chain of reasoning · Step 2: the decision point), the answer and why, and the takeaway to remember |
| **Ask anything** | Just type | Just type | Just type | A direct answer: mechanism first for Step 1, next-step decision first for Step 2 |
| **Deep dive on a topic or question** | `/s1-full` | `/s2-full` | Step 1: `/step1-full` · Step 2: `/full` | Step 1: decoding the stem, the reasoning chain, the mechanism and a summary table · Step 2: stem analysis, reasoning and a decision table |
| **Just the mechanism** | `/s1-mechanism` | — | `/step1-mechanism` | The cause → effect chain as one table |
| **Workup or management algorithm** | — | `/s2-algorithm` | `/algorithm` | The algorithm as a step-by-step table |
| **Tell look-alikes apart** | `/s1-compare` | `/s2-compare` | Step 1: `/step1-compare` · Step 2: `/compare` | A side-by-side table of the differences that get tested |
| **Your own Anki cards, every time** | Automatic | Automatic | Automatic | Every answer ends with a table of the matching cards from **your** AnKing deck and one search line to paste into Anki's **Browse**, so you know exactly what to unsuspend |
| **See all commands** | `/s1-help` | `/s2-help` | `/help` | Every command, and which one to use for what |
| **Setup and weekly refresh** | `/s1-setup` | `/s2-setup` | `/step1-setup` · `/step2-setup` · weekly `/updateanki` | Installs the small search scripts, connects your deck, and keeps your card list fresh |

Pro (Claude, optional) adds full walkthroughs with answer-choice tables, structured entries and proposed new cards: see [Pro](#pro-optional). ChatGPT commands belong to the separately maintained ChatGPT editions; type `/help` there for the current list.

---

## Words you'll see

| Word | Meaning |
|---|---|
| **Plugin** | The file you install in your assistant's desktop app |
| **Refresh / export** | A copy of your deck that the search reads. Refresh it weekly |
| **Anki table / Anki block** | The list of your matching cards at the end of each answer |
| **NID** | A card's ID. Each table ends with a `nid:` search line: paste it into Anki's **Browse** to find those cards |
| **Free / Pro** | Free is everything on this page. Pro is the optional paid add-on |

## Help

**Claude:**

| You see | Do this |
|---|---|
| "Plugin not loaded", or no Anki table | Check the plugin is switched on, start a new chat, and run the setup command again |
| "Anki deck not reachable", or Claude can't find the folder | Open the chat in the desktop app on the computer that has Anki. Then choose **+ → Add folder** and pick `step1_anki` or `step2_anki` |
| `NO_DECK` | You haven't run the refresh yet. Open Anki and double-click the refresh shortcut |
| "Could not reach AnkiConnect" | Open Anki, check that AnkiConnect is listed under **Tools → Add-ons**, restart Anki, and refresh again |
| "No AnKing … notes found" | Anki is open on a profile without the AnKing deck, or the deck is older than v12. Switch profiles or update the deck, then refresh |
| ⚠️ STALE under the table | Your export is more than a week old. Run the refresh |
| Mac blocks the refresh shortcut | **System Settings → Privacy & Security → Open Anyway** (step 4 of the setup) |
| `python3` not found | Mac: run `xcode-select --install` in Terminal. Windows: reinstall Python with **"Add python.exe to PATH"** ticked |
| "… is part of the Pro add-on" | That feature needs Pro. If you're a member, check the Pro plugin is installed and switched on, then start a new chat |
| "Install the free … plugin" | Pro is installed without the free plugin. Install the free one too |

**Not sure what to type?** `/s1-help` or `/s2-help` lists every command.

**ChatGPT:** see the troubleshooting in your exam's [setup guide](#set-up-on-chatgpt).

Still stuck? [Open an issue](https://github.com/pandaprincess333/boards-anki-workflow/issues/new) and describe what you see (never attach your deck export).

---

<details>
<summary><b>Advanced: Claude Code, versions, repository layout, contributing</b></summary>

### Claude Code

```
/plugin marketplace add pandaprincess333/boards-anki-workflow
/plugin install step1-preclinical@boards-anki-workflow
/plugin install step2-ck@boards-anki-workflow
```

Update with `/plugin marketplace update boards-anki-workflow`.

### Versions

| Edition | Current version | Plugin ID |
|---|---|---|
| Step 1 for Claude (free) | 4.3.0 | `step1-preclinical` |
| Step 2 for Claude (free) | 3.3.0 | `step2-ck` |
| Step 1 for ChatGPT (free): Step 1 Preclinical Lite | 3.2.1 (adapted from Claude 3.0.0) | `step1-preclinical` (ChatGPT catalog `boards-anki-step1-preclinical`) |
| Step 2 for ChatGPT (free): Step 2 CK Lite | 2.2.1 (adapted from Claude 2.0.0) | `step2-ck` (ChatGPT catalog `boards-anki-step2-ck`) |

Version numbers are separate per assistant, so a ChatGPT number isn't comparable to a Claude one. Every change: [CHANGELOG](CHANGELOG.md) (Claude) · [ChatGPT changelog](chatgpt/CHANGELOG.md).

### Repository layout

| Path | What it is |
|---|---|
| `plugins/step1-preclinical/`, `plugins/step2-ck/` | Claude free plugins (skills, reply check, search scripts) |
| `.claude-plugin/marketplace.json` | Claude Code catalog |
| `scripts/build.sh` | Packages each Claude plugin |
| `chatgpt/` | ChatGPT / Codex editions, guide, changelog and contributor rules |
| `AGENTS.md` | Rules for ChatGPT / Codex contributors |

### Contributing

Bug reports and pull requests are welcome: better search synonyms, clearer instructions. Branch from `dev` and open pull requests into `dev`; ChatGPT changes stay in `chatgpt/` (see [AGENTS.md](AGENTS.md)). Never include anyone's deck export, review data, question-bank text or faculty slides.

</details>

## License

Code (scripts, hooks, launchers) is MIT. Instructions, templates and docs are CC BY-NC-SA 4.0: free to use and adapt, not to sell. Applies to both the Claude and ChatGPT editions. See [LICENSE](LICENSE).

## Disclaimer

A study aid, not medical advice. Answers can be wrong; check them against your question bank, references and faculty. Not affiliated with or endorsed by Anthropic, OpenAI, AnKing/AnkiHub, UWorld, NBME, AMBOSS, First Aid or any school.
