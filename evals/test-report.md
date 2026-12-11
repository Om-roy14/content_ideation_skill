# Test Report: travifai-marketing-content-ideation (post-audit version)

**Method.** The skill author (the same assistant that revised it) followed the new `SKILL.md` and the references it routes to for each prompt in `evals.json`, with `brand-profile.md` deliberately unfilled. Outputs are in `evals/outputs/`. `python3 evals/run_checks.py` runs 95 mechanical assertions; judgment-based expectations were graded by hand below. **Limitation:** the same assistant wrote the skill and ran the tests, no independent model or human has graded the outputs, and there was no baseline (no-skill) run. Treat results as a regression check, not proof of quality. Fixtures for T6 and T9 are fictional.

## Results

| # | Test | Auto checks | Manual verdict | Weaknesses found in round 1 | Correction |
|---|---|---|---|---|---|
| 1 | 20 Reel ideas | 7/7 | **Pass with caveat** | Idea 11 spoke a fact-like number outside a slot. With an empty profile the ideas are brand-neutral and several (packing, card checks) would work for any brand. | Number slotted. Skill now requires a closing line asking for the 5 facts that make output Travifai-specific. Caveat stays: ideas cannot be truly Travifai-specific until the profile is filled. |
| 2 | Complete Reel script | 9/9 | **Pass** | None on checks. Word count 75, lock-in at 0:03–0:12, re-hook at 0:20. Assumption (jet-lag resonance) is labelled. | none |
| 3 | 10 hooks | 6/6 | **Pass** | Hook 7 uses an illustrative "40-minute ride"; acceptable as a hypothetical. Skill gate 1 now says hypothetical numbers are fine, facts are slotted. | gate wording clarified |
| 4 | 7-day calendar | 5/5 | **Pass** | Plan is light by design (capacity unknown). | none |
| 5 | Campaign | 4/4 | **Pass with caveat** | No dates or offers possible, so phases are relative (weeks 1–6) and the enquiry phase is conditional. Core idea is an Assumption. | none (limitation: needs profile) |
| 6 | Competitor (fixture) | 5/5 | **Pass** | Initial check flagged false positives (citations counted as numbers); check fixed, output unchanged. | check fixed |
| 6b | Competitor (no data) | 2/2 | **Pass** | Refuses to invent; gives capture checklist and offers search. | none |
| 7 | 7-slide carousel | 6/6 | **Pass** | Slide 6 ("two nights beat one") is a general planning heuristic, not Travifai advice; labelled Assumption. | none |
| 8 | Repurposing | 3/3 | **Pass** | Format column said "3 frames" and "skit"; unclear which format. | labels corrected |
| 9 | Improve script (fixture) | 7/7 | **Pass** | Round 1 returned only the first 15 seconds although the user asked to "improve this script". | `editing-guidelines.md` now: full revised script for "improve", weakest section for "critique". Output redone as full 30s script. |
| 10 | Audience segment | 3/3 | **Pass with caveat** | Frictions are Assumptions (no audience data); safety piece correctly avoids claims. | none (limitation: needs comments/data) |

**Round 1:** 80/85 automated checks passed. Of 5 failures, 2 were real output defects (T1 #11, T8 labels) and 3 were check-design errors (`Day 1` labels, citation numbers, "no swipe arrow" caption). Manual review found two further weaknesses not caught by checks (T1 brand-neutrality, T9 partial rewrite). **Round 2:** 95/95 after fixes (checks were corrected with documented reasons, not loosened silently; see `HYPOTHETICAL_OK` in `run_checks.py`).

## Not tested
- Real-world performance of any generated content.
- Skill triggering accuracy (the description optimizer needs the `claude` CLI, which is not available in this environment).
- Behaviour with web search enabled (fact-verification and trend/competitor retrieval paths were not exercised).
- Behaviour once `brand-profile.md` is filled.
