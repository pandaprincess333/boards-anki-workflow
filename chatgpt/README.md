# Boards Anki Workflow for ChatGPT and Codex

Use Codex in the ChatGPT desktop app to work through practice questions and find matching notes in a local export of your own Anki collection. Choose either Lite package or use both in one **Step Study** project. Each works independently. Pro is optional.

| Choose your exam | Version | What you can practice | Package guide and setup prompt |
| --- | --- | --- | --- |
| Step 1 Preclinical Lite | 3.2.1 | Preclinical concepts, mechanisms and comparisons | [Step 1 README](./Step1-Preclinical-Lite-ChatGPT-Plugin/README.md) |
| Step 2 CK Lite | 2.2.1 | Clinical decisions, algorithms and shelf questions | [Step 2 CK README](./Step2-CK-Lite-ChatGPT-Plugin/README.md) |

## Install your package

1. **Get the Lite ZIP for your exam.** The first GitHub downloads are pending publication. When available, choose the named ChatGPT asset under [Releases](https://github.com/pandaprincess333/boards-anki-workflow/releases).
   - Step 1 uses `Step1-Preclinical-Lite-ChatGPT-Plugin-3.2.1.zip`.
   - Step 2 uses `Step2-CK-Lite-ChatGPT-Plugin-2.2.1.zip`.
2. **Extract the entire ZIP into Downloads.** Keep the resulting folder, including its hidden `.agents` directory. If you want both exams, extract both packages before setup. Each extracted folder contains its own Codex marketplace. Registering the whole repository in Codex can select the Claude plugins.
3. **Prepare Anki.** Install Python 3 and desktop Anki on the same computer. For personal matches, use the profile containing your AnKing v12 notes for the exam. In Anki, open **Tools → Add-ons → Get Add-ons**, enter `2055492159` if AnkiConnect is missing, then restart Anki. Leave the correct profile open for setup.
4. **Create a local project named Step Study** in Codex. In a new chat there, paste the exact prompt from step 3 of your package guide above. If you extracted both packages, start with either guide. Setup looks for compatible packages in the approved location and keeps each exam's files in its own folder.
5. **Check the setup result.** Confirm the expected Lite plugin is enabled and the local export has a positive note count. Keep the extracted folder and your Step Study project. Use that project for future chats.

## Study and refresh

Type a question or share a practice question screenshot. Use `/help` or `/commands` for the enabled commands. If both exams are active, identify the exam when the context is unclear.

| Exam | Study commands | Setup |
| --- | --- | --- |
| Step 1 | `/step1-explain`, `/step1-full`, `/step1-mechanism`, `/step1-compare` | `/step1-setup` |
| Step 2 CK | `/explain`, `/full`, `/algorithm`, `/compare` | `/step2-setup` |

Step 1 also accepts `/explain` and `/compare` when the exam is clear. Searches use a local export, so Anki can be closed between refreshes. To refresh, open Anki in the intended profile and send `/updateanki` in Step Study. With both exams, use `/updateanki step1` or `/updateanki step2` to select one. Keep the full export and collection on your computer.

## Troubleshooting

- **Missing plugin.** Check that you extracted the complete ZIP and granted access to the package. If you see a marketplace called `boards-anki-workflow`, that is the Claude catalog. The Lite catalogs are `boards-anki-step1-preclinical` and `boards-anki-step2-ck`.
- **AnkiConnect unavailable or no notes.** Verify the add-on is enabled, restart Anki and check the active profile and exam tags. The toolkits are in `step1_anki/` and `step2_anki/` inside Step Study. Step 2 requires Step 2 notes and also includes Step 1 and Step 3 background by default.
- **Updating an earlier Step 1 toolkit.** If a previous copy of 3.2.1 reports a custom exporter when you use the bundled exporter, ask Codex to rerun the Step 1 toolkit installer from this corrected package with your existing `Step Study/step1_anki/` folder as the destination. Keep your settings and existing export. If you use a custom exporter, continue using its own refresh workflow.

## Credits and license

These ChatGPT adaptations credit © 2026 Vivian. The Step 1 guide identifies `step1-preclinical` 3.0.0 as its source and the Step 2 guide identifies `step2-ck` 2.0.0. ChatGPT versions are maintained independently.

The [repository license](../LICENSE) covers the Python programs and launchers under MIT and the other content, including skills, templates and guides, under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Each package includes the license and attribution.
