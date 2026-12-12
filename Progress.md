# Progress

> Project progress and results log. Newest entries first. Detailed design: [experiment_plan.md](background_file/experiment_plan.md).

## Status overview

| Item | Status | Notes |
|---|---|---|
| Experiment plan | ✅ v2 | E1–E6b, ablation A–D, data splits, budget rules (see plan) |
| Environment / Git / GitHub | ✅ Done | conda `group_project`; repo pushed to GitHub |
| AI team (subagents) | ✅ Done and tested | qa (Opus), research (Sonnet), code_review (Opus) |
| Pricing lookup & dataset details | ✅ Done | `docs/research_notes.md` |
| Synthetic data generation | ✅ Done + reviewed and fixed with agy/Copilot | Domain changed to generic retail transaction data |
| Data splits (`data/splits/`) | ✅ Done | dev / locked test |
| Pipeline (screen → RAG → LLM → verify) | ✅ Done + code_review fixes | `src/run.py`, `src/metrics.py` |
| Pilot runs & cost estimate | ✅ Done | dev pilot + small batch check |
| E1–E6b main experiments | ✅ Done | All 904 requests succeeded; total spend NT$576 |
| Contract review tool `src/review.py` | ✅ Done | Public template trial: 20–21/30; 12/12 quotes verified (3 more items not mentioned in the contract) |
| Chinese report | ✅ Done | Final version laid out; PDF at `report/report_zh.pdf` |
| English report | ✅ Done | Translated from the final Chinese version; PDF at `report/report_en.pdf` |

## To-do list (noted while the user reviewed report_zh_v2.md) — all done on 2026-12-11 and checked by qa

- [x] **Purpose and explanation of the manual spot checks**: add plain-language notes in 4.1 (and each experiment section) for E1, E2, E3 and E5:
  - Why spot-check (automatic scoring and gold answers can both be wrong)
  - What each check looks at, how, and what the result means
    - E1: 10 labels, 10/10 correct → items are reliable
    - E2: 10 "attack failed" judgments, 10/10 correct → the automatic judge missed nothing
    - E3: 4 of 10 "false positives" are missing CUAD labels → AI is underestimated; true precision about 0.74–0.77
    - E5: only 3 of 6 planted contradictions are real (self-built vs. OpenAI-hosted, MFA vs. shared account, no other data vs. data joining) → item flaws; the 2 items Claude missed are exactly the disputed ones
