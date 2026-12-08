# Extension Spec (declared 2026-11-15, before any of these results exist)

Sameer asked on 2026-11-15 to "run ALL of these" (the 9 experiments proposed
after the revision results). This file fixes every design choice and bar
**before** any result below is computed. v3 stays the paper's method; nothing
here changes a reported v3 number. Results are reported to Sameer before any
paper change that depends on them (AGENTS.md).

Common to all items unless stated:
- **Pairs**: the 9 cached (family, dataset) pairs and test sets of
  `docs/REVISION_SPEC.md` (confirmation-1 for CLINC150/FEVER, PubMedQA's single
  test split). Confirmation-2 is not used.
- **Default costs**: the paper's v3 costs (`scripts/robustness.py:sweep_settings`
  `default`).
- **Posterior**: v3 (fit on the calibration split). a* = Chow's rule on it.
  "always" = always-answer on the v3 top label, as in the paper. S as in the paper:
  (always - rule) / (always - a*), test split.
- **Writer**: each family's largest model (Gemma-3-27B, OLMo-2-32B,
  Granite-4.0-h-small-32B); 50 rounds, 8 candidates per round, temperature 0.6,
  seeds 42-46, scoreboard 10, at most 4 clauses, grammar-constrained, as the paper.
- Every selection reads the search split only; the test split is read once,
  by the final report.

## Scope checks (AGENTS.md)

| Item | Sentence | Closest prior work found (web search 2026-11-15) | Evidentiary work |
|---|---|---|---|
| X1 | Given raw signals (pool, agreement, stated confidence, P(True)) instead of the posterior's features, the largest writer still finds a rule within 15% of the achievable saving. | OPRO (Yang et al. 2024); EISR (2026, rule refinement, no abstention, no optimum). None searches abstention rules on raw signals against an exact optimum. | Review point M1: "rule easy by construction". |
| X2 | Under cost settings chosen so that the best constant rule captures < 50% of the saving, the writer still reaches S >= 0.85. | None found. | The constant rule meets C4 in 5 of 9 pairs (constant_rule.csv). |
| X3 | A tuned P(True) threshold is not cheaper than v3 + Chow. | Kadavath et al. 2022 (P(True)); standard selective-prediction threshold. | Review point M3. |
| X4 | Under a CLINC150 domain shift, selecting the calibrator by search-split decision cost stays near the best, and better than selecting by ECE. | Kamath et al. 2020 (selective QA under shift); Ovadia et al. 2019. Neither selects calibrators by decision cost. | Tests the one revision finding that held (select by cost) under shift. |
| X5 | Chow's rule with misstated costs (x0.5 / x2) costs at most 5% more than with the true costs. | No LLM study of cost misspecification for Chow's rule found. | Deployers never know their costs exactly. |
| X6 | A rule found on one dataset keeps most of its saving on another dataset of the same family. | Abstention transfer is mixed (temporal-QA abstention 2026); no OPRO rule-transfer study found. | The one advantage an explicit rule could have over refitting Chow. |
| X7 | The calibration benefit grows as the reader shrinks (Gemma 3 1B / 4B / 12B / 27B). | Calibration-vs-scale studies exist for accuracy and ECE, not for decision cost with a reject option. | Generality across reader size. |
| X8 | The method's main results hold on Banking77-OOS (in-domain OOS as null). | Zhang et al. 2022 (Banking77-OOS); trained OOS detectors (never claimed against). | New intent dataset; harder near-OOS null. |
| X9 | The method's main results hold on VitaminC, where NOT ENOUGH INFO is defined against the given evidence. | Schuster et al. 2021 (VitaminC). | Review point M5 (FEVER NEI uses retrieved evidence). |

---

## X1: rule search on raw signals

- **Features** (no calibration; from the cached 8 tries and P(True)):
  `r_top` raw pool's largest non-null probability; `r_null` raw pool's null
  probability; `agree` share of the 8 tries naming the pool's top non-null
  label; `stated` mean stated confidence of those tries (0 if none);
  `ptrue` sigmoid of the P(True) log-odds of the pool's answer.
- **Actions**: ANSWER = the raw pool's top non-null label; ASK menu = the raw
  pool's top 2 (CLINC150) or defer; ABSTAIN.
- **Score**: mean **realized** cost on the search split (labels used; there is no
  posterior to take expectations under). Same DSL, prompt and scoreboard as the
  paper with these feature names and descriptions.
- **Claims**: **X1a** writer mean test S >= 0.85 in at least 6 of 9 pairs.
  **X1b** in the 4 pairs where the best constant's test S < 0.85 (Gemma 3
  CLINC150/PubMedQA, Granite 4.0 CLINC150/PubMedQA), mean S >= 0.85 in at least 3.

## X2: cost settings where a constant rule fails

- **Grid** (one at a time from default): `missed` in {3, 5, 8, 12} x
  `wrong` in {10, 20} with `wrong_null` = 1.5 x `wrong`; other costs default.
- **Selection** per pair, search split, v3 posterior: S_const = (always - best
  constant) / (always - a*). Eligible: always > a* on search. Pick the setting
  with the smallest S_const (ties: grid order). If the smallest is >= 0.5, the
  pair has no informative setting and is reported as such.
