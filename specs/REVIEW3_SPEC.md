# Review-3 Spec (declared 2026-11-26, before any run, download or result of this spec)

Sameer approved on 2026-11-26 the full plan answering the third ACL review (`ACL_Manuscript_Review_and_Research_Direction.pdf`,
3 AI-assisted reviewers, borderline Findings): Track A (focused empirical revision) and Track B (audit method, gated by a
novelty check), the noise-aware pairwise fitter (A3), and cutting the peripheral branches from the paper narrative while
keeping the archive. No study with people is planned (standing rule, docs/STATUS.md 2026-11-26): where the review asks
for a human comprehension test or a real expert audit, the paper narrows its claims instead.

Every bar below is fixed now. Results are reported, not acted on (AGENTS.md). Results go to new write-once files
`outputs/results/review3_*.csv` and `outputs/results/audit_*.csv`.

**Status of the evidence.** Every Track A analysis on the 12 evaluation pairs, and Track B's diagnosis stage on them, is
a *follow-up on settings whose earlier results we have seen*; the paper labels them so, and none counts as untouched
confirmation. Only the 6 pairs of 2 new datasets (Section U) are untouched.

## Scope checks (AGENTS.md)

| Item | Falsifiable sentence | Literature (2026-11-26) | Evidentiary work |
|---|---|---|---|
| A2 centre/averaging baselines | The robust fit on elicited ranges has a lower mean W than Chow at their geometric centre | Review R2-1; no prior matched comparison in our work | Isolates the worst-case fitter from the information |
| A3 noise-aware pairwise | Soft elimination with known flip rate keeps pairwise W below the fixed range with 10% flips | Hiranandani et al. 2019 analyse noisy feedback under other assumptions (R3) | Tests whether fragility is the procedure or the format |
| A8 expert-error models | Box + robust still beats guessed costs when the expert error rate is estimated, misspecified, difficulty-linked or concentrated | Learning to defer with noisy experts (Mozannar 2020, Charusaie 2022) assumes labelled expert data | The main operating condition (R2-3) |
| A9 other default costs | The interaction holds under default tables where guessed costs use all 3 actions | Review R3-4 | Utility-construction dependence |
| A12 split dependence | The main comparison holds after removing test items related to calibration/search items | Review R2-4 | Leakage audit |
| U untouched datasets | Box + robust beats guessed costs on 2 datasets never used before | SciFact (Wadden et al. 2020, CC BY-NC 2.0, research use), MultiNLI (Williams et al. 2018, OANC / CC BY-SA 3.0) | Untouched confirmation the review requires |
| B audit | Targeted expert auditing certifies a near-minimax-regret policy with fewer expert queries than uniform auditing | Linear best-arm identification (Soare et al. 2014; Jedra & Proutiere 2020), budgeted deferral (DeSalvo et al. 2025), Kiyani et al. 2026, Prinster et al. 2026 | Review's methods route |

## Track A (cached reader outputs, CPU; 12 evaluation pairs, seed 42 unless stated)

- **A1 threshold question.** Text and appendix only: with the default expert matrix, answer beats abstain iff
  p >= 0.7 + 0.8 n (p = P(top answer correct), n = P(no label applies)). The question is reworded to "Suppose a valid
  label exists ...". Reported without a bar: the share of test items where "p >= 0.7" and the full comparison disagree.
- **A2 matched elicitation baselines** (same simulated answers, posterior, settings): `center` = Chow on the
  box-calibrated posterior at the geometric centre of the elicited intervals; `avgT` = the fitter's averaging objective
  over the corners of the same intervals. For the main threshold variant, the 4 systematic-error variants and the
  noisy-wide variant. **Claim C1:** main variant, robust fit mean W <= `center` mean W, and lower in >= 7 of 12 pairs.
  Reported: W, M, expert-review/ask rate of all three.
- **A3 noise-aware pairwise.** Each hypothesis keeps weight (1 - e)^agree x e^disagree with the known flip rate e = 0.1;
  the scenario set is the hypotheses with weight >= 0.05 x max, reduced as the hard fitter. **Claim P2:** with 10% flips
  and 5 answers, soft mean W < hard mean W (seed 42) and below the fixed range in >= 8 of 12 pairs. Reported: noiseless.
