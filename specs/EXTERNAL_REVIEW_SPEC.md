# External Review Spec (declared 2026-11-19, before any of these results exist)

Sameer received an external ARR-style review (overall 2/5) and approved on 2026-11-19 the response plan
("This plan is good, implement it and run it and update the manuscript accordingly"; "1. Yes, do both";
keep the ACL format; keep the code private; keep the report length). This spec lists the analyses (R1-R9)
and the claims (H1-H7) with their bars. Nothing here changes a declared result: K1-K4, K1r-K4r, S1, S2,
Z1, Z2 stay as reported, and the method of the paper (box calibration m 50, eta 0.5, 200 corrections;
robust rule by random cost search, seed 42) is unchanged. R2 adds a variant, it does not replace the method.

**Pairs:** the 12 evaluation pairs (6 held out, 6 fresh test) of `docs/BOX_CALIBRATION_SPEC.md`.
**Evaluation set, reference, W, M:** as in `docs/REVIEW_ANALYSES_SPEC.md` (corners + 200 log-uniform
draws, seed 42; reference a*(c) = Chow on v3 at the true costs) unless an item says otherwise.

## Why (the review's concerns)

1. The paper's argument that the corner groups are "all the groups we need" is wrong: a candidate rule
   of the robust search is Chow's rule at an interior cost vector, and its action groups need not be any
   corner's groups (the reviewer's 2-group counterexample is correct; checked 2026-11-19).
2. W depends on the reference; the evaluated maximum is not proven to be the maximum over the range.
3. The gains may come from calibrating the whole outcome vector, not from targeting the corners.
4. Heterogeneity across pairs is under-reported.
5. Reproducibility details and the simulated user and expert.

## Scope check (AGENTS.md)

Every item answers a named concern of the external review about an existing claim. R2 (candidate-group
patching) and the 4-outcome multinomial calibrator are new variants: one sentence each below; both are
direct mechanism tests the reviewer asked for, with no new data, model or reader run. Literature: the
candidate-group variant is multicalibration (Hebert-Johnson et al., 2018) over the action groups of a
finite policy class, the setting of decision calibration (Zhao et al., 2021); Kiyani et al. (ICLR 2026,
arXiv 2510.23471) show that decision calibration makes the plug-in best response minimax-optimal under
partial-calibration uncertainty, which is relevant to R6 and is added to Related Work.

## Methods compared

