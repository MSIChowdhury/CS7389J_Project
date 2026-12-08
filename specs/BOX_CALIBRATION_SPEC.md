# Box Calibration Spec (declared 2026-11-17, before any of these results exist)

Sameer approved on 2026-11-17 ("Yes, go ahead with the spec and run it") the
premise "calibrated for every cost": LLM answer/ask/abstain decisions that hold
when each cost is known only within x0.5 to x2. Builds on
`docs/ROBUST_COSTS_SPEC.md` (U1-U6, V1-V4), whose results motivated it: plug-in
Chow loses 1.4-3.3x in the worst case, and robust rules computed from the v3
posterior fail where its calibration fails (FEVER).

## Scope check (AGENTS.md)

| Sentence | Closest prior work | Evidentiary work |
|---|---|---|
| A posterior patched until its expected outcome rates match the realized rates inside every Chow decision region of every cost-box vertex (decision calibration for the box) lowers the worst-case cost ratio of the robust rule on held-out datasets. | Decision calibration (Zhao et al. 2021), omniprediction (Gopalan et al. 2022), CDL (Hu & Wu 2024): theory, small tabular experiments. LLM side: BAS (2604.03216, metric, 2 actions), CIC (2607.04430, one fixed risk target), cost-aware ticket abstention (2610.31657, cost sweep). None calibrates an LLM posterior for a cost family or evaluates 3 actions against the exact optimum. | Turns the paper's "calibration decides the cost" into a method for the unknown-cost case. |

**Dropped before running: a distribution-free certificate.** A union bound over
32-64 vertices with an empirical-Bernstein interval at n = 250-600 and a cost
range near 30 gives a half-width of roughly 1-1.5 cost units against mean costs
near 1-3 (arithmetic only, no data read). Too loose to inform; stated as a
limitation instead.

## Data

- **Development (9 pairs):** the cached (family, dataset) pairs of
  `docs/ROBUST_COSTS_SPEC.md`. Already read; used only to pick one
  hyperparameter setting. No claim is made on them.
- **Held out (6 pairs):** {Gemma 3 27B, OLMo 2 32B, Granite 4.0 32B} x
  {BANKING77-OOS, VitaminC}, frozen manifests from `docs/EXTENSION_SPEC.md`.
  The OLMo 2 and Granite readers are new runs (same reader settings and
  prompts). No unknown-cost analysis has been run on any held-out pair. The
  Gemma 3 pairs were used for X8/X9 at default costs; that is disclosed. The
  held-out test splits are read once, by the final report, after the
  development choice is committed.

## Definitions (frozen)

- **Outcome view.** For posterior p: answer = top non-null label, menu = top 2
  non-null (menu datasets only). Outcome o in {0: answer correct, 1: null,
  2: second menu label, 3: other}. Defer datasets fold 2 into 3. Predicted
  q = (p_top, p_null, p_menu - p_top, rest). Every expected and realized cost
  of `src/method/decision.py` is a function of q and o (tested to match
  `expected_costs`/`realized_costs` exactly).
- **Box, vertices, evaluation set, W, M, reference a*(c), `plugin`, `direct`**:
  as in `docs/ROBUST_COSTS_SPEC.md` (reference = Chow on v3 at the true costs,
  test split; `direct` searched on the search split from the posterior alone).
- **Box calibration (`box`).** Start from v3's q. Repeat up to 200 times on the
  calibration split: for every vertex v and action a, region R = items whose
  Chow action at v (from the current q) is a; among regions with at least m
  items, take the one with the largest (|R|/n) x L1 gap between mean one-hot
  outcome and mean q; stop if that gap is below 0.01; else multiply q on R by
  exp(eta x log((mean outcome + 0.01) / (mean q + 0.01))) and renormalize.
  The ordered list of (v, a, shift) patches is applied, with regions
  recomputed at each step, to the search and test splits.
- **Development choice.** m in {25, 50}, eta in {0.5, 1}: the setting with the
  lowest mean W of `direct` on `box` over the 9 development pairs (ties: the
  first in this order). Committed before the held-out report runs.
- **Box DCE** (mechanism): mean over vertices v and actions a of the
  |mean expected - mean realized| cost gap of action a within its Chow region
  at v, weighted by region share, on the test split.

## Claims and bars (held-out pairs only)

- **K1 (primary).** W(`direct` on `box`) < W(`plugin` on v3) in at least 5 of
  6 pairs, and the mean over pairs of (W_plugin - W_box) / (W_plugin - 1) is at
  least 0.25.
- **K2.** W(`direct` on `box`) <= W(`direct` on v3) - 0.05 in at least 4 of 6
  pairs (calibrating for the box adds to the robust rule alone).
- **K3.** M(`direct` on `box`) <= M(`plugin` on v3) + 0.02 in at least 4 of 6
  pairs (small average price).
- **K4.** Box DCE of `box` < box DCE of v3 in at least 5 of 6 pairs.

Reported without a bar: `plugin` on `box`, `direct` on v4, all quantities on
the development pairs, the patch count.

## Outputs

`outputs/results/box_calibration_dev.csv` (development choice) and
`outputs/results/box_calibration.csv` (held-out claims), METHODOLOGY §9 schema.
Results are reported to Sameer before any paper change (AGENTS.md).

---

## Addendum (declared 2026-11-17, after K1-K4, before any result below)

Sameer approved (a) and (b) ("Yes, do (a) and (b)"). K1-K4 stay as reported.

**(a) Intervals (report only, no bar).** For each of the 6 held-out pairs and
each of the 6 confirmation-2 pairs: 1,000 bootstrap resamples of test items
(`numpy.random.default_rng(42)`, one stream per pair); in each resample W and M
are recomputed for `direct` on `box` and `plugin` on v3, with the reference
a*(c) recomputed on the same resampled items. Reported: 95% percentile
intervals of W_box, W_plugin and W_plugin - W_box, and of M_box - M_plugin.

**(b) Confirmation-2 replication.** Pairs: {Gemma 3, OLMo 2, Granite 4.0} x
{CLINC150, FEVER} confirmation-2 (`scripts/confirm2.py` reader outputs, used so
far only for D1-D4 at default costs). Their calibration and search rows are
byte-identical to the development pairs, so the patches and robust costs are
the development ones; only the test items (confirmation-2's unused test split)
are new. Costs: `extension.default_costs` as for all pairs above. Setting
m 50, eta 0.5 (unchanged). Same definitions; bars as K1-K4:

- **K1r.** W_box < W_plugin in at least 5 of 6, mean cut at least 0.25.
- **K2r.** W_box <= W_direct_v3 - 0.05 in at least 4 of 6.
- **K3r.** M_box <= M_plugin + 0.02 in at least 4 of 6.
- **K4r.** Box DCE of `box` below v3 in at least 5 of 6.

Outputs: `outputs/results/box_calibration_confirm2.csv`,
`outputs/results/box_calibration_ci.csv`.