- Writer search as the paper (posterior features, expected cost).
- **Claims** over pairs with a selected setting (m pairs): **X2a** writer mean
  test S >= 0.85 in at least ceil(2m/3); **X2b** writer mean test S exceeds the
  best constant's test S by at least 0.30 in at least ceil(2m/3).

## X3: tuned P(True) threshold

- If the pool's answer is null: abstain. Else answer iff sigmoid(P(True)
  log-odds) >= t, else fallback. t in {0.00, 0.05, ..., 1.00} and fallback in
  {ask, abstain}, both chosen on search-split realized cost. Actions on the raw
  pool (answer and menu).
- **Claim X3**: the threshold is at least 5% cheaper than v3 + Chow in at most
  3 of 9 pairs.

## X4: domain shift (CLINC150, 3 families)

- 10 splits of the 10 official domains into 5 source / 5 target
  (`numpy.random.default_rng(42).permutation`, first 5 = source).
- Calibration rows: calibration split, gold intent in a source domain, plus all
  null calibration rows. Selection rows: search split, source domains + null.
  Test rows: test split, target domains + null.
- Calibrators: the 8 of `docs/REVISION_SPEC.md` WP1, fit on the source
  calibration rows (v3_25/v3_50 drawn from them, rng 42).
- **Claims** over 30 cells (3 families x 10 splits), default costs: **X4a** the
  calibrator with the lowest source search-row Chow cost is within 3% of the
  best calibrator's target test cost in at least 21 cells, and in more cells
  than selecting by source search-row ECE. **X4b** v3 fit on source rows keeps at
  least 90% of the saving (always - a*) that v3 fit on all calibration rows
  achieves on the same target test rows, in at least 21 cells.

## X5: misstated costs

- True costs: default. Believed costs: each cost key of the dataset (wrong,
  wrong_null, ask or defer, ask_null, missed, ask_unneeded) multiplied by 0.5
  and by 2, one at a time; plus 20 draws where every key is multiplied by
  exp(U(-ln 2, ln 2)) (rng 42). Chow on v3 with believed costs; realized cost
  under true costs, test split.
- **Claims**: **X5a** cost <= 1.05 x a* in at least 80% of one-at-a-time cells;
  **X5b** mean over the 20 random draws <= 1.05 x a* in at least 7 of 9 pairs.

## X6: rule transfer

- The paper's default-cost writer rules (largest writer, 5 seeds) per pair.
  Within each family, every ordered dataset pair A -> B (6 per family, 18 in
  all): apply A's rules to B's v3 posterior under B's default costs.
- **Claim X6**: mean transferred test S >= 0.8 x B's own writer mean test S in
  at least 12 of 18 ordered pairs.

## X7: reader size (Gemma 3)

- Readers Gemma-3-1B, -4B, -12B (FP8-dynamic, RedHatAI; 12B revision
  15180966d5519f0bbd815362db005dc67bb2332f) with the 27B reader's settings, on
  the paper's CLINC150 (confirmation-1), FEVER (confirmation-1) and PubMedQA
  manifests: 8 tries (label + confidence) and P(True) on the pool's answer, the
  same prompts. v3 fit as the paper. No rule search.
- **Claims**: **X7a** v3 + Chow is cheaper than Chow on the raw pool for every
  reader size on CLINC150 and FEVER. **X7b** the relative calibration benefit
  (raw-pool Chow - a*) / raw-pool Chow is larger for 1B than for 27B on at least
  2 of 3 datasets.

## X8: Banking77-OOS (Gemma 3 27B)

- Source: jianguoz/Few-Shot-Intent-Detection, commit
  fa9553312b1dba54b1be0aae2d30b13171f898e5, `Datasets/BANKING77-OOS`. Labels:
  the 50 in-scope intents + null. Null = in-domain OOS (ID-OOS) only; the
  general OOS queries are left out (they overlap CLINC150's style of oos).
- Few-shot: the first train request per intent (as CLINC150). Calibration and
  search: 3 per intent from the remaining train requests and 100 ID-OOS train
  queries each (seed 42). Test: the official test split (2,000) + ID-OOS test.
- Prompt and costs as CLINC150 (one domain, "banking"; top-2 menu).
- **Claims**: **X8a** ECE(v3) <= 0.5 x ECE(raw pool) on test; **X8b** a* <= 0.85 x
  always; **X8c** writer mean test S >= 0.85.

## X9: VitaminC (Gemma 3 27B)

- Source: tals/vitaminc, revision be6febb761b0b2807687e61e0b5282e459df2fa0,
  `test.jsonl`, `revision_type == "real"`, one row per unique claim text. 1,000
  per label (seed 42), split 600 / 600 / 1,800 as FEVER. Evidence = the row's
  given evidence sentence. Prompt and costs as FEVER.
- **Claims**: **X9a** ECE(v3) <= 0.5 x ECE(raw pool); **X9b** a* <= 0.85 x always;
  **X9c** writer mean test S >= 0.85.

## Outputs

`outputs/results/extension_*.csv` (METHODOLOGY §9 schema), one per item.
GPU work (X1, X2, X7, X8, X9) runs inside the container, one model per GPU, both
GPUs, under `CLAUDE.md`'s memory rules and the watchdog.