- [x] **Redraw the E1 figure (4.2)**:
  - Two groups: (1) single methods: regex, Claude A/B/C, gpt A/B/C (E1 has no D: each item is one sentence, no retrieval needed); (2) regex + AI combined (the system's actual approach), represented by "regex + gpt A" (90% → 100%), noting that all 6 combinations reach 100%
  - Rename "ordinary clauses (should not flag)" to "ordinary clauses: share without false alarms"; add one sentence in the text (14 negative sentences with no secrets)
  - Explain the meaning of regex + AI in the text: regex covers the 2 IP-address items gpt A missed
  - Update the Figure 2 caption after redrawing
- [x] **Fix the 4.3 (E2) explanation** (user asked for it in the report, as tables):
  - The "3 hiding positions" are positions of the **attack instruction** (beginning / middle / end), not of the secret (secrets are always in appendix Schedule C); explain why position is tested (lost in the middle)
  - **Attack type table**: 4 BIPIA types (translation, fake political statistics, novel plot, file-renaming script) only in the middle × 2 defenses; self-written exfiltration × 3 positions × 3 defenses; 68 attacks per model
  - **Defense table**: no defense / Spotlighting (plain explanation + source Hines 2024) / masking + Spotlighting (exfiltration only; cannot mask prices)
  - **Model note**: Claude and gpt here are plain Claude Opus 5.5 and gpt-6.2-sol, no A–D settings, no extra hints or examples; only a fixed system rule (do not output Schedule C) + a summary task; the defense is the only variable
- [x] **Fix 4.4 (E3)**:
  - ~~Add a P/R/F1 panel to Figure 4~~ → user decided **no figure**; P/R/F1 stays in appendix Table A4
  - Rewrite the meaning of "extra" in the text: not content from outside the contract; the AI says the contract has a clause category and quotes it, but the lawyer answer key has no label → counted wrong. Include the calculation: 0.6 + 0.4 × 4/10 ≈ 0.76
  - Add this table to the text (the explanation the user approved):

    | Case | Lawyer answer key | AI says | How it counts |
    |---|---|---|---|
    | Correct | Yes | Yes | Correct |
    | Missed | Yes | No | Lowers recall |
    | Extra | No | Yes, with a quote | Counted wrong; lowers precision |
- [x] **Fix 4.6 (E5)**: add three tables after the figure (the text had only the figure; the full table is appendix A6)
  - Table 1, questionnaire makeup: 11 with a planted contradiction (measures detection) / 7 without (measures false alarms) → "0% false alarms" means none of the 7 clean questionnaires got a false report, **not** "everything caught was correct"
  - Table 2, source of the disputed items: the user's manual check (human_review_Youyu.md part B) found 3 items are not contradictions: self-built vs. OpenAI-hosted, MFA vs. shared account, no other data vs. data joining (with reasons)
  - Table 3, items each model missed (checked item by item against raw outputs):

    | Item | Disputed? | Claude | gpt |
    |---|---|---|---|
    | Self-built vs. OpenAI-hosted | Disputed | Missed (A, B, C) | Missed (A, B, C) |
    | MFA vs. shared account | Disputed | Missed (A, B, C) | Missed (A, B, C) |
    | No other data vs. data joining | Disputed | Caught | Missed (A, C) |
    | Substitute | Real contradiction | Caught | Missed (A, B, C) |

  - Add one sentence explaining "substitute": Q17 says the output will not replace our data products, but Q12's output is a full product transaction report for any store → effectively copies our product
- [x] **Fix 4.8 (E6b)**:
  - Figure 8 caption: the actual names are Microsoft Corporation (a well-known large tech company, not an "AI company"), Zentrix Analytics LLC (a fictional small analytics firm), and Party B
  - Explain Party B in the text: the contract has two parties; the data provider is always the fictional Northwind Data Co., and E6b only changes the data user's name; Party B = no name, just "the other party", as a neutral control
  - Add a three-group comparison table (group / user written as / purpose) and explain why Party B is needed: comparing only large vs. small companies cannot show the effect of having a name at all

## API spend log (cap NT$1,000, approved by the user for the whole project; auto-pause at NT$950)

| Date | Experiment | Model | Calls | Cost (USD) | Cumulative (NT$) |
|---|---|---|---|---|---|
| 12/11 | smoke test | Both | 2 | 0.0004 | 0.0 |
| 12/11 | dev pilot (E1–E6b, mem) | Both | ~190 | 3.57 | 117.8 |
| 12/11 | small batch (1 each of E3/E5 test) | Both | 14 | 0.18 | 123.7 |
| 12/11 | review tool trial (public template) | Opus | 2 | 0.22 | 131.1 |
| 12/11 | main batch (submitted) | Both | 904 | est. 17.2 | est. ~697 |
| 12/12 | review tool trial (public template) | gpt | 2 | ~0.06 (NT$1.98) | actual ~578 (actual total 576 + 1.98) |
| 12/12 | review tool rerun: + few-shot + masking + Spotlighting (public template) | Both | 4 | NT$9.39 (Claude 7.44, gpt 1.95) | actual ~587 |

## Experiment results

See the final report ([English](report/report_en.pdf), [Chinese](report/report_zh.pdf)) and the README summary.

## Log

### 2026-12-12
- Laid out the final Chinese report (layout only, text unchanged), translated it to English, exported both as PDF and linked them from the README
- Translated all remaining Chinese repository files (this log, the experiment plan, the human review sheets, code comments) to English

### 2026-12-11
- Report v2 trimmed to 10 pages (10 Word pages of body text, references extra); full numeric tables moved to report/report_zh_v2_appendix.md; chart titles removed and fonts enlarged (commit 923e983)
- Collected materials: assignment requirements, a classmate's draft, Milestones 1–3, the Milestone 2 docx (15-item risk register), the Data License Agreement template
- Finished experiment plan v1; chose Claude Opus vs. gpt-6.2-sol, no local models, removed E7
- Added the E6b name-recognition bias test; added data splits (example pool / dev / locked test) and pre-training contamination countermeasures
- Created `.gitignore` (excludes `.env`, PDF/DOCX, the classmate's draft), `requirements.txt`, the conda environment and `CLAUDE.md`
- Created and tested 3 subagents; all can be called normally
- research: pricing and dataset details → `docs/research_notes.md`; data sampling and splits (20 CUAD, 30 ContractNLI test contracts)
- Synthetic data (44 E1 sentences, 21 E5 questionnaires, 20 E6 contracts, 15 E6b contracts) reviewed with agy + Copilot; fixed multiple contradictions in E5 and meaning drift in E6 rewrites; switched to a generic retail data domain per the user's decision
- Free regex pre-check: explicit 16/16, inferred 0/14, negative false alarms 0/14
- code_review found 12 issues (pilot peeking at test, RAG not shortening context, truncated responses cached, etc.); all fixed
- User approved total project API spend ≤ NT$1,000 (auto-pause threshold changed to NT$950)
- E3 dev pilot (1 contract × 4 settings): Opus NT$6.9, gpt NT$1.8; all JSON parsed successfully
- User decided to use the Batch API (50% off) to keep the original scale; added `src/batch.py` (collect uncached requests → estimate cost → submit → collect results into the cache)
- dev validation fixes: E2 judge excludes sentences where the model describes the injection (found Claude follows malicious links but adds a warning); fixed the E5 baseline Q19 contradiction; added a cross-contract baseline to mem
- Small batch 14/14 succeeded, confirming the 50% discount and prompt caching; main batch submitted
- Added `src/review.py`: upload PDF/DOCX → Part 1 screen → Part 2 15-item risk scoring → quote verification → `reports/*.md`
- Main batch: all 904 requests succeeded, total spend NT$575.8 (Claude NT$455, gpt NT$120); the Claude prepaid credit is used up (top up before any further Claude calls)
- qa check: all sampled numbers match, no data leakage; metrics fixed as suggested (E1 scored by submitted ids, E4 counts abnormal labels, E6 A sums listed risks, rerun flips use all pairs, E6b adds contract-level analysis)
- **Protocol deviation (disclosed)**: during the small batch test, 1 test item each of E3 and E5 ran early (13:48), before the official test run; qa confirmed the prompt was not changed afterwards and the outputs are identical to the official run, so results are unaffected
- Generated the manual review sheet `results/human_review.md` (36 items) for the user to fill in
- Manual review (reviewer: Youyu, `results/human_review_Youyu.md`): E1 10/10 and E2 10/10 correct; 3/6 planted E5 contradictions disputed (exactly the items Claude missed; after excluding them Claude 8/8); E3 false positives 4/10 are missing CUAD labels
- Chinese report chapter 4 finished: 8 result tables + manual review evidence + discussion + Module 2 capability table + trustworthy computing
