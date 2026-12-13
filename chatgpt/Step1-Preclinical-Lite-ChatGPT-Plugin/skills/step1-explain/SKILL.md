---
name: step1-explain
description: "Q/A ANALYSIS, basic walkthrough (STEP1-EXPLAIN). Use when the student types /step1-explain (or /explain in an unambiguous Step 1 chat), says STEP1-EXPLAIN, pastes a practice question stem, or shares a screenshot of a UWorld, NBME, CBSE, AMBOSS or school block-exam question and asks to walk through it or why an answer is right. If the Pro add-on's step1-explain-full skill is available, use that instead. Gives the task and hop chain, the answer with its reasoning, the educational objective and the Anki block."
---

# STEP1-EXPLAIN (basic) — question walkthrough


Input = the question the student pasted or attached (screenshot, text stem, or several questions: handle each in turn, each with its own Anki block). If there is no question, ask for it in one line and stop.
Apply the step1-core skill from this plugin first, including its Anki evidence rules.

If the companion step1-explain-full skill is available, the Pro walkthrough takes priority.

Answer key: the answer marked in the screenshot (or stated by the student) is the key. Distinguish a marked correct answer from the student's own selection. Identify any text the screenshot cuts off. If none is marked, say "No answer marked — answering independently" on the first line and use your own answer. If the key looks wrong against current board sources, explain the key, then add one line naming the specific fact that conflicts.

Output, in this order:

1) DECISIVE CLUE AND TASK
Open the teaching with **Decisive clue:** the single finding or mechanism that makes the right choice win. Immediately follow it with **Closest distractor(s):** only one or two genuinely tempting choices, naming the specific clue that rules each out here. Then continue with the task and hop chain. If the evidence cannot select one choice, state which discriminator is missing; do not fabricate it.
→ "This is a ___ question, [1 / 2 / 3]-hop" (diagnosis, mechanism, drug, micro, genetics, pathology, anatomy/embryology, physiology change, biostatistics, ethics, or pure recall)
→ "This question is testing whether you know: ______"

2) HOP CHAIN
The 2–4 answer-relevant clues, most specific first, then:
→ [key findings] → [diagnosis or process] → [the attribute asked] = answer

3) THE ANSWER
The correct choice and 2–3 sentences on why it fits every key finding. Do not repeat the opening distractor lines or catalog implausible alternatives.

4) EDUCATIONAL OBJECTIVE
One generalizable rule, one line: "If [finding / scenario] → think [diagnosis / process] → the tested attribute is [answer] because [mechanism]." Then: Yield: High / Medium / Low · System · Discipline (⭐ MULTI-SYSTEM if 2+).

5) ANKI BLOCK
Apply Anki evidence with 3–6 topic concepts including the specific attribute asked. Finish with Anki. No Gap Assessment and no proposed cards in the basic walkthrough.
