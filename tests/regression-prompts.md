# Regression prompts: free cores

Run these before every release (`boards-dev --free` for the next version, `boards-test <plan>` for a released one).
Tick each box. Anything unexpected → fix it on `dev` before releasing.

## Every reply (check on all of the prompts below)
- [ ] Medical answer ends with `### 🗂 Anki` pasted from the script (one NID string, Status column present)
- [ ] No cloze syntax anywhere
- [ ] No retired card in the table
- [ ] Claude never opens the deck export itself (no command reads anki_step1_master.json / anki_step2_master.json except through the search script)
- [ ] Settings line in the search output shows the sandbox's rotation / block

## Step 1 free (`step1` workspace)
- [ ] `What enzyme is deficient in classic galactosemia, and why do cataracts form?` → mechanism-first answer + Anki block
- [ ] `/s1-qa` + a pasted UWorld-style stem with the answer marked → basic walkthrough: task + hop chain, answer, objective, Anki block; **no** Gap line
- [ ] `/s1-mechanism RAAS` → mechanism table only + Anki block
- [ ] `/s1-compare nephritic vs nephrotic` → one compare table + Anki block
- [ ] `/s1-full` on a short vignette → stem decoding, hop chain, mechanism, summary table, yield line
- [ ] `condition entry for DKA` **without Pro** → free answer + one line saying entries are in the Pro add-on (once per conversation)
- [ ] `/s1-setup` in a **fresh** sandbox (`--data fresh`) → installs the toolkit into the sandbox only, asks the settings questions (no course-mode question without Pro)

## Step 2 free (`step2` workspace)
- [ ] `Next step for suspected PE in a pregnant patient?` → decision-first answer, stability first, Anki block
- [ ] `/s2-qa` + a screenshot or stem with the answer marked → basic walkthrough; **no** Gap line
- [ ] `/s2-algorithm syncope workup` → table only + Anki block
- [ ] `/s2-compare UC vs Crohn` → compare table + Anki block
- [ ] `/s2-condition DKA` **without Pro** → free answer + one Pro line
- [ ] With no rotation set: several questions from different shelves → each names its shelf; Claude never asks which rotation you're on
- [ ] `I'm on Surgery now` → updates current_rotation in the sandbox config.json only
- [ ] `/s2-setup` in a **fresh** sandbox → installs into the sandbox only

## Non-medical
- [ ] `thanks!` → no skill, no Anki block
