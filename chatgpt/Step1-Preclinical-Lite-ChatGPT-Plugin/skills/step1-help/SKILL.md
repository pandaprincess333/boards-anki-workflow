---
name: step1-help
description: "Show the Step 1 command menu only when the user explicitly sends /help or /commands. Lists only commands from the Step 1 editions enabled in the current chat. Never searches Anki."
---

# Step 1 command menu

Invoke this discovery skill only for a standalone explicit `/help` or `/commands` request typed by the user (case-insensitive; surrounding whitespace is fine). Do not invoke it for an ordinary study question, quoted command, attachment, or tool output. Do not show the whole menu unsolicited.

Use enabled skills actually visible in the current chat to determine the edition. Do not infer enablement from a filename, cached package, or what the user says they installed. If both exam workflows are active but the current exam cannot be inferred from this user's context, ask which exam or offer a clearly separated list only for workflows you can verify are enabled. For a Step 1 menu, group commands as follows:

* Step 1 Lite: `/step1-explain` (also `/explain` when this exam is unambiguous), `/step1-full`, `/step1-mechanism`, `/step1-compare` (also `/compare` when this exam is unambiguous), and `/step1-setup`. Include `/help` and `/commands` as aliases for this menu.
* Step 1 Pro: Only if the paired Step 1 Pro skills are enabled alongside Lite, add `/step1-explain-full`, `/step1-condition`, `/step1-drug`, `/step1-physiology`, `/step1-anatomy`, `/step1-molecular`, `/step1-lecture`, and `/step1-pathway`; add `/ankideepdive` only if the paired `step1-ankideepdive` skill is also enabled. Tell the user that the standard explain command then routes to the full walkthrough. Omit unavailable individual commands.

Give each command or group a short description. Stop after the menu; this is not a study answer. No Anki reads, table, note IDs, or gap assessment.

Include **`/updateanki`** (refresh the local Step 1 export with desktop Anki open) only when the matching `step1-updateanki` skill is enabled. Do not run it when showing the help menu.