Posteriors (all in the 4-outcome view q of `src/method/box_calibration.py`):
- **v3**: the calibrated posterior. **box**: v3 after box calibration (the paper's method).
- **v4**: the 3-outcome posterior (`src/method/decision_calibration.py`).
- **mn**: matched multinomial outcome calibrator. A multinomial logistic regression (C = 1e6) fit on the
  calibration rows predicts the realized outcome o (4 classes on the menu datasets, 3 on the expert
  datasets) from the log-odds of the pool probability of the top menu label, of "no label applies", of the
  second menu label (menu datasets only) and of P(True). Same signals and labels as v3 and v4.
- **v4box, mnbox**: box calibration (m 50, eta 0.5, 200 corrections, the paper's corners) applied after
  v4 or mn.
- **cand** (R2): patching on the action groups of the corner Chow rules and of every candidate rule of the
  robust search (default costs, the LP start computed on the v3 search rows, the 4,000 draws of seed 42),
  same m, eta, cap and stop rule; the robust search then chooses among the same fixed candidates.
- **rand** (R4): patching on the action groups of as many random interior cost vectors as there are corners
  (log-uniform in the range, seed 7), instead of the corners.
- **bins** (R4): patching on 10 equal-width bins of the top-answer probability q_0 (recomputed each round),
  instead of the corner action groups.

Each posterior with **guessed** costs (plug-in Chow at the default costs) and with the **robust** rule.

## Analyses

- **R1 Calibration beyond the corners (report).** On the test split, the size-weighted expected-vs-realized
  cost gap of the Chow action groups (as `box_dce`) averaged over the 200 interior draws, for v3, box, cand,
  v4, mn. For the robust rule chosen on each posterior: the estimated (from q) and realized worst ratio over
  the corners, and the mean absolute gap between estimated and realized cost at the corners.
- **R2 Candidate-group variant.** W and M of cand with guessed costs and the robust rule. A proposition with
  explicit assumptions (appendix): if q is calibrated to within epsilon in L1 on the action groups of every
  corner rule and every candidate rule, the estimated corner ratio of every candidate is within a stated
  bound of its true value, so the chosen candidate is within twice that bound of the best candidate.
- **R3 Outcome-calibration ablations.** W and M for v4, mn, v4box, mnbox with guessed costs and the robust rule.
- **R4 Targeting ablation.** W and M for rand and bins with guessed costs and the robust rule.
- **R5 Absolute cost and additive regret (report).** Per method: realized cost per item at the default costs,
  mean over the 200 draws, worst additive regret (C_rule - C_ref) over the evaluation set, and the cost of
  an oracle that knows each outcome.
- **R6 References (report).** (a) Within-posterior: W and M of guessed costs and the robust rule on each
  posterior P against Chow on P at the true costs (the pure cost of not knowing the costs). (b) Common
  reference: at each setting, the cheapest of the known-cost Chow rules on v3, box, v4, mn, v4box, mnbox.
- **R7 Dense worst case (report + E7).** Evaluation set extended by 5,000 log-uniform draws (seed 7) and a
  local search: from the 20 worst settings of each method, coordinate search in log costs (steps x 2^(1/2),
  halved 6 times, clipped to the range). Report W on corners + 200 (as before), on the dense set, and after
  the local search.
- **R8 Imperfect user and expert (report).** Realized costs when the menu user picks the right listed label
  with probability u in {1, 0.9, 0.8} (otherwise the other listed label, a wrong answer: ask cost + wrong
  cost) and the expert is right with probability e in {1, 0.95, 0.9} (otherwise ask cost + wrong or
  wrong-null cost). Rules are fitted assuming perfect asks; the reference is Chow on v3 knowing u or e and
  the costs. W of guessed costs, the robust rule, box + guessed, box + robust.
- **R9 Heterogeneity (report).** Per dataset (4 datasets x 3 families) mean W of each method and the winner
  per pair; a bootstrap over the 4 datasets (1,000 resamples, seed 42) of the mean W gap guessed minus
  box + robust.

## Claims (pre-declared bars; report, do not act)

- **H1 Interior calibration.** Box lowers the R1 interior gap against v3 in at least 10 of 12 pairs.
- **H2 Candidate groups.** W(cand + robust) <= W(box + robust) in at least 7 of 12 pairs, and the mean W
  over pairs is lower.
- **H3 Corner targeting vs generic patching.** W(box + robust) < W(bins + robust) in at least 9 of 12 pairs.
- **H4 Ordinary outcome calibration suffices.** |W(mn + robust) - W(box + robust)| <= 0.05 in at least
  9 of 12 pairs. (Met = the gain is explained by calibrating the outcome vector.)
- **H5 Box adds to a strong calibrator.** W(mnbox + robust) < W(mn + robust) in at least 9 of 12 pairs.
- **H6 3-outcome with guessed costs.** W(v4 + guessed) < W(v3 + guessed) in at least 9 of 12 pairs.
- **H7 K1 under the dense worst case.** With the R7 local-search W, W(box + robust) < W(guessed) in at
  least 11 of 12 pairs.

## Outputs

`outputs/results/external_review.csv` (METHODOLOGY §9 schema), from
`scripts/external_review.py` (CPU only, cached reader outputs; no GPU or LLM run). Results are reported
to Sameer with the manuscript update.

**Renamed 2026-11-19, after the run, labels only:** the claims were declared as E1-E7 and are reported as
H1-H7, because the paper's claims table already uses E1-E3 for the outside-method claims. No bar changed.
