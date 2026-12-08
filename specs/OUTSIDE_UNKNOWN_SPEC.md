# Outside Methods Under Unknown Costs (declared 2026-11-19, before any of these results exist)

Sameer approved on 2026-11-19 ("OKay do this and update the manuscript") adding the outside methods of the
known-cost comparison (docs/REVISION_SPEC.md WP3: conformal menu, conformal abstention, learned calibrator)
to the unknown-cost evaluation. Nothing here changes a declared result.

**Pairs, evaluation set, reference, W, M:** as in `docs/EXTERNAL_REVIEW_SPEC.md` (12 evaluation pairs;
corners + 200 log-uniform draws, seed 42; reference = Chow on v3 at the true costs).

## Scope check (AGENTS.md)

Answers the external review's request for stronger references and the question which outside methods the
main result was compared with. The methods exist (`src/method/decision_regret.py`, `scripts/revision.py`);
no new technique, data or reader run. Conformal risk control and conformal prediction sets are standard
(Angelopoulos et al., 2024; Ren et al., 2023, cited).

## Methods (realized costs of the label each method answers or offers; the pool's top non-null label and menu)

- **Conformal menu (B1)** and **conformal abstention (B2, fallback ask or abstain)**, with alpha in
  {0.01, 0.02, 0.05, 0.1, 0.15, 0.2, 0.3}, each chosen 3 ways on the search split (labels allowed, as at
  known costs):
  - **guessed:** lowest realized search cost at the default costs (the known-cost rule of WP3);
  - **worst-case tuned:** lowest realized worst ratio over the corners on the search split (reference: Chow on
    v3 at each corner, search split) - the strongest version;
  - **cost-free:** fixed alpha = 0.1 (and 0.05 reported), B2 with fallback abstain; no cost information.
- **Best conformal (worst-case tuned):** of all B1 and B2 settings, the one with the lowest search-split worst
  corner ratio.
- **Learned calibrator (B3u):** HistGradientBoosting (random_state 42) for P(answer correct) from the 5
  features available on all 12 pairs (log-odds of the pool top and null probabilities, top-2 margin, P(True)
  log-odds, pool entropy; the 2 per-try features of WP3 are not cached for the fresh test), spread over the
  other labels as v3; with guessed costs and with the robust rule.

## Claims (report, do not act)

- **J1.** W(box + robust) < W(best conformal, worst-case tuned) in at least 9 of 12 pairs.
- **J2.** W(box + robust) < W(conformal abstention, alpha 0.1, cost-free) in at least 9 of 12 pairs.
- **J3.** W(box + robust) < W(learned calibrator + robust) in at least 9 of 12 pairs.

Report-only: W and M of every method, and M of box + robust against the best conformal.

## Outputs

`outputs/results/outside_unknown.csv` from `scripts/outside_unknown.py` (CPU, cached reader outputs).
