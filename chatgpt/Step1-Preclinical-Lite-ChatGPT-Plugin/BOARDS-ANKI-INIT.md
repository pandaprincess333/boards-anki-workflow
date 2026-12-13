# Initialize Step 1 Preclinical Lite

This file is invoked by the student from the **Step Study** local project. The package is fixed: **Step 1 Preclinical Lite**, plugin ID `step1-preclinical`. Do not ask the student to choose an exam, edition, or version. Verify that the adjacent `plugin.json` identifies this release. Stay on this computer using desktop Codex, **Local / This computer**, not Cloud.

## Confirm the project before doing any setup

Verify this local chat is in the student’s intended daily study project, named **Step Study**. If it is not, stop before installing the toolkit and tell the student to open or create **Step Study** as their local project and paste the prompt there. Never write the toolkit into the extracted package folder. Once the project is confirmed, use that same folder as the final study root.

## Install the packaged edition

Inventory and deduplicate globally using the next section before installing anything. The entries below identify what this archive provides. Use the verified extracted package folder in Downloads as the marketplace source. Its marketplace name is `boards-anki-step1-preclinical`. Do not read unrelated Downloads files. If the Codex CLI is available, register the exact folder using `codex plugin marketplace add <absolute extracted folder path>`; then use `codex plugin add <selector>` for the needed entries. Pass paths as arguments, not unquoted text. If permission or a desktop click is needed, describe the exact **Plugins** steps and continue after confirmation. If an identically named marketplace points at a different package, don't remove or replace it silently; show the student the correct local source. If you cannot verify installation, name the blocker. Do not change unrelated plugins; after the initial package, follow the available-package rule below.

1. Install and enable `step1-preclinical@boards-anki-step1-preclinical` from this package. Pro is installed only if its own local package is available.

Confirm the required plugin(s) are enabled. Use the extracted folder as a temporary local project only if registration from Step Study isn't available. Resume daily study from Step Study. Keep the matched Anki source local and do not upload it.

## Install other available Boards Anki packages

Within the approved location, inspect only recognized extracted Boards Anki package roots and their marketplace/manifest metadata. Also check for recognizable Boards Anki ZIPs by name; if one has not been extracted, tell the student to unzip it, then resume setup. Do not read unrelated Downloads files. An older all-four local marketplace is also eligible if present. The allowed plugin IDs are exactly step1-preclinical, step1-preclinical-pro, step2-ck, and step2-ck-pro. Use the root package's preset identity to start, then install **all four IDs that are actually available**, not just that starting edition. Never download missing editions or recommend a purchase as part of setup.

Resolve duplicate IDs by keeping an already enabled same-or-newer compatible version; otherwise prefer the highest available version from the verified local packages (compare version numbers numerically). Do not ask the student to choose a version. If a duplicate needs an explicit update or switch, report the exact click needed instead of enabling two copies. Avoid reinstalling an already suitable plugin. Install the matching Lite before either Pro; if the free core is unavailable, defer that Pro and report why. Finish all unblocked installs and report installed, already enabled, missing, or blocked editions separately. A folder access request or an Anki profile decision may still need the student.

## Create or update the local toolkit

- Prepare a separate toolkit for each exam whose Lite or Pro is enabled and available from a verified package. Use the newest enabled Pro toolkit for that exam when available; otherwise use Lite. The target instructions below refer to this starting package; for the other exam use the equivalent folder and paths from its own manifest and setup assets. Use the current Step Study project folder. Its default location is `~/Documents/Step Study`. Install this package's toolkit into its `step1_anki` subfolder, using `skills/step1-setup/assets/install_toolkit.py --destination <absolute Step Study/step1_anki path>` with Python 3. Keep spaces in the destination as part of one argument. Use this Lite installer only if the matching Pro toolkit is not selected for this exam.
- Reuse that subfolder if it already exists. Keep settings, exports, and existing project instructions. Do not move, copy, delete, or replace an older toolkit elsewhere. If a different existing toolkit was explicitly selected, keep it or stop and explain the access issue.
- Add or update only a clearly marked Boards Anki section in the daily project's `AGENTS.md`, preserving unrelated guidance. For Step 1, point it at `step1_anki/search_deck_step1.py` and its existing export. Tell it to run small local searches and use the renderer's verified rows and exact `nid:` line, never upload the full export or make Anki changes. Preserve the other exam's settings. If existing instructions conflict, pause before modifying them.

## Connect and verify

- For first-time Anki setup, tell the student to open **desktop Anki → Tools → Add-ons → Get Add-ons**, enter `2055492159`, and confirm. If AnkiConnect is listed and enabled, do not install it again. After installing or enabling it, have the student quit Anki completely (Mac: **⌘Q**), reopen it, select the intended profile, and leave Anki open for the export. Keep the add-on's default local-only settings.
- If a current export is already valid, it can be searched without Anki running. Otherwise verify the AnkiConnect response locally before exporting. If it does not respond, check that desktop Anki is open, AnkiConnect is enabled, and Anki was restarted after installation. Do not report a successful connection that you did not verify. Use the package's read-only exporter to write the local export and manifest; do not modify Anki cards, tags, or suspension.
- Use `search_deck_step1.py info` from the toolkit to verify a positive note count and export freshness. Run one read-only sample lookup and check its rendered Browse line if matching cards are found. If a search finds no cards, report that accurately, and try one different Step 1 topic if needed. Leave Anki closed for routine lookup; open it for refreshes only.
- Report what is verified, what remains blocked, and the exact local Step Study project to use. Mention `/help` as optional. Never claim success if the plugin, export, or local search could not be verified.
