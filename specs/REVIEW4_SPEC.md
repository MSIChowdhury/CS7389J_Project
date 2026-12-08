# Review 4 (course faculty, 2026-11-30): declared before any run

Source: faculty feedback on the project update. 4 requests, each mapped to an analysis below. Every analysis reuses
cached reader outputs on CPU, except R, which reruns 1 reader on the GPUs. Fitting settings are the declared main
settings (box calibration m 50, eta 0.5, 200 corrections; robust search seed 42) unless a section says otherwise.
Results are reported as they come out (AGENTS.md: report, do not act). Script: `scripts/review4.py`.

Literature check (scope discipline): reporting absolute regret next to ratios, diagnosing failures component by
component, and sensitivity to the uncertainty set and to calibration-set size are standard in robust decision making
and calibration work (minimax regret: Savage 1951, Boutilier et al. 2006; calibration sample size: Kumar et al. 2019,
"Verified uncertainty calibration"). None is a new method. Each does evidentiary work for RQ3 (when the gain holds).

## F. Absolute costs and the meaning of W (descriptive, no bar)

On the 12 evaluation pairs and the 6 untouched pairs, for guessed costs, the robust rule, box + guessed and box +
robust: (i) the worst additive regret, max over the evaluated settings of (mean test cost of the rule - mean test cost
of the known-cost reference), in cost units per item and per 1,000 requests; (ii) the mean additive regret over the
200 random settings; (iii) the mean test cost at the default costs. W is described in the paper as the largest ratio
over the evaluated settings (corners and 200 draws), not a bound over the range.

## D. Diagnosis of the 5 losses (descriptive, with a declared classification rule)

Losing pairs (box + robust W above guessed W): HWU64-OOS OLMo 2 and Granite 4.0, Climate-FEVER Gemma 3, SciFact
Granite 4.0, MultiNLI Gemma 3. Comparison: the winning pairs of the same 4 datasets (7 pairs) and the 12 evaluation
pairs. For each pair and each of the 4 methods (guessed, robust, box + guessed, box + robust):
- calibration: 4-outcome ECE (10 quantile bins) and the corner-group decision calibration gap (box_dce), each on the
  calibration split and on the test split;
- actions: test shares of answer, ask and abstain;
- costs: W, the setting where W occurs (corner or interior, and which costs are at their limits), the realized test
  cost and the reference cost there;
- the robust rule's predicted worst corner ratio (search split, expected costs) against its realized one;
- shift between calibration and test: total variation distance of the 4-outcome mix, and the Kolmogorov-Smirnov
  statistic of the top-label probability.

Classification of each loss, applied in this order (first match wins):
1. **Miscalibration that box calibration did not fix:** test box_dce after box calibration >= 2x the mean test
   box_dce of the 12 evaluation pairs after box calibration.
2. **Corrections that do not transfer (split shift or overfitting):** calibration-split box_dce after box calibration
   <= the evaluation-pair mean, while the test box_dce is >= 1.5x its calibration-split value.
3. **Rule selection:** neither 1 nor 2, and box + guessed has a lower W than box + robust (the robust rule's cost
   choice hurt on a reasonably calibrated posterior).
4. **Calibration step hurt:** neither 1 to 3, and W(box + guessed) > W(guessed).
5. **Unexplained** otherwise.
Bar for the diagnosis being informative (D1): at least 4 of the 5 losses fall in classes 1 to 4.

## S. Sensitivity (12 evaluation pairs)

**S1, cost-range width.** Factors f in {1.25, 1.5, 2, 3, 4}: each cost in [default / f, default x f]; corners of that
range plus 200 log-uniform draws (seed 42); box calibration refit on that range's corners; robust candidates as in the
main method with spread f^2 (Pair(factor=f)). f = 2 must reproduce the declared main results, and f = 1.5 and 4 the
earlier analysis (review_analyses.csv A4), exactly.
- S1a: at f = 3, box + robust W < guessed W in at least 10 of 12 pairs.
- S1b: the mean relative cut of the excess, (W_guessed - W_box_robust) / (W_guessed - 1), is smaller at f = 1.25 than
  at f = 2 (the gain shrinks as the range narrows).
Reported: per f, mean W of the 4 methods, pairs won, mean relative cut, worst additive regret.

