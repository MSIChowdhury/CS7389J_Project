# Review Analyses Spec (declared 2026-11-17, before any of these results exist)

Sameer approved on 2026-11-17 ("Do both, writing fixes first then the analyses") the analyses listed in
`docs/MOCK_REVIEW_AND_REBUTTAL.md` (items 2 to 7). They answer the mock reviewers' questions about the
unknown-cost results. Nothing here changes a declared result: K1-K4 and K1r-K4r stay as reported, and the
method (box calibration m 50, eta 0.5, 200 corrections; robust rule by random cost search, seed 42) is
unchanged unless an item says otherwise.

**Pairs:** the 12 evaluation pairs (6 held out, 6 fresh test) of `docs/BOX_CALIBRATION_SPEC.md`.
**Methods (Table 3):** guessed costs (plug-in Chow on v3), robust rule on v3, box + guessed costs,
box + robust rule, 3-outcome posterior + robust rule. Definitions of cost range, corners, evaluation set
(corners + 200 draws, seed 42), reference a*(c) (Chow on v3 at the true costs), W and M as before.

## Scope check (AGENTS.md)

Each item answers a named reviewer question about an existing claim (evidentiary work for K1-K4). No new
technique or dataset. Literature: tail averages (CVaR-style) and bootstrap over fitting data are standard
practice; no check needed beyond the mock review.

## Report-only analyses (no bar)

- **A1 Tail average.** T10 = mean of the worst 10% of ratios over the evaluation set (rounded up to whole
  settings). Per pair and method; 1,000 bootstrap resamples of test items (seed 42, reference recomputed on
  the resample) give 95% percentile intervals of T10 for each method and of T10(guessed) - T10(box + robust).
- **A2 Best-of reference.** At each cost setting, the reference is the cheapest of the 5 methods there
  (instead of Chow on v3). Report W and M of each method against it.
- **A3 Fitting resamples.** 50 draws (seed 42): resample the calibration rows and the search rows with
  replacement, refit v3, box calibration and the robust rule, evaluate on the fixed test split with the
  original reference. Report per pair the median and 5th to 95th percentile of W for guessed costs and
  box + robust, and the share of draws where box + robust has the lower W. The reader outputs are not
  resampled (no new reader runs).
- **A5 Search seeds.** The robust cost search of box + robust with candidate seeds 42 to 46; report the
  range of W per pair. The method is not changed to a deterministic search: changing it after the held-out
  evaluation would invalidate the declared results. The spread is reported instead.
- **A6 Correction cap.** Box + robust with a cap of 400 corrections instead of 200: W, number of
  corrections, and the size-weighted gap at stopping.

## Claims (A4, range sensitivity)

Ranges: narrow, each cost in [default / 1.5, default x 1.5]; wide, [default / 4, default x 4]. For each range:
corners of that range, 200 draws log-uniform within it (seed 42), box calibration refit with the corners of
that range (m 50, eta 0.5), robust cost search with candidates default x exp(U(-2 ln f, 2 ln f)) where f is
the range factor (f = 2 reproduces the main setting), seed 42. All 5 methods reported.

- **Z1 (narrow).** W(box + robust) < W(guessed) in at least 9 of 12 pairs, and the mean over pairs of
  (W_guessed - W_box) / (W_guessed - 1) is at least 0.15.
- **Z2 (wide).** W(box + robust) < W(guessed) in at least 10 of 12 pairs, and the mean cut is at least 0.25.

## Outputs

`outputs/results/review_analyses.csv` (METHODOLOGY §9 schema). Results are reported to Sameer before any
paper change (AGENTS.md).