- **A4 specification.** Pseudocode of the 3-outcome (v4) and 4-outcome (mn) calibrators and of box replay (code reading,
  done 2026-11-26: labels are fixed before patching; the answer action uses the top non-null label of v3).
- **A5** multinomial calibrators become primary methods in the main table (existing numbers).
- **A6 fitting uncertainty.** 100 joint replicates per pair: bootstrap of calibration + search rows (refit v3, box,
  robust rule, guessed costs) and of test items; for the 10 pairs with reader reruns, the reader seed is drawn uniformly
  from the available runs. Reported without a bar (follow-up): per-pair share of replicates where box + robust W <
  guessed W, the mean gain with a percentile interval, and a dataset-cluster bootstrap over the 4 datasets.
- **A7 trade-offs.** Reported: M, mean realized cost at the default costs, ask/expert-review rate per method.
- **A8 expert-error models** (6 expert pairs; error adds the wrong-answer cost as in claim N1): (i) constant 0.10 known;
  (ii) constant 0.10 estimated from k = 50 or 200 audited calibration items (20 draws); (iii) misspecified, assumed 0.05
  with true 0.10 and assumed 0.10 with true 0.05; (iv) difficulty-linked, rate proportional to 1 - P(answer correct) of
  v3, mean 0.10; (v) concentrated, rate 0.25 on the 40% of items with the lowest v3 P(answer correct), 0 elsewhere.
  Fits use the global rate (estimated in (ii), the assumed one in (iii), the true mean in (iv), (v)); a conditional
  variant of (iv), (v) uses the per-item true rate. **Claim N2:** under every model, refitted box + robust W < refitted
  guessed W in >= 4 of 6 pairs (global-rate fits).
- **A9 other default costs.** Candidate tables, in order (menu: wrong, wrong_null, ask, missed, ask_null, ask_unneeded;
  expert: wrong, wrong_null, defer, missed, ask_unneeded): menu M1 (10, 15, 2, 2, 1, 1), M2 (10, 12, 3, 4, 2, 1),
  M3 (10, 20, 2, 5, 1, 1); expert X1 (10, 15, 1, 2, 1), X2 (10, 12, 1.5, 4, 1), X3 (10, 20, 1, 5, 1). Kept: the first 2
  per type whose guessed-cost rule chooses each action on >= 5% of search items in >= 4 of the 6 pairs of that type
  (search split only). **Claim K5:** under each kept table, box + robust W < guessed W in >= 8 of 12 pairs.
- **A10 LP.** The linear program allows per-item mixed actions. Reported: LP value vs the deterministic robust rule's
  worst expected ratio on the search split, per pair.
- **A11 SQuAD.** Thresh. column is exact match; add guessed, box + robust and Thresh. under F1 >= 0.5. No new bar.
- **A12 split dependence.** Related items: FEVER and VitaminC share a Wikipedia page title or identical evidence text;
  CLINC150, BANKING77 normalized texts equal. Reported: share of test items related to any calibration/search item.
  **Claim D1:** after removing them from test, box + robust W < guessed W in >= 10 of 12 pairs.
- **A13 diagnosis** of HWU64-OOS and Climate-FEVER (development evidence only): ECE of the 4 outcomes, corner prediction
  gap, ask share, M. No bar.

## Section U: untouched datasets (GPU; 3 family readers, unchanged update-v1 protocol, FEVER prompt and costs)

- **SciFact** (train + dev claims; each claim with each cited abstract; SUPPORT / CONTRADICT / NOINFO as SUPPORTS /
  REFUTES / NOT ENOUGH INFO; evidence = title + abstract). Split by claim (all pairs of a claim in 1 split), 20/20/60 per
  label, seed 42.
- **MultiNLI** (validation_matched; hypothesis as claim, premise as evidence; entailment / contradiction / neutral as
  SUPPORTS / REFUTES / NOT ENOUGH INFO). 3,000 items, a third per label, seed 42, 600 / 600 / 1,800.
- **Claim U1:** box + robust W < guessed W in >= 4 of 6 untouched pairs, and lower mean W.
- **Claim U2:** threshold ranges (main variant) mean W <= 0.9 x the fixed range on the untouched pairs.
- Sanity before results: manifest digests reproduce; empty items counted.

## Track B: audit (docs/AUDIT_NOVELTY.md holds the B0 gate)

