---
name: full
description: "For a Step 2 CK or shelf topic or /full, produce decision pivots, a reasoning summary and a decision table."
---

# STEP2-FULL

Apply the step2-core skill from this plugin first, including its Anki evidence rules.

Output, in order:
1. Stem analysis: the decision pivots (or, for a topic, the pivots that decide it on exams)
2. Reasoning: stepwise, following the decision priority order (stability first)
3. Decision table: If X → do Y, with rationale (Notion-ready, single-line cells)
4. Anki block (no Gap Assessment; if a practice question stem was pasted, use the question walkthrough instead)
