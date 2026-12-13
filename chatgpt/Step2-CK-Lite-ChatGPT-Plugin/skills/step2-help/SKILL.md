---
name: step2-help
description: "Use only for an explicit /help or /commands request scoped to Step 2 CK. Show available commands without accessing Anki. Never use for an ordinary study request."
---

# Step 2 CK Lite command menu

Respond only when the user explicitly types `/help` or `/commands` and the current study context is Step 2. If the exam is ambiguous, ask which exam rather than mixing menus. Return a short list with one-line descriptions. Verify edition availability from the current session or enabled skill surface; do not infer availability from a reference to Pro. Do not browse, search Anki, read deck evidence, or include an Anki block for this command. Do not append the menu to study answers.

If Step 2 Pro is confirmed active and its help skill is available, defer to it for the combined menu. Otherwise show Lite commands only.
/explain, /full, /algorithm, /compare, /step2-setup, /help (alias /commands).
Pro modes are not available in Lite; do not show them as commands the student can run.

Include **`/updateanki`** (refresh the local Step 2 export with desktop Anki open) only when the matching `step2-updateanki` skill is enabled. Do not run it when showing the help menu.
