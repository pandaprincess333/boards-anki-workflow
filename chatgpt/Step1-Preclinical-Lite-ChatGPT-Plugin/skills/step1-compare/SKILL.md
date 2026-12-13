---
name: step1-compare
description: "STEP1-COMPARE mode. Use when the student types /step1-compare (or /compare in an unambiguous Step 1 chat), says STEP1-COMPARE, or asks to compare or tell apart two or more look-alike items side by side (nephritic vs nephrotic, members of a drug class, bugs that look alike, enzyme deficiencies, hypersensitivity types). Outputs a compare table, then the Anki block. For a full condition or drug comparison entry, use step1-condition or step1-drug (Type C, Pro add-on) instead when available."
---

# STEP1-COMPARE

Input = one or more named items. If no item is named, ask what to compare or review in one line. Apply step1-core and its Anki evidence rules.

For multiple items use one search group per item and one verified study block. In a regular chat the student can enter each group on a separate line in the Matches launcher.

Output for two or more items:
1. State the shared underlying logic in one line when there is a genuine commonality.
2. Use a compact `Feature | Item A | Item B` comparison. Put the decision-changing discriminator first for each item, followed only by useful contrast in mechanism, presentation, labs, pathology, or therapy. Bold what actually changes the answer.
3. Close the teaching section with one `Pick [item] when [strongest distinct clue]` line per item.
4. End with the verified Anki block.

For a single named item, use a vertical `Field | Content` table with core logic, decisive cue, and useful pitfalls where relevant, then the Anki block. Do not invent a comparator.

For management questions, point to at most one First Aid flowchart only if you can verify both the exact edition and printed page for that specific figure from a readable supplied page or authorized source. Otherwise omit the reference. If you create an original decision table, do not attribute it to First Aid.
