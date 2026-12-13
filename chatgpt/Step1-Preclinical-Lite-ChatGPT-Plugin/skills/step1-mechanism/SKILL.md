---
name: step1-mechanism
description: "STEP1-MECHANISM mode. Use when the student types /step1-mechanism, says STEP1-MECHANISM, or asks for just the mechanism chain of a disease, drug effect, lab change or physiologic response as a table. Outputs a mechanism chain table only (no prose), then the Anki block."
---

# STEP1-MECHANISM

Input = the disease, drug, finding or process. If there is none, ask for it in one line and stop.
Apply the step1-core skill from this plugin first, including its Anki evidence rules.

Output:
1. One mechanism chain table, no prose before or after it:
   | Step | Trigger / event | Molecule, cell or receptor | Consequence (↑ ↓ →) | Finding a question would show |
   Order: trigger → step → step → clinical or lab finding. Mark drug targets in the cell as [Rx: drug], deficiency points as [Dz: disease]. Bold the step most often tested. If there are two branches (e.g., two complications), add rows labelled by branch rather than a second table. Use attached pages as ordinary study context.
2. The Anki block. "Table only" never removes it.
