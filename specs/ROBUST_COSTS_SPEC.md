# Unknown-Costs Spec (declared 2026-11-16, before any of these results exist)

Sameer approved Parts A, B and C on 2026-11-16 ("Do these and run these"),
after the literature check logged in `docs/STATUS.md` (commit b2b2d6a). This
file fixes every design choice and bar **before** any result below is
computed. Nothing here changes a v3 result. Part C's optional GPU prompt
variant (expected costs in the prompt) is not run: Moon (arXiv 2611.14661)
already tests giving the model the number.

Data: the 9 cached (family, dataset) pairs and their reported test sets, as
in `docs/REVISION_SPEC.md`. Rules are fit on the search split from the
posterior alone (no labels); the test split is read once, by the report.

## Scope check (AGENTS.md)

| Part | Sentence | Closest prior work | Evidentiary work |
|---|---|---|---|
| A | When each cost is known only within x0.5 to x2, Chow's rule at a computed robust cost vector has a lower worst-case cost ratio than Chow's rule at the guessed costs. | Minimax-regret classifiers (Alaiz-Rodriguez et al. 2007, binary, no LLM); unknown rejection cost (Chen et al. 2023); BAS (arXiv 2604.03216, 2 actions, evaluation only). No robust answer/ask/abstain rule for LLMs found. | X5 showed misstated costs add up to 54%. |
| B | Refitting v3 for decisions across the cost range does not lower the robust rule's worst case by more than 0.01. | Omnipredictors, U-calibration, decision calibration, CDL: theory, no LLM tests. | Tests "calibrate once, then decide". |
| C | Most of the prompted reader's excess cost over a* comes from not acting on its own beliefs, not from miscalibration. | RiskEval (2601.07767), Moon (2611.14661), Kumaran et al. 2026: two actions or no cost units. | Extends them to 3 actions in cost units. |

---

## Definitions (frozen)

- **Cost box**: each key k of the dataset's default costs (CLINC150: wrong,
  wrong_null, ask, ask_null, missed; FEVER/PubMedQA: wrong, wrong_null,
  defer, missed) lies in [0.5 c_k, 2 c_k]. **Vertices**: all 2^K corners
  (32 or 16).
- **Evaluation set**: the vertices plus 200 draws with every key multiplied by
  exp(U(-ln 2, ln 2)) (`numpy.random.default_rng(42)`, one stream per pair).
- **Reference** a*(c): realized test cost of Chow's rule on v3 at costs c.
- **Ratio** of a rule at c: its realized test cost at c divided by a*(c).
  **W** = maximum ratio over the evaluation set; **M** = mean ratio over the
  200 draws.
- **Rules** (all on the v3 posterior unless stated):
  1. `plugin`: Chow at the default costs. (The Bayes rule for the
     independent log-uniform prior equals this one: the prior mean scales
     every key by the same factor, and Chow is scale-invariant.)
  2. `robust`: Chow at c_lambda = sum_v lambda_v v / G(v), where
     G(v) = search-split mean of min_a expected_cost_a(p, v), and lambda are
     the vertex duals of the LP: minimize t over per-item action mixtures x
     subject to, for every vertex v, mean_i sum_a x_ia e_a(p_i, v) / G(v) <= t
     (scipy `linprog`, HiGHS). The LP value and the deterministic rule's
     search value are both reported.
  3. `overstate` (report only): Chow with wrong and wrong_null x2.
  4. `constant`: the single action with the lowest search objective (below).
  5. `writer`: OPRO as in the paper (family's largest model, seeds 42 to 46,
     configured rounds, candidates and temperature, same rule language and
     features), but each rule is scored by the **search objective**:
     max over vertices of mean_i e_{rule(i)}(p_i, v) / G(v). The prompt says
     "lower worst-case cost ratio" in place of "lower mean cost"; nothing else
     changes. Writer results are the mean over the 5 seeds.
- **Share** S_W = (W_always - W_rule) / (W_always - W_robust), with
  `always` = always answer; undefined if W_always <= W_robust.

## Claims and bars

- **U1 (primary).** W_robust < W_plugin in at least 7 of 9 pairs, and the mean
  over pairs of (W_plugin - W_robust) / (W_plugin - 1) is at least 0.25.
- **U2.** M_robust <= M_plugin + 0.01 in at least 7 of 9 pairs (robustness
  costs little on average).
- **U3.** Writer S_W >= 0.85 in at least 6 of 9 pairs.
- **U4.** Constant S_W < 0.85 in at least 4 of 9 pairs (the search target is
  not trivial).
- **U5 (Part B).** `v3dec`: c = expit(s z + b), z = the v3 logit, with
  s in {0.5, 0.63, 0.79, 1, 1.26, 1.59, 2} and b in {-2, -1.5, ..., 2},
  chosen by the calibration-split mean over vertices of realized cost of
  Chow(p, v) divided by that of Chow(v3, v); mass spread as in v3. Its own
  robust rule (fit on the search split as above). Bar:
  W_robust(v3) <= W_robust(v3dec) + 0.01 in at least 7 of 9 pairs. The other 7
  calibrators of `docs/REVISION_SPEC.md` WP1 are reported with their robust
  W, no bar.
- **U6 (Part C, default costs, test split).** R = prompted-with-costs reader
  (as in C8), P = Chow on the raw pool, A = a*. Decision share
  = (R - P) / (R - A). Bar: decision share >= 0.5 in at least 6 of 9 pairs
  (pairs with R <= A count as failures).

## Outputs

`outputs/results/robust_costs.csv` (METHODOLOGY §9 schema); writer searches
in `outputs/full/robust/search/`. Results are reported to Sameer before any
paper change (AGENTS.md).

---

## Addendum (declared 2026-11-16, after U1-U6, before any V result)

Sameer approved step (a) ("Do your recommended step (a)"). U1-U6 stay as
reported; nothing below rescores them.

**Diagnosis (search split, no labels).** On FEVER the dual cost vector
c_lambda is degenerate: for Gemma FEVER, 289 of 600 search items are within
0.1% of a tie there, and Chow's rule agrees with the LP's per-item choice on
63% of items (CLINC150: 2 near-ties, 99.6%). Only 2 items are fractional in the
LP, so the gap is tie-breaking at a degenerate dual, not randomization.
Correction to the definitions above: the box uses every key of the default
cost dict, which includes `ask_unneeded` (64 vertices for CLINC150, 32 for
FEVER/PubMedQA); the code did this for U1-U6 as well.

**Rule `direct`.** Chow at the cost vector c that minimizes the search
objective (max over vertices of the search-split expected cost of Chow(c)
divided by G(v)). Candidates: the default costs, c_lambda, and 4,000 vectors
with every key = default x exp(U(-ln 4, ln 4)) (`numpy.random.default_rng(42)`,
one stream per pair); lowest objective wins, ties to the earlier candidate.
Labels are not used. Evaluation exactly as for U (same evaluation set, W, M,
reference, test split).

- **V1.** Same bars as U1 with `direct` in place of `robust`:
  W_direct < W_plugin in at least 7 of 9 pairs, and the mean over pairs of
  (W_plugin - W_direct) / (W_plugin - 1) is at least 0.25.
- **V2.** M_direct <= M_plugin + 0.01 in at least 7 of 9 pairs.
- **V3.** The existing writer rules (U3 searches, no new runs) reach
  S = (W_always - W_writer) / (W_always - W_direct) >= 0.85 in at least 6 of 9.
- **V4.** The constant rule's S against `direct` is below 0.85 in at least
  4 of 9 pairs.
