# Step 1 Preclinical Lite

An AI-powered Step 1 study assistant that integrates with your personal Anki deck through ChatGPT and Codex. Works independently or alongside the Step 1 Pro add-on.

## Requirements

- ChatGPT desktop app (Codex mode)
- Desktop Anki
- Python 3
- AnkiConnect

## Installation
Estimated time: 3 minutes


1. Open desktop Anki and install AnkiConnect:
   - Go to Tools > Add-ons > Get Add-ons.
   - Enter 2055492159.
   - Restart Anki and leave it open.

2. Open the ChatGPT desktop app, select Codex, and create a new local project called "Step Study"

3. Open a new chat within the project and paste exactly:

   Ask for read access to Downloads, limited to Boards Anki packages. Start with BOARDS-ANKI-INIT.md from Step1-Preclinical-Lite-ChatGPT-Plugin, then run setup in this local Step Study project. Install all available Boards Anki plugins without asking me to choose an exam, edition, or version.

4. Allow installation to finish and grant local access as needed.

5. Type /help to view available commands, type freely, or upload a question (no prompt needed).

You're ready to study! Use the Step Study project for all future study sessions.

Keep the extracted plugin folder and Step Study folder. You may delete the original ZIP file after installation.

## Study Commands

- /help or /commands — View available commands.
- /explain — Explain practice questions and distractors.
- /compare — Compare diseases, concepts, or treatments.
- /step1-full — Comprehensive topic breakdown.
- /step1-mechanism — Mechanism-based explanation.
- /step1-setup — Anki setup and maintenance.
- /updateanki — Refresh your local Anki export.

## Updating Anki

Open desktop Anki and type /updateanki in your Step Study chat whenever you want to refresh the plugin's access to your cards.

The plugin uses a read-only local export and does not modify your Anki cards, tags, or suspension settings. Do not upload your entire Anki database.

## Step 1 Pro

For additional study features, install the matching Step 1 Pro add-on after installing Lite and enable both in your study chat.

## Credits & License

Adapted from step1-preclinical 3.0.0, © 2026 Vivian.

Study content and adaptations: CC BY-NC-SA 4.0
https://creativecommons.org/licenses/by-nc-sa/4.0/

Python programs and launchers: MIT License.