# Boards Anki Workflow for Claude and ChatGPT

Free study workflows for **USMLE Step 1 / preclerkship** and **Step 2 CK / shelf exams**. Your AI assistant answers questions the way UWorld and NBME test them, and ends every medical answer with a table of the matching cards from **your own** AnKing deck, ready to unsuspend.

Your deck never gets uploaded. Small scripts search an export of it on your own computer and read only the matching cards.

## Choose your platform

| | Claude | ChatGPT / Codex |
|---|---|---|
| Editions | Step 1: **step1-preclinical 4.2.0** · Step 2: **step2-ck 3.2.0** | **Step 1 Preclinical Lite 3.2.1** · **Step 2 CK Lite 2.2.1** |
| Runs in | Claude desktop app (paid Claude plan) or Claude Code | Codex in the ChatGPT desktop app |
| Pro add-on | Available ([below](#whats-free-and-whats-pro)) | Not in this repository |
| Install | [Install on Claude](#install-on-claude) | [Install on ChatGPT](#install-on-chatgpt--codex) |
| Maintained by | Vivian | johntitor1048596 (adapted from the Claude editions) |

The two platforms are maintained separately. The ChatGPT Lite editions are adapted from earlier Claude versions (step1-preclinical 3.0.0 and step2-ck 2.0.0), so their commands and features differ from the current Claude editions.

## What you need (both platforms)

- **Anki** with the **AnKing deck (v12)** and the **AnkiConnect** add-on (code `2055492159`)
- **Python 3**
- Your assistant's desktop app on the same computer as Anki

---

## Claude

### What's free and what's Pro

| Feature | Free | Pro |
|---|---|---|
| Deck search + Anki block on every answer (your own cards, relevance, status, retire candidates) | ✅ | ✅ |
| Free-form questions, mechanism-first (Step 1) or decision-first (Step 2) | ✅ | ✅ |
| Question walkthrough | Basic: task, hop chain / decision pivot, answer, objective | Full: answer-key check, answer-choice table with trap types, Gap Assessment with proposed cards |
| Quick modes: `/s1-full`, `/s1-mechanism`, `/s1-compare` · `/s2-full`, `/s2-algorithm`, `/s2-compare` | ✅ | ✅ |
| Command help: `/s1-help`, `/s2-help` | ✅ | ✅ |
| Setup command and automatic reply check | ✅ | ✅ |
| Entry templates: Step 1 condition, drug, physiology, anatomy, molecular, procedure · Step 2 condition, drug, nextstep, physiology, anatomy, procedure, criteria | | ✅ |
| Multi-drug regimen tables in drug entries | | ✅ |
| Gap Assessment and proposed new cards | | ✅ |
| Course material: your lecture slides and `/s1-lecture` (Step 1) | | ✅ |
| SVG flowchart cards for Anki (`/s1-pathway`, `/s2-flowchart`) | | ✅ |

**Get Pro:** [Patreon — link here](https://www.patreon.com/YOUR-PAGE). Subscribers get the Pro add-on files and every update. Pro 2.2.0 needs the free step1-preclinical 4.2.0 / step2-ck 3.2.0.

### Install on Claude

**Claude desktop app** (Mac or Windows, paid Claude plan):

1. Open this repository's [Releases](https://github.com/pandaprincess333/boards-anki-workflow/releases) page and download the newest `.plugin` file for your exam: `step1-preclinical-4.2.0.plugin` and/or `step2-ck-3.2.0.plugin`. (Releases starting with `chatgpt-` are the ChatGPT editions.)
2. In Claude, open **Plugins** and install the file. A newer file replaces the older version.
3. Start a new chat and type `/s1-setup` or `/s2-setup`. Setup installs the search toolkit, connects your Anki deck and runs a test search.
4. Type `/s1-help` or `/s2-help` to see every command.

**Claude Code:**

```
/plugin marketplace add pandaprincess333/boards-anki-workflow
/plugin install step1-preclinical@boards-anki-workflow
/plugin install step2-ck@boards-anki-workflow
```

**Updating:** install the newer `.plugin` file the same way (or run `/plugin marketplace update boards-anki-workflow` in Claude Code), then run `/s1-setup` or `/s2-setup` once if the release notes say so.

Step-by-step setup and usage guides are in [`docs/`](docs/). Every change is listed in the [CHANGELOG](CHANGELOG.md).

---

## ChatGPT / Codex

| Edition | Version | Guide and setup prompt |
|---|---|---|
| Step 1 Preclinical Lite | 3.2.1 | [Step 1 guide](./chatgpt/Step1-Preclinical-Lite-ChatGPT-Plugin/README.md) |
| Step 2 CK Lite | 2.2.1 | [Step 2 CK guide](./chatgpt/Step2-CK-Lite-ChatGPT-Plugin/README.md) |

### Install on ChatGPT / Codex

1. **Download the Lite ZIP** for your exam from [Releases](https://github.com/pandaprincess333/boards-anki-workflow/releases) (the releases whose tags start with `chatgpt-`; the first ChatGPT downloads are pending publication).
2. **Extract the whole ZIP into Downloads,** keeping the hidden `.agents` folder. Don't register this whole repository in Codex: that selects the Claude plugins instead.
3. **Prepare Anki:** Python 3, desktop Anki with your AnKing v12 profile open, AnkiConnect installed.
4. **In Codex, create a local project named Step Study** and paste the setup prompt from your edition's guide.
5. **Check** that the Lite plugin is enabled and the export has a positive note count. Use `/help` for commands and `/updateanki` to refresh.

Full instructions, commands and troubleshooting: [ChatGPT installation guide](./chatgpt/README.md).

---

## Repository layout

| Path | What it is |
|---|---|
| `plugins/step1-preclinical/` | Claude: Step 1 free core plugin (skills, hook, toolkit scripts) |
| `plugins/step2-ck/` | Claude: Step 2 free core plugin |
| `.claude-plugin/marketplace.json` | Claude Code marketplace catalog |
| `docs/` | Claude setup & usage guides (PDF) |
| `scripts/build.sh` | Packages each Claude plugin into `dist/<name>-<version>.plugin` |
| `chatgpt/` | ChatGPT / Codex Lite editions, their guide, changelog and contributor rules |
| `AGENTS.md` | Repository rules for ChatGPT / Codex contributors |

## Contributing

Issues and pull requests are welcome for the free editions: bug reports, better search synonyms, clearer instructions. Branch from `dev` and open pull requests into `dev`. ChatGPT changes stay in `chatgpt/` (see [AGENTS.md](AGENTS.md)). Please don't include anyone's deck export, review data, question-bank text or faculty slides.

## License

Code (scripts, hooks, launchers) is MIT. Instructions, templates and docs are CC BY-NC-SA 4.0: free to use and adapt, not to sell. This applies to both the Claude and ChatGPT editions. See [LICENSE](LICENSE).

## Disclaimer

A study aid, not medical advice. Answers can be wrong; check them against your question bank, references and faculty. Not affiliated with or endorsed by Anthropic, OpenAI, AnKing/AnkiHub, UWorld, NBME, AMBOSS, First Aid or any school.