**S2, calibration data.** The calibration split is subsampled (without replacement) to 50, 100 and 200 items and to
50% and 100% of its size, 20 subsamples per size (seed 42; 100% is the full split once). The calibrated posterior
(logistic fusion), box calibration and the robust rule are all refit; search and test splits are unchanged. A size
larger than the split is skipped.
- S2a: at 50% of the calibration split, the mean over subsamples of box + robust W is below guessed W (refit on the
  same subsample) in at least 10 of 12 pairs.
- S2b (reported): the smallest size at which box + robust wins in at least half of the subsamples in at least 9 of 12
  pairs.

## R. Reasoning reader with a larger token budget (GPU)

Nemotron Nano 9B v2 (pinned revision), reasoning on, 4,096 generated tokens per try instead of 1,024
(max_model_len 8,192), everything else as the update E3 reasoning arm. Datasets: CLINC150 first, then BANKING77-OOS,
VitaminC and FEVER; 1 model per GPU, both GPUs. New outputs in outputs/full/update/Nemotron-Nano-9B-v2-b4096/; the
1,024-token outputs are kept.
- R0 (validity): fewer than 5% of CLINC150 tries stop at the token limit. If not met, report and ask before 8,192.
- R1 (exploratory, no bar, as in E3): box + robust W against guessed W per dataset, top-label accuracy, invalid and
  truncated tries, items with no valid try; compared with the 1,024-token run.

## Deviations

- **R, added before running it (2026-11-30):** at 4,096 tokens, CLINC150 had 0 of 16,008 tries at the token limit (R0 met)
  but still 9,160 invalid tries (1,024 tokens: 9,178), with about the same total tokens. The earlier explanation
  (invalid = truncated) is therefore wrong. Diagnostic R2 (descriptive, no bar): the first 100 CLINC150 items in
  manifest order, 8 tries each with the same prompts, seeds and 4,096-token budget, 1 GPU; raw outputs saved; each
  invalid try classified as (a) no `</think>`, (b) no JSON object after it, (c) JSON that does not parse or lacks
  fields, (d) a label outside the label set (with the label written), (e) confidence outside 0 to 100.
- **R2 result and R2b, added before running R2b:** the first 100 items had 53 of 800 invalid tries (51 a label outside the
  set, mostly a domain heading such as "small talk"; 2 without `</think>`), against 41 of 800 for the same items in the
  full run, so R2 reproduces the full run. Valid tries per item fall from 5.2 in the first 200 items to 2.0 to 2.8 later,
  so the first 100 items are not representative. R2b: the same diagnostic on 100 items drawn at random from all 2,001
  (numpy seed 42), reported beside R2.

- **R3, added before running it (2026-11-30, approved by Sameer):** an exploratory prompt variant for the reasoning
  reader on CLINC150 only. The reasoning tail gains 1 line: `The label must be exactly 1 of the allowed intent names
  above, never a domain name.` Everything else as R (4,096 tokens, same seeds, same P(True)); raw outputs saved. Output
  directory outputs/full/update/Nemotron-Nano-9B-v2-b4096-fix/clinc150/. Validity bar R3a: fewer than 10% invalid
  first-pass tries. Reported (no bar): W of the 4 methods, accuracy, invalid causes as in R2, and how many invalid
  "domain: intent" answers a mapping to the intent after the colon would recover. The R result stays the reported
  reasoning-reader result; R3 is reported beside it and is not comparable to the other readers' prompts.

- **K, added before running it (2026-12-01, requested by Sameer: "Do even the optional stuff"):** decision counts, to
  state the benefit in outcomes a deployer can picture. On the 12 evaluation pairs (and, descriptive only, the 6
  untouched pairs), for guessed costs and box + robust (also the robust rule and box + guessed), per 1,000 test
  requests: wrong answers (answer when the top label is not correct), of which answers when no label applies; correct
  answers; asks; needless abstentions (abstain when a label applies); correct abstentions. Under unknown costs a rule's
  actions do not depend on the true costs, so 1 count per method and pair covers every cost setting. Main settings as
  F (m 50, eta 0.5, 200 corrections, search seed 42), cached reader outputs, CPU. Self-check: the 5 counts sum to
  1,000. Literature: counting errors and abstentions next to cost is the usual risk-coverage view of selective
  prediction (Geifman and El-Yaniv 2017), not a new method.
  - **F7 (declared bar):** box + robust gives fewer wrong answers per 1,000 test requests than guessed costs in at
    least 9 of the 12 evaluation pairs. Reported either way, with the asks and needless abstentions it trades for them.

