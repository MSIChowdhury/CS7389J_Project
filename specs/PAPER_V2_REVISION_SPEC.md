# Paper v2 Revision Spec (declared 2026-11-25, before any of these results exist)

Sameer asked on 2026-11-25 to address meta-review items 2-6 of the simulated ACL review of paper_v2/ ("Other than 1,
create a plan to address those", then "Go"). Item 1 (a study with people) is out of scope. Every run is CPU only, from
saved reader outputs; no GPU is used. Bars are fixed here, and every result is reported, not acted on (AGENTS.md).
Nothing here changes any declared result of an earlier spec: new results go to new write-once files.

## Scope check (AGENTS.md)

1. *Claims:* U0, E5u, B1-B3, L1-L2, X1 below, one sentence each.
2. *Literature (searches of 2026-11-25, logged in STATUS):* anchoring of stated values on the analyst's starting point
   is documented in value-function elicitation (Decision Analysis 2025, doi 10.1287/deca.2024.0308) and as
   starting-point bias in willingness-to-pay studies, which motivates B1-B2. Robust classification under imprecise or
   interval costs (Provost and Fawcett 2001; Wang and Tang 2012, arXiv 1205.0406) treats the costs as independent
   bounded quantities; no work was found that evaluates a minimax cost rule when the costs move together, which is L1-L2.
3. *Evidentiary work:* the reviewers named biased deployers (R1, R3), costs that are not independent (R1, R3), the
   3-action meaning of the threshold question (R3), a fitter that differs between findings (R3) and a reference built
   from our own posterior (R1). Each test removes 1 named objection or shows that it holds.
4. Added at Sameer's request.

## Item 2: one rule fitter (U0, E5u)

`scripts/elicitation.py` Fitter becomes the main robust rule (`Pair.direct`) applied to the scenario set S: candidates
are the nominal costs, the LP-dual start of `robust.robust_costs` on S, then the 4,000 draws of `robust.candidate_costs`
(spread 4, seed SEED), ties keep the earlier. For H (averaging) the start is the nominal costs and the score is the mean
ratio. The pairwise-comparison query pool keeps its own 1,000 candidates (a query-design choice, not the fitter).

- **U0 (sanity, must hold before anything else is read):** at seed 42, Fixed reproduces `W_direct_box` of
  box_calibration.csv / box_calibration_confirm2.csv in every pair within 1e-9. If not, stop and find the difference.
- **E5u:** the 5 E5 claims T, A, P, I, H are rerun with their original bars at seeds 42, 43 and 44 ->
  `elicitation_e5u.csv`, `elicitation_e5u_seed43.csv`, `elicitation_e5u_seed44.csv`.

## Item 3: biased answers (B1-B3) and linked costs (L1-L2)

All on the threshold method T with sigma 0.15 and h 0.3, the same fitter, bars as for T: **mean W <= 0.9 x Fixed and
W below Fixed in >= 9 of 12 pairs**, each variant judged separately.

- **B1 (consistent bias):** every stated log ratio is shifted by +ln 1.3 (variant `B_up`) or -ln 1.3 (`B_down`) before
  the noise.
- **B2 (anchoring):** the stated centre is the midpoint, in log space, between the true ratio and the default ratio.
- **B3 (misread threshold, 3 actions):** for the answer-versus-abstain question the deployer reports
  missed / ((1 - pi) wrong + pi wrong_null), with pi the share of "no label applies" items in the calibration split,
  and the system reads it as missed / wrong. The other questions are unchanged.
- **Linked cost settings:** the log factor of each cost keeps its uniform(-ln 2, ln 2) marginal, but within the groups
  (wrong, wrong_null) and (ask, ask_null) the factors are linked by a Gaussian copula with correlation 0.7 (seed 42).
  The settings are the corners where every group's costs lie on the same side plus 200 such draws. Box calibration
  and every rule still use the full independent box: the system does not know about the link.
- **L1:** box calibration with the robust rule has a lower W than guessed costs on the linked settings in >= 10 of 12
  pairs. Robust rule, box + guessed costs and 4-outcome + robust are reported without a bar.
- **L2:** T main, with the deployer answering at each linked setting, has W below Fixed on the linked settings in
  >= 9 of 12 pairs.

## Item 5: a reference that does not depend on one posterior (X1)

W* = the maximum over the settings of the ratio to the cheapest known-cost Chow rule over the 6 posteriors of
docs/EXTERNAL_REVIEW_SPEC.md R6b (already computed there as `Wcommon_*`). The declared W and K claims keep their
reference; W* is reported beside them.

- **X1 (check, the mean is already known from R6b):** box calibration with the robust rule has a lower W* than guessed
  costs in >= 10 of 12 pairs.
- Reported without a bar: W* for the E5 methods (Fixed, T main, B1-B3, A_k5, P_k5, I_flip0.1), and the 95th percentile
  over the settings of the ratio (P95) for the main-table methods.

## Items 4 and 6: writing only

- Item 4: the main text of paper_v2 ends on page 8; the rule-search remnants leave the main text.
- Item 6: the expert-error result (N1) is stated as a condition of the main claim in the abstract, contribution 2,
  Finding 3 and the conclusion.

## Outputs

`outputs/results/revision_v2.csv` (L1, X1, P95; `scripts/revision_v2.py`), `elicitation_e5u*.csv` (U0, E5u, B, L2,
E5 W*; `scripts/elicitation.py cpu`). The E5 code that produced `elicitation_e5*.csv` is kept as
`legacy/elicitation_e5_original.py`. The paper tables are generated from these files.
