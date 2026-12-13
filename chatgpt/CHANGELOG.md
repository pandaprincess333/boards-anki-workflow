# ChatGPT Lite changelog

## Unreleased

First integration of the two existing free ChatGPT packages into Boards Anki Workflow. The versions and adaptation credits below come from each package's manifest and README.

| Edition | ChatGPT version | Credited Claude source |
| --- | --- | --- |
| [Step 1 Preclinical Lite](./Step1-Preclinical-Lite-ChatGPT-Plugin/README.md) | 3.2.1 | `step1-preclinical` 3.0.0 |
| [Step 2 CK Lite](./Step2-CK-Lite-ChatGPT-Plugin/README.md) | 2.2.1 | `step2-ck` 2.0.0 |

- Preserved each package's local `.agents/plugins/marketplace.json`, root manifest, setup prompt, skills, scripts and license. Both marketplaces resolve their single plugin from `./` inside the extracted folder.
- Added a [guide](./README.md) for selecting an exam, extracting the ZIP, setting up Step Study and troubleshooting. Kept independent ZIPs and the original automatic discovery of compatible local packages.
- Added ChatGPT development instructions and scoped Git exclusions. The shared root marketplace continues to list the Claude plugins.
- Fixed repeated Step 1 `/updateanki` refreshes by recognizing the bundled `export_anki_step1_s1-v2` label. The updater still checks for custom exporters and wrong-exam folders.

### Known limitations

- Install from the extracted package folder. Direct repository registration in Codex can select Claude's catalog.
- Desktop setup through the conversational prompt and installation from a published branch still need live verification.