## Results (2026-11-30; reported, not acted on)

- F: worst additive regret per item on the 12 evaluation pairs 1.68 / 1.59 / 1.67 / 1.35 (guessed / robust / box +
  guessed / box + robust), about 325 units per 1,000 requests between guessed and box + robust; new datasets 1.35 / 1.25
  / 1.65 / 1.34, untouched 1.48 / 1.36 / 1.45 / 1.43.
- D1 MET (5 of 5 classified). HWU64-OOS OLMo 2 and Granite 4.0: class 1 (test box_dce 0.57 and 0.54 vs evaluation mean
  0.16); the no-label share is 41% in calibration and search vs 24% in test (TV 0.17-0.18). Climate-FEVER Gemma 3,
  SciFact Granite 4.0, MultiNLI Gemma 3: class 2; 6 of the 7 wins also meet class 2's condition. Losses had guessed W
  1.81 vs 2.20 in the wins.
- S1a MET (11 of 12 at f = 3); S1b MET (mean cut 0.209 at 1.25 vs 0.271 at 2). Wins 10/11/12/11/11 of 12 at f =
  1.25/1.5/2/3/4. f = 2 reproduced the declared results and f = 1.5, 4 the A4 rows (96 of 96).
- S2a MET (12 of 12 at half the split, mean win share 0.85); 50/100/200 items: mean win share 0.67/0.64/0.75; S2b
  smallest size 50 (non-monotone: 10, 9, 9 pairs at 50, 100, 200).
- R0 MET (0 of 16,008 CLINC150 tries at the limit; 1 of 92,648 overall). R1: box + robust < guessed in 4 of 4, mean
  1.757 vs 2.226 (CLINC150 1.317 vs 1.321). CLINC150 still 9,160 invalid tries and 177 empty items.
- R2 (first 100 items): 53 of 800 invalid. R2b (100 random items): 530 of 800 invalid, 529 labels outside the set
  (domain headings such as "small talk", "kitchen and dining", or "domain: intent"), 1 without `</think>`.
- R3 (prompt variant, CLINC150): R3a NOT MET (3,166 of 16,008 first-pass tries invalid, 19.8%, bar < 10%). 3,097 labels
  outside the set, 68 without `</think>`, 1 at the limit; 347 invalid "domain: intent" answers a mapping would recover.
  7 items with no valid try (R: 177); accuracy 0.860 (R: 0.743). W guessed / robust / box + guessed / box + robust
  1.645 / 1.740 / 1.574 / 1.532 (R: 1.321 / 1.397 / 1.242 / 1.317). The R result stays the reported one.
- D, component view (presentation of declared D and F quantities, no new run, read after the fact): HWU64-OOS box
  calibration alone raised W (1.77 -> 2.00, 1.48 -> 1.72) and abstention; Climate-FEVER no shift (0.03), robust alone
  helped, box alone hurt, robust on box posterior predicted its worst corner 0.52 too low (wins mean 0.15); MultiNLI
  0.38 too low; SciFact prediction accurate (+0.01) but answers 37% -> 15% (rule selection). Worst additive regret
  lower with box + robust than guessed on Climate-FEVER (1.55 vs 1.57) and MultiNLI (1.13 vs 1.26). The misprediction
  size as the separating factor was noticed after the run and is not tested.
- K (2026-12-01): F7 MET at the bar (9 of 12). Per 1,000 test requests on the 12 evaluation pairs, guessed costs ->
  box + robust: wrong answers 48.5 -> 30.5 (no label applies 21.3 -> 11.3), correct answers 264.2 -> 206.2, asks
  54.3 -> 105.6, needless abstentions 369.2 -> 390.2, right abstentions 263.8 -> 267.4. Untouched (descriptive):
  wrong 38.8 -> 41.0, asks 0 -> 48.3, needless abstentions 312.4 -> 275.3. The gain buys fewer wrong answers with more
  questions and fewer answers, and on untouched data it does not lower wrong answers.