- **Setting.** Candidate family frozen from calibration + search: {v3, box, v4, mn} x {guessed, robust} (8 policies).
  Cost set: the half-to-double corners, each normalized by its wrong cost. Objective: worst-case additive regret
  J(pi) = max_v max_rho [R_v(pi) - R_v(rho)], with W and M kept as secondary outcomes. Gold outcomes are observed;
  expert responses are hidden until queried.
- **Audit split.** Each test split is divided (seed 42) into an audit half and a final half. The audit population is
  the audit half; audits sample from it with replacement.
- **Procedure.** Items arrive in random order. The expert is queried on an item only when an active pair disagrees about
  asking (targeted) or always (uniform). Pairwise differences per vertex get empirical-Bernstein bounds at checkpoints
  n = 50 x 2^k with a union bound over pairs, vertices and checkpoints (delta_k = 6 delta / (pi^2 k^2)). A policy is
  eliminated when its lower bound on J exceeds the smallest upper bound; the procedure certifies when
  U(pi_hat) <= min L + epsilon, or returns inconclusive when the audit budget (the audit-half size) is spent.
- **Parameters.** delta = 0.05; epsilon in {0.05, 0.1, 0.2}; 200 audits per pair and expert model; expert models
  (i), (iv), (v) of A8 plus the cached LLM expert where it covers the items.
- **Claim B1 (validity):** pooled certificate failure rate (certified J > min J + epsilon on the audit population)
  <= 0.05.
- **Claim B2 (efficiency):** at epsilon = 0.1, on audits where both certify, targeted median expert queries <= 0.7 x
  uniform in >= 8 of 12 pairs, with certification rates within 0.05.
- **Claim B3 (untouched use):** on the 6 untouched pairs, the policy chosen by the targeted audit (certified, else the
  lowest empirical J) has a lower final-half W than guessed costs in >= 4 of 6.
- Reported without a bar: inconclusive rates, regret against expert-query budget, full-observation reference,
  global vs conditional reliability, compute time.
- **Interpretation.** If B2 fails, or B0 finds the guarantee and query bound routine, the paper stays empirical and the
  audit is an appendix with its outcome. Contrary outcomes stay in the paper either way.

## Deviations (2026-11-26, recorded with the results; no bar changed)

- **A12:** FEVER and VitaminC records carry no page title, so "related" means an identical normalized claim/request text
  or evidence text. CLINC150 and BANKING77 use the request text as declared.
- **A6:** Gemma 3 on the 2 held-out datasets has no reader reruns, so those 2 pairs draw only the declared run.
- **SciFact** has 1,259 claim-abstract pairs (not more), split by claim: 253 / 257 / 749.
- **Audit:** a policy compared with itself is set to a difference of exactly 0 (found by the self-check before any run).
  The LLM expert covers the 6 expert pairs only.

## Results (2026-11-26)

| Claim | Result |
|---|---|
| C1 (robust fit <= centre, lower in >= 7 of 12) | NOT MET: 1.1795 vs 1.1827, lower in 6 of 12 |
| P2 (noise-aware pairwise) | MET: 1.794 vs hard 1.958, below fixed in 9 of 12 |
| N2 (expert-error models, >= 4 of 6 each) | NOT MET: assumed 0.05 / true 0.10 wins 3 of 6; all others 5-6 of 6 |
| K5 (other default costs) | NOT MET: only 1 table per type qualified (M3, X2); under them 11 of 12, 2.01 vs 2.57 |
| D1 (related items removed) | MET: 11 of 12 |
| U1 (untouched, >= 4 of 6, lower mean) | MET: 4 of 6, 2.054 vs 2.100 |
| U2 (threshold <= 0.9 x fixed, untouched) | MET: 1.235 vs 2.054 |
| B1 (certificate failures <= 0.05) | MET trivially: 0 certificates in 50,400 audits |
| B2 (targeted queries <= 0.7 x uniform) | NOT MET: no jointly certified audits; median query ratio 0.25 |
| B3 (audit choice beats guessed, untouched) | MET: 4 of 6 |
| A6 (reported) | mean win share 0.744; dataset-cluster gain 0.18 [0.13, 0.24] |
| A1, A7, A10, A11, A13 (reported) | 8.8% threshold disagreement; ask 10.6% vs 5.4%, M 1.105 vs 1.100; LP gap <= 0.03; SQuAD F1 threshold 1.19 vs 2.14; HWU64 corner gap 0.48-0.57 |
