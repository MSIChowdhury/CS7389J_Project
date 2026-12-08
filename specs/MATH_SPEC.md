# Math direction: claims, checks and bars (declared 2026-12-01, before any proof or run)

Branch `math-direction`, from tag `main-work`. Plan and literature: docs/MATH_DIRECTION_PLAN.md.
IDs: MT = a theorem with its numerical check, ME = an experiment. They do not reuse any paper claim ID.
Rules: every bar below is fixed now and is not changed after a result (AGENTS.md); results are reported, not acted on;
no study with people; one model per GPU; CPU work uses cached reader outputs; results go to outputs/results/math_*.csv.
A theorem's numerical check is a falsification test: a single violation means the proof (or the code) is wrong,
and the claim is withdrawn or corrected and logged, never quietly re-stated.

## Notation (matches src/method/box_calibration.py)

Items i = 1..n of a split, outcome o_i in {0 top label right, 1 no label applies, 2 second menu label right, 3 other},
posterior q_i in the 4-simplex, actions {answer, ask, abstain}. A cost vector k lies in the box
C = prod_j [k_j^0 / f, f k_j^0] (f = 2 in the main work), V its 2^m corners. c_k(a, o) is linear in k with
nonnegative coefficients (q_costs). A rule fixes actions a_i that do not depend on k.
N(k) = mean_i q_i . c_k(a_i, .) (rule's expected cost under the posterior it used), D(k) = mean_i min_a q'_i . c_k(a, .)
(expected cost of the known-cost reference on posterior q'), R(k) and Ref(k) the realized versions with e_{o_i} in place
of q. W_exp = max_k N/D, W = max_k R/Ref (the main work's W, over corners and 200 draws).

## Theory claims

- **MT1 Separation.** For any rule that sees only p = P(top label correct), there are two posteriors with the same p
  (rest on "no label applies" vs on "other") for which its worst-case regret over C is at least
  Delta(p, C) = min( sup_C [(1-p) c_wrong_null - p c_missed]_+ , sup_C [p c_missed - (1-p) c_wrong]_+ ) per item
  (answer/abstain comparison; the full statement includes ask). A rule that sees the full outcome vector avoids this
  term. Check (ME2): the computed lower bound never exceeds the exact minimax regret of the best p-only rule on a
  grid of p, for f in {1.25, 1.5, 2, 3, 4}.
- **MT2 Corner theorem.** For a fixed rule, max over C of N/D and of N - D are attained at a corner of C (N linear,
  D concave, Dinkelbach). Check (ME3a): on all 24 pairs (12 evaluation, 6 additional, 6 untouched) and the 4 main
  methods, the largest N/D over 10^5 log-uniform interior draws never exceeds the largest corner value by more than
  1e-9. Bar: holds in 96 of 96.
- **MT3 Realized vs expected.** With delta = sum_a || mean_i 1{a_i = a} (e_{o_i} - q_i) ||_1 (rule groups),
  eps(C) = sup_{k in C} sum_a || mean_i 1{a*_i(k) = a} (e_{o_i} - q'_i) ||_1 (reference decision regions over the box),
  chat = the largest single cost over C, and D_min = min_C D (a corner, D concave):
  W <= (W_exp + delta chat / D_min) / (1 - eps(C) chat / D_min) whenever eps(C) chat < D_min.
  This is a deterministic inequality on one split. Check (ME3b): computed on each test split with eps(C)
  estimated on corners plus 10^5 interior draws (a lower estimate of the sup, stated as such): W <= bound in 96 of 96.
  Finite-sample part: the population version adds a uniform-convergence term over the class of decision regions
  (intersections of 2 halfspaces in the simplex, VC dimension O(1)), giving n = O((d_VC log n + log(1/delta))/eps^2);
  the corner-only version gives n = O(log(|V| |A| / delta) / (eps^2 g_min)). Checked against learning curves in ME4.
- **MT4 Link to Kiyani et al. (ICLR 2026).** Calibration on the reference decision regions of every k in C is an H
  that makes their distribution-robust rule equal the plug-in rule for every k in C at once. Status: to prove;
  may hold only for expected costs. Check: ME8.
- **MT5 Calibrator convergence.** Patching on a finite group class stops after O(1/eps^2) rounds (additive update;
  the log-scale update is checked numerically). Check: the number of patches used vs the bound on all 24 pairs.
- **MT6 Value of cost information.** Minimax regret is monotone in C and Lipschitz in the log-width of C, with an
  explicit constant. Check (ME7): the bound holds at every width f in a continuous sweep on all 12 evaluation pairs.
- **MT7 Conformal guarantee over the box.** For a threshold family of answer/ask/abstain rules, the loss
  L(lambda) = max over corners of the normalized realized cost equals the max over C (MT2, per item), so one run of
  conformal risk control gives E[cost_k] <= alpha for every k in C at once when L is monotone in lambda
  (monotonized otherwise). Check: ME6.

Before each proof: a targeted literature search for that exact statement, logged in docs/STATUS.md.

## Experiments and bars

- **ME1 Mechanism.** Within each of the 12 evaluation pairs, over all fits (5 calibration sizes x 20 subsamples x
  calibrators guessed/box/3-outcome/4-outcome/temperature/Dirichlet), Spearman correlation of W with (a) the
  corner-group calibration error on the test split and (b) 4-outcome ECE and (c) correctness ECE.
  Bar: |rho(a)| > max(|rho(b)|, |rho(c)|) in at least 10 of 12 pairs. A mixed-effects model (pair random effect)
  is reported without a bar.
- **ME2 Synthetic separation (MT1).** Bar: the MT1 check holds at every grid point; the exact minimax regret gap
  between p-only and full-q rules is reported per f.
- **ME3 Corner exactness and gap (MT2, MT3).** Bars as in MT2, MT3; the bound's tightness (bound / W) is reported.
- **ME4 Sample complexity and small-sample calibrator.** Learning curves at n in {25, 50, 100, 200, 400, half, full}
  (20 subsamples each). M2s = box calibration whose corrections are shrunk toward the 3-outcome multinomial fit by
  the group-size weight |G| / (|G| + tau), tau = 50 fixed now. Bar: the mean W of M2s is below that of box
  calibration at both n = 100 and n = 200 in at least 9 of 12 pairs. The measured corner-group error is reported
  against the MT3 corner-only rate (slope on a log-log plot, no bar).
- **ME5 Exact minimax over the corners (M1).** The cost vector chosen by an LP over the corners (exact for expected
  costs by MT2) vs the 4,000-candidate search. Bars: the LP's expected worst corner ratio on the search split is
  <= the search's in 12 of 12 (a property of the optimum), and its test W is within 0.01 of the search's or lower in
  at least 11 of 12.
- **ME6 Conformal cost-box rule (M3, MT7).** 1,000 random calibration/test splits per pair, alpha in {0.05, 0.10}
  on the normalized cost. Bar: the mean realized normalized cost at every corner is <= alpha + 3 Monte Carlo standard
  errors in all 12 evaluation pairs. Cost, ask rate and abstain rate vs conformal abstention (Yadkori et al. 2024),
  action-conditional conformal (Zhu et al. 2026), the P(True) threshold and the selective-prediction risk-coverage
  curve are reported without a bar.
- **ME7 Value of cost information (MT6).** Continuous width sweep f in [1.1, 5]; bar as in MT6.
- **ME8 Doubly robust.** Our rule vs Kiyani et al.'s robust rule (their public code, H = the corner groups and
  H = correctness bins) under (a) unknown costs, (b) known costs with a shift between calibration and test,
  (c) both. Bar for (a): our W is lower in at least 9 of 12 pairs. (b) and (c) are reported without a bar.
- **ME9 Stress tests (no bars, reported).** Calibration on one dataset and test on another of the same type;
  10% and 20% label noise in the calibration split; asymmetric and correlated cost boxes; the corner chosen
  adversarially per item.
- **ME10 NLP grounding (GPU, optional).** Declared in its own spec once an ambiguity dataset and a model are chosen.

Statistics: per-pair counts are the bars. Where a test is reported (sign test across pairs), p-values within an
experiment are Holm-corrected. Intervals are 95% bootstrap over test items, and over datasets as clusters where stated.

## Deviations (declared before computing)

- **MT3b, added 2026-12-01 after MT3 came out vacuous, before computing it.** Measure calibration error in cost units.
  For each evaluated cost k in S (corners plus the same 1e5 draws): Delta_rule(k) = R(k) - N(k) and
  Delta_ref(k) = Ref(k) - D(k) (the decision-calibration errors of Zhao et al. 2021 at k). Exact identity:
  R/Ref = (N + Delta_rule)/(D + Delta_ref). Bound: with dc = max_S Delta_rule^+, ec = max_S (-Delta_ref)^+ and
  W_exp, D_min from the corners, W <= (W_exp + dc/D_min)/(1 - ec/D_min) when ec < D_min.
  Bars: (a) finite in 96 of 96; (b) median bound / W <= 1.5. Reported without a bar: the share of W - 1 that the
  expected part explains, (W_exp - 1)/(W - 1), per method. The vacuous MT3 result stays reported.
- **MT1 with the ask action (before computing ME2).** The p-only value is min over a of max over {qA, qB} of the
  worst-case regret, and the worst-case regret of a fixed action is convex in k, so it is attained at a corner
  (Theorem 2's argument). Lower bound used in ME2: L = min( rA(answer), rB(abstain), max(rA(ask), rB(ask)) ) with
  corner suprema; separation gap G = p-only value - full-posterior value. ME2 bar unchanged (L <= p-only value at
  every grid point), on both the menu and the expert default tables. Added without a bar: a synthetic population
  (p uniform, the rest split between "no label" and "other" by s ~ Beta(a, a), a in {0.5, 2, 10}), comparing the
  realized worst-case regret at the corners of a correctness-calibrated posterior (rest spread by the population
  average split) with the true posterior, 20 seeds of 5,000 items.
- **ME1/ME4 implementation details, declared before running.** (1) ME1 drops the Dirichlet calibrator, which the
  codebase does not have; the calibrators are v3 (the main posterior), box, 3-outcome (v4), 4-outcome multinomial
  (mn) and temperature scaling, each refit on every subsample. (2) Rules: guessed = Chow at the default costs on v3;
  every calibrator also gets the robust rule (P.direct). W is always against the full-split reference P0.ref, as in
  review4 S2. (3) M2s = box patching that starts from the 3-outcome posterior (v4) with each patch's log-shift
  multiplied by |G| / (|G| + 50); the ME4 comparison is M2s + robust vs box (on v3) + robust. (4) Sizes
  {25, 50, 100, 200, 400, half, all}, 20 subsamples each (all: one fit), seed 42, sizes above the split skipped; ME1
  uses {50, 100, 200, half, all}. (5) Errors on the test split: corner-group decision calibration gap (box_dce),
  4-outcome ECE (ece4, 10 quantile bins) and correctness ECE (10 quantile bins on q_0).
- **ME6b, Learn then Test (declared 2026-12-01 after ME6 was infeasible, before running; approved by Sameer).**
  Non-monotone loss, so Learn then Test (Angelopoulos et al. 2021) replaces conformal risk control. Same rule families
  (Chow with wrong-answer costs x lambda, 37 values; top-probability threshold, 41 values) and the same per-input loss
  (largest realized cost over the corners / chat, NOT monotonized). For each lambda, Hoeffding p-value
  p = exp(-2 n (alpha - Rhat)^2) if Rhat < alpha else 1, Bonferroni at delta / |grid|, delta = 0.1; among the
  rejected (certified) lambdas the boldest (fewest abstentions) is chosen; none certified = infeasible.
  Guarantee: with probability >= 1 - delta over the calibration half, E[c_k] <= alpha * chat for every k in the box.
  alpha in {0.15, 0.20}: CHOSEN AFTER SEEING that 0.05 and 0.10 are infeasible (most cautious rule at about 0.13);
  this is disclosed. Bar: over 1,000 random 50/50 splits of the test split, the share of splits where the evaluation
  half's worst-corner normalized cost exceeds alpha is <= delta + 3 Monte Carlo standard errors, in every pair that is
  feasible in at least half the splits. Reported without a bar: feasibility, ask and abstain rates, and the threshold
  family. (The evaluation half's own sampling noise makes this check conservative against the method.)
- **ME4b, the plain 3-outcome calibrator at small sizes (declared before running; approved by Sameer).** A follow-up
  on pairs whose ME4 results we have seen (the hypothesis came from them). Fresh subsamples (seed 7, 20 per size) at
  100 and 200 calibration items. Bar: the mean W of 3-outcome + robust is below that of box + robust at both sizes in
  at least 9 of 12 evaluation pairs.
- **MT3 framing (approved by Sameer).** In the paper MT3 is presented as the exact decomposition
  R/Ref = (N + Delta_rule)/(D + Delta_ref); the bounds of MT3 and MT3b become loose corollaries, reported as such.
- **ME9 implementation (declared 2026-12-01 before running; no bars, reported).** Box + robust vs guessed costs, W
  against each pair's own known-cost reference. (a) Cross-dataset calibration: the box patches are fitted on the
  calibration split of the other dataset of the same type and the same model family (BANKING77-OOS <-> CLINC150 for
  menus, VitaminC <-> FEVER for experts), then applied to the target posterior; the target's own v3 posterior and
  search split are kept. (b) Label noise: 10% and 20% of calibration-split outcomes replaced by a uniformly drawn other
  outcome (seed 42), box refitted. (c) Asymmetric box: each cost in [k0 / 1.5, 3 k0] (corners plus 200 log-uniform
  draws, seed 42), box refitted on those corners. (d) Per-input adversary: mean over inputs of the largest corner
  regret, max_v [c_v(a_i, o_i) - c_v(a*_i(v), o_i)].
- **ME1 mixed-effects model (declared before running; reported without a bar).** Per-fit records of ME1 regenerated
  with the same seed; W regressed on the standardized corner-group gap, 4-outcome ECE and correctness ECE with a random
  intercept per pair (statsmodels MixedLM); coefficients and 95% intervals reported, plus the same model with each
  predictor alone (marginal R2 by likelihood comparison).
  Deviation before running: statsmodels is not in the image, so the random intercept is replaced by pair fixed
  effects (the within-pair estimator: W and the predictors demeaned within each pair, then OLS with pair-clustered
  bootstrap intervals, 2,000 resamples of pairs); the single-predictor comparison uses within-pair R2.
- **ME10 implementation (declared 2026-12-01 before any reader ran and before the model was downloaded; the AmbiEnt files had been inspected for their format and label counts only; "run it", Sameer).**
  *Falsifiable sentence:* on a dataset where inputs are genuinely ambiguous, and with a newer model generation, box
  calibration with the corner-exact robust rule still lowers the worst-case ratio, its mechanism (corner-group
  calibration) still predicts W, and the rule routes ambiguous inputs to review more often than unambiguous ones.
  *Dataset:* AmbiEnt (Liu et al. 2023, "We're Afraid Language Models Aren't Modeling Ambiguity";
  github alisawuffles/ambient, commit 1fcb43effda068f3047d46b6f9ff0e50e0ee1c1b, dev + test, 1,645 items, 579 with
  more than 1 valid label; the repository states no licence, so it is used for research only and not redistributed).
  Premise = evidence, hypothesis = claim, entailment / contradiction / neutral -> SUPPORTS / REFUTES / NOT ENOUGH INFO
  (neutral is the null label, as MultiNLI), FEVER prompt and the expert cost table. An unambiguous item keeps its
  label. For an ambiguous item the intended label is the label of 1 of its disambiguations drawn uniformly (seed 42),
  the reading the user had in mind; the reader sees only the ambiguous text, and expert review resolves the reading.
  Splits 20/20/60 stratified by (ambiguous, intended label), seed 42.
  *Model:* Granite 4.2 30B (ibm-granite/granite-4.2-30b-fp8, revision bee6d7463fd7064455f59ac480a3fcdcae5cb801,
  released 2026-08, official FP8, Apache 2.0), thinking disabled through the chat template (enable_thinking false).
  Chosen because the project approves non-Chinese checkpoints only (Qwen3 excluded), Gemma 4 needs a newer vLLM than
  the image's 0.12 (upgrading would change the environment of every earlier result), and Granite 4.2 is the newest
  approved-origin model the image serves unchanged. It is a newer generation of a family we already use, not a new
  family; this is disclosed. Batched protocol as the Llama 3.3 reader (update.batched_signals).
  *Runs (1 model per GPU, both GPUs):* the 3 family readers on AmbiEnt (update.run_family_reader, as SciFact and
  MultiNLI), Granite 4.2 on AmbiEnt and on the 4 evaluation datasets.
  *Bars:* ME10a: on AmbiEnt, box + robust has lower W than guessed costs in at least 3 of 4 pairs (3 families +
  Granite 4.2). ME10b: with Granite 4.2 on BANKING77-OOS, VitaminC, CLINC150 and FEVER, at least 3 of 4. ME10c: on the
  8 new pairs, the corner-group gap has a larger Spearman correlation with W than both ECEs (ME1 procedure) in at least
  6 of 8. ME10d: on AmbiEnt, box + robust sends a larger share of ambiguous than unambiguous test items to expert
  review in at least 3 of 4 pairs. Reported without a bar: accuracy, invalid tries, LP-dual vs search, ask rates.
  *Dropped from the plan (scope):* cost boxes written by a local LLM for deployment scenarios.
  *Deviation (before any Granite 4.2 output):* the checkpoint was written by compressed-tensors 0.14 and the image
  has 0.12.2, whose vLLM config rejects the keys scale_dtype and zp_dtype. Both are null (the default) in every
  group, so they are dropped at load through vLLM hf_overrides (asserted null); the weights and files are unchanged.
- **Round 3 (declared 2026-12-02 before any of it ran; Sameer: "Do ALL of them and run them").**
  *Prior art (literature check done first):* minimax regret over imprecise utilities as linear programs, with
  vertex arguments and regret-guided elicitation, is established (Boutilier et al. 2006, AIJ); maximin ratio via a
  line search over regret problems is known in robust pricing (Anunrojwong et al. 2024); top-label calibration (Gupta
  and Ramdas 2022) is related to MT1. The paper must cite these and present MT2 as an application of known tools to
  a ratio with a concave reference; ME13 is regret-guided elicitation applied to our setting, not a new idea.
  - **ME11 error bars (reported, no bar).** Paired bootstrap over test items (1,000 resamples, seed 42, rules
    fixed): 95% intervals for W differences ours - guessed, ours - Kiyani bins, 3-outcome - box, per pair and for the
    12-pair mean (resampling within every pair).
  - **ME12 when the method helps.** Statistic S per pair: mean over 10 confidence bins (calibration split) of the
    variance of the 3-outcome posterior's split q1 / (1 - q0). Gain G = W(minimax, confidence only) - W(minimax, box).
    Bar: Spearman(S, G) >= 0.3 with one-sided permutation p < 0.05 (10,000 permutations) over the 20 existing pairs
    (12 evaluation, 4 AmbiEnt, 4 Granite 4.2). Untouched and Mistral pairs reported separately. Theory: a
    proposition that the price of seeing only confidence is 0 when the split is constant given p.
  - **ME13 elicitation guided by the minimax program.** True costs: 200 log-uniform draws in the f = 2 box (seed 42).
    Each question asks whether cost j is above the midpoint of its current range (answered truthfully) and halves
    that range. Policies: guided (pick the j whose halving gives the lowest expected minimax LP value, averaged over
    both halves, on the box-calibrated search split), random order (20 orders, seed 42), fixed order of the saved
    paper. After k = 1..5 questions, Chow's rule at the LP dual of the narrowed box; realized ratio R/Ref at the true
    costs on test. Bar: after 2 questions, guided mean ratio below random-order mean ratio in >= 9 of 12 pairs.
  - **ME14 3-outcome then box corrections.** Posterior v4box (box patches fitted on the 3-outcome posterior, as
    external_review.posteriors). Bar: mean W over the 12 pairs below both 3-outcome (1.911) and box (1.930), and below
    guessed costs in 12 of 12.
  - **ME15 a cheaper certificate.** As ME6b with Hoeffding p-values replaced by betting-based (hedged capital,
    Waudby-Smith and Ramdas) p-values. Bar at alpha = 0.20: lower mean abstention than Hoeffding in >= 8 of the 11
    pairs feasible for both, with violation rate <= delta + 3 se in every counted pair. Reported without a bar: a
    corner-ratio certificate, loss max_v [c_v(a) - t c_v(Chow_v)] rescaled to [0, 1], t in {1.5, 2, 3}.
  - **ME16 untouched datasets (GPU; bars fixed before any of their data is downloaded).** ANLI (facebook/anli,
    dev + test of rounds 1-3, neutral as NOT ENOUGH INFO, FEVER prompt, expert table; 1,000 per label sampled, seed
    42) and ROSTD (github vgtomahawk/LR_GC_OOD, fbrelease split, its out-of-domain requests as no intent applies,
    intent prompt, menu table; up to 3,000 items, a third out-of-domain, seed 42). Splits 20/20/60. Readers: Gemma 3,
    OLMo 2, Granite 4.0 (family protocol), Granite 4.2 and Mistral Small 3.2 (batched): 10 pairs. Bars: box +
    minimax W below guessed costs in >= 6 of 10; 3-outcome + minimax below guessed in >= 6 of 10; corner-group
    error the strongest predictor of W in >= 6 of 10.
  - **ME17 deviation (before any Mistral output):** the image's vLLM 0.12 loads the checkpoint only with
    tokenizer_mode mistral, config_format hf, load_format safetensors (the Hugging Face shards) and the vision
    encoder switched off (limit_mm_per_prompt image 0, text-only mode). The model is unchanged; its image path is unused.
  - **ME16 deviation (before the mechanism result was seen):** in the ME1 refits, a subsample whose items are all
    correct (or all wrong) cannot be fitted and is skipped; the count is reported. The random draws are unchanged, so
    earlier pairs (which never hit this case) are unaffected.
  - **ME17 a new model family (GPU).** Mistral Small 3.2 24B Instruct (mistralai/Mistral-Small-3.2-24B-Instruct-2506,
    revision 95a6d26c4bfb886c58daf9d3f7332c857cb27b43, Apache 2.0, BF16 with online FP8; fallback if it does not load
    in the image: allenai/Olmo-3.1-32B-Instruct, disclosed). On the 4 evaluation datasets and AmbiEnt. Bar: box +
    minimax W below guessed costs in >= 4 of 5.
  - **ME18 thinking on vs off (GPU; declared 2026-12-02 before any thinking-off output).** Falsifiable sentence:
    with thinking switched off, box + minimax still has a lower W than guessed costs for the reasoning reader.
    Literature: reasoning models are reported to be overconfident or differently calibrated when thinking (e.g.
    verbalized confidence studies); we found no test of a cost-robust answer/ask/abstain rule with thinking on vs off.
    Setup: Nemotron Nano 9B v2 (pinned 6533e8de), the run-R protocol (docs/REVIEW4_SPEC.md R: same prompt, seeds,
    splits, 4,096-token budget, no grammar, same parser, P(True) with /no_think) with 2 changes only: the system
    prompt of the 8 tries is /no_think instead of /think, and the tail "Think it through, then end your reply with
    only the JSON object" becomes "End your reply with only the JSON object" (the same JSON instruction without the
    request to think). A reply without </think> is parsed as a whole. Datasets: BANKING77-OOS, VitaminC, CLINC150,
    FEVER; 1 model per GPU, both GPUs; outputs in outputs/full/update/Nemotron-Nano-9B-v2-b4096-nothink/.
    The thinking-on side is the existing run R (cached, unchanged).
    Bar ME18a: box + minimax W below guessed costs with thinking off in >= 3 of 4.
    ME18b (no bar, reported): per dataset, gain = W guessed - W box + minimax with thinking on and off, and the
    difference gain(on) - gain(off) with a paired bootstrap interval over test items (1,000 resamples, seed 42), and
    the mean over the 4 datasets. Also reported: accuracy, invalid tries, items with no valid try, generated tokens,
    and the action mix of both rules in both modes.

- **Round 4, robustness fixes (declared 2026-12-05 before any of it ran; Sameer: "Do ALL of these and implement
  these").** The losses that motivate ME20 and the small-label results that motivate ME21 have been seen; this is
  disclosed, and every bar below is fixed now, before the new rule or calibrator is computed. Not rerun, because already
  done: sharper p-values for the certificate (ME15, NOT MET) and box patches transferred from another dataset (ME9a).
  - **ME19 forced final answer for the reasoning reader (GPU).** Falsifiable sentence: when the final label of
    Nemotron Nano 9B v2 is constrained to the label set after free thinking, CLINC150 has under 10% invalid tries and
    box + minimax beats guessed costs with thinking on and off. Literature: constrained decoding after a reasoning
    trace is standard in vLLM (structured outputs); we found no test of its effect on a cost-robust abstention rule.
    Setup: run R / ME18 protocol (prompt, seeds, 4,096-token budget, P(True) with /no_think) with 1 change. Thinking
    on: each of the 8 tries is generated freely as before; the reply is cut at its first "</think>" (a try with none,
    stopped at the budget, is closed with "\n</think>"), and the final answer is then generated under the JSON schema
    of the other readers (label in the label set, confidence 0-100; temperature as the tries, seed + 4 x index + try
    + 200000, at most 64 tokens). Thinking off (/no_think, ME18 tail): the reply itself is generated under the same
    schema. No redraws (a try can only fail if the JSON is cut, counted). Dataset CLINC150, 1 model per GPU: thinking
    on on GPU 0, off on GPU 1. Outputs outputs/full/update/Nemotron-Nano-9B-v2-b4096[-nothink]-forced/clinc150/.
    Bars: ME19a invalid tries < 10% in both modes; ME19b box + minimax W below guessed costs in both modes (2 of 2).
    Reported: accuracy (run R 0.74, R3 0.86, ME18 off 0.40), items with no valid try, truncated tries closed, agreement
    of the forced label with a valid free label, tokens.
  - **ME20 safety switch (CPU).** Rule: on the search split (not used to fit the calibrator, and the rule's cost
    vector is chosen from the posterior, not from its labels) compute the realized W of box + minimax and of guessed
    costs over the same corners and 200 draws, with the known-cost reference on the search items. Use box + minimax
    unless its search W is larger than that of guessed costs (margin 0, fixed now, no tuned threshold); then use
    guessed costs. Pairs: 12 evaluation, 6 additional (HWU64-OOS, Climate-FEVER), 6 untouched (SciFact, MultiNLI),
    10 untouched (ANLI, ROSTD), 4 AmbiEnt, 4 Granite 4.2, 5 Mistral (ME17), 8 Nemotron (thinking on, run R, and off,
    ME18): 55. Bars: ME20a the switched rule's test W exceeds guessed W by more than 0.01 in at most 3 of 55 pairs;
    ME20b its mean W over the 12 evaluation pairs is at most 1.95 (box + minimax 1.930). Reported: losses of box +
    minimax alone, how often the switch picks guessed costs, mean W per group.
  - **ME21 pooled 3-outcome calibrator for few labels (CPU).** Source: the same family's other dataset of the same
    type (BANKING77-OOS <-> CLINC150, VitaminC <-> FEVER, as ME9a), its full calibration split. Pooled fit = the
    3-outcome calibrator (fit_v4) on the source. Target: n local calibration items (20 subsamples, seed 11), local fit
    = fit_v4 on them; mixed outcome probabilities = w local + (1 - w) pooled, w = n / (n + 100) fixed now; n = 0 uses
    the pooled fit alone. Rule: minimax (P.direct) on the target search split; W against the full-split reference.
    Bars: ME21a mixed + minimax mean W below local 3-outcome + minimax at both n = 25 and n = 50 in >= 9 of 12
    evaluation pairs; ME21b pooled alone (n = 0) + minimax below guessed costs in >= 9 of 12 (guessed costs use the
    main posterior, which is fitted on the target's labels; disclosed). A subsample with a single outcome class has
    no local fit and is skipped (count reported). Reported: n = 100, box + minimax at the same subsamples.
  - **ME22 a cap on questions (CPU).** Box + minimax with the 4,002 candidate cost vectors restricted to those whose
    Chow rule on the box-calibrated search split asks no more often than guessed costs do on the search split (Chow
    at the default costs on the main posterior); if none qualifies, the candidate that asks least. Bar: capped rule W
    below guessed costs in >= 9 of 12 evaluation pairs. Reported: ask, abstain and wrong-answer rates per 1,000 test
    requests of guessed, box + minimax and the capped rule.

- **Round 5, 2 calibrators from the literature (declared 2026-12-05 before either ran; Sameer: "Do your
  recommendations as experiments").** Both on the 12 evaluation pairs, cached reader outputs, CPU, the minimax rule
  (P.direct) and W, M as in the main results. Same run also recomputes the correctness-calibrated (v3), 3-outcome and
  box posteriors with minimax as references (should match review3 A7: 2.26, 1.91, 1.93).
  - **ME23 top-label calibration (Gupta and Ramdas, ICLR 2022).** Falsifiable sentence: making the correctness
    probability calibrated per predicted top label, the strongest form of correctness-only calibration, does not make
    the minimax rule work, so W stays well above the 3-outcome calibrator. Method: histogram binning of q0 (P top
    label right, v3 outcome view) on the calibration split, separately for each top label with at least 100
    calibration items (equal-mass bins of 50 items), the other items pooled into 1 binning (bins of 50, at least 1);
    a bin's value is the share of its items with o = 0; the other 3 outcomes are rescaled to keep their v3 ratios and
    sum to 1 - q0 (equal split if v3 gave them 0). Bars: ME23a top-label + minimax W above 3-outcome + minimax in at
    least 9 of 12 pairs; ME23b its mean W at least 0.10 above the 3-outcome + minimax mean. Reported: top-label ECE
    (10 equal-width bins, test) of v3 and of top-label, and W of top-label with guessed costs.
  - **ME24 Venn-Abers intervals with a joint worst case (Vovk and Petej 2014, inductive Venn-Abers).** Falsifiable
    sentence: a rule that is worst-case over both the cost box and Venn-Abers probability intervals of every outcome
    lowers W below the 3-outcome calibrator with minimax. Method: for each outcome k, scores = v3 outcome-view q_k;
    inductive Venn-Abers on the calibration split (isotonic regression with the new item added as 0 and as 1) gives
    [l_k, u_k] for every search and test item; outcome 2 is fixed at [0, 0] without a menu. If sum l > 1, l is scaled
    to sum 1; if sum u < 1, u is scaled to sum 1. Credal cost of an action = max over q with l <= q <= u, sum q = 1,
    of its expected cost (greedy fill from l toward the costliest outcomes). The minimax search (candidates, corners,
    seed 42) is unchanged except that this credal cost replaces the expected cost everywhere, including the test
    decision. Also reported, no bar: the merged Venn-Abers point p_k = u_k / (1 - l_k + u_k), normalized, + minimax.
    Bars: ME24a credal + minimax W below 3-outcome + minimax in at least 8 of 12 pairs; ME24b its mean W below the
    3-outcome + minimax mean; ME24c its M at most the 3-outcome + minimax M + 0.02 in at least 8 of 12. Reported:
    mean interval width, abstain and ask rates.

- **Round 6, 2 new calibration ideas (declared 2026-12-05 before either ran; Sameer: "Do all these as recommended").**
  Motivation, seen and disclosed: 5 calibrators tie (ME23, ME24, A7), and top-label calibration (ME23) fails mainly
  on BANKING77-OOS, where "no label applies" and "another label is right" must be told apart. Literature checked:
  Wang and Tang (arXiv 1205.0406) learn a minimax classifier over several cost matrices (no calibration, no
  abstention); arXiv 2510.23471 makes decisions worst-case over the distributions a calibration guarantee allows,
  at known costs. Neither fits a calibrator to the worst corner of a cost box or adds a null probe to it.
  - **ME25 a null probe (GPU, then CPU).** Falsifiable sentence: 1 extra yes/no question per item, whether any
    label applies, added as a 4th feature of the 3-outcome calibrator, lowers W of minimax. Probe prompt: the
    reader prompt without the null option (null_option=False), then for intent sets "\nDoes any of the listed
    intents fit this request? Answer True or False." and for claim sets "\nDoes the evidence either support or
    refute the claim? Answer True or False."; P(True) scoring as Kadavath (next token, top 20 log-probabilities,
    temperature 0), all splits, same checkpoints as the cached readers (Gemma 3 27B, OLMo 2 32B, Granite 4.0 H
    Small), 1 model per GPU. Feature: probe log odds clipped at +-20 (p_true_log_odds), appended to v4_features;
    fit_v4 unchanged otherwise. Bars: ME25a 3-outcome + probe + minimax W below 3-outcome + minimax in at least 8
    of 12 pairs; ME25b its mean W at most 1.86. Reported: AUROC of the probe for "no label applies" on test, and
    box calibration started from the probe posterior + minimax (no bar).
  - **ME26 a calibrator fitted to the worst corner (CPU).** Falsifiable sentence: fitting the 3-outcome calibrator's
    12 weights to the smoothed worst corner of the realized cost ratio on the calibration split lowers W of minimax.
    Objective on the calibration split: for each corner v, R_v = mean realized cost of the soft Chow action
    (softmin of the expected costs of the 4-outcome view, temperature 0.5 cost units) divided by the same quantity
    for the hard Chow action of the 3-outcome fit; objective = (1/50) log sum_v exp(50 R_v). Start at the
    3-outcome fit, L-BFGS-B with numerical gradients, at most 200 iterations. Bars: ME26a W below 3-outcome +
    minimax in at least 8 of 12; ME26b mean W below the 3-outcome + minimax mean. Reported, no bar: the same fit
    with the probe feature.

- **Round 7 (2026-12-08, declared before any run; Sameer: "Do all these on paper_final2").**
  - **ME27 full-distribution calibration baselines (CPU).** Falsifiable sentence: box calibration with the robust
    rule has a lower W than standard calibrators of the whole label distribution with the same rule. Each calibrator
    is fit on the calibration split by multinomial log loss on the pooled label distribution `pool` (log, clipped at
    1e-6; label y, null = last column), with scipy L-BFGS-B:
    TS temperature, softmax(log p / T), log T in [log 0.05, log 20];
    VS vector scaling, softmax(w * log p + b), start w = 1, b = 0, fixed penalty 0.01 (||w - 1||^2 + ||b||^2);
    DIR Dirichlet calibration with ODIR (Kull et al. 2019), softmax(W log p + b), start W = I, b = 0, penalty
    lambda (sum of squared off-diagonal W / (k (k - 1)) + sum b^2 / k), lambda in {1e-3, 1e-2, 1e-1, 1, 10} chosen
    by 5-fold cross-validated log loss on the calibration split (seed 42), then refit on the whole split, at most 500
    iterations. The outcome view is taken from each calibrated distribution (outcome_view), so m1 and m2 are its own;
    the reference stays Chow at the true costs on v3 (Pair.ref), as for every method. Rules: robust (Pair.direct) and
    guessed (Pair.plugin). These calibrators see the pool only, while box and 3-outcome also use P(True).
    Bars on the 12 evaluation pairs: ME27a box + robust W below DIR + robust in at least 8 of 12; ME27b below VS +
    robust in at least 8 of 12; ME27c below TS + robust in at least 8 of 12. Reported, no bar: means; the same 3
    comparisons for 3-outcome + robust; each calibrator with guessed costs; test log loss; 3-outcome without P(True)
    (odds set to 0) + robust.

## Results (reported, not acted on)

- **ME3 / MT2 (2026-12-01): bar MET, 96 of 96.** On all 24 pairs and 4 methods, the largest expected-cost ratio N/D
  over 10^5 log-uniform interior draws never exceeded the best corner (largest interior excess -0.019, i.e. always
  below). Consistent with Theorem 2 (a numerical check, not a proof).
- **ME3 / MT3 (2026-12-01): bar met only VACUOUSLY.** W <= bound holds in 96 of 96, but the bound is infinite in all
  96: its condition eps(C) * chat < D_min fails everywhere (e.g. BANKING77-OOS Gemma 3: eps 0.60, chat 30,
  D_min 1.31). The Hoelder step (group error in l1 times the largest single cost, 30) is far too loose to say
  anything. The declared form of MT3 is therefore uninformative as stated; it stays reported as such.
- **MT3b (2026-12-01): (a) NOT MET, finite in 72 of 96 (bar 96); (b) NOT MET, median bound/W 2.00 (bar 1.5).**
  Where finite, W <= bound in all cases (96 of 96 overall). Decomposition on the 12 evaluation pairs (mean W, mean
  W_exp, mean dc, mean ec): guessed 2.276, 2.122, 0.196, 0.811; robust 2.260, 1.973, 0.208, 0.811; box+guessed
  2.166, 1.838, 0.287, 0.811; box+robust 1.930, 1.732, 0.218, 0.811. The expected part explains a median 86% to 94%
  of W - 1. The reference's realized cost falls below its expected cost by up to 0.81 cost units somewhere in the
  box (ec is the same for every method, since it belongs to the reference), and this term, not the rule's own
  calibration, is what makes the bound loose. Reported, not acted on.
- **ME2 / MT1 (2026-12-01): bar MET, 0 violations in 990 grid points.** Separation gap (p-only minus full-posterior
  minimax regret, cost units per item): menu table max 1.31, 1.41, 1.62, 2.23, 2.88 at f = 1.25, 1.5, 2, 3, 4, positive
  for p in [0.71, 0.83] at every f; expert table max 2.01, 1.98, 1.87, 2.35, 2.98, positive for p in [0.01, 0.83].
  The interval does NOT widen with f on the menu table (the ask action closes it); only the gap's size grows. The
  theory draft's remark that the interval widens (from the answer/abstain pair alone) was wrong and is corrected.
  Synthetic population (f = 2, 20 seeds x 5,000): worst corner regret per item, true posterior vs correctness-only,
  menu 1.500 vs 1.572 (alpha 0.5), 1.482 vs 1.488 (2), 1.474 vs 1.480 (10); expert 1.957 vs 2.608, 2.362 vs 2.590,
  2.562 vs 2.585. The penalty for correctness-only calibration grows as the split of the rest varies more, as MT1
  predicts.
- **ME1 (2026-12-01): bar MET, 11 of 12.** Within each evaluation pair (all fits at 50, 100, 200 items, half and the
  full split, 5 calibrators plus guessed costs), the corner-group calibration gap on the test split correlates with W
  more strongly than 4-outcome ECE and correctness ECE in 11 of 12 pairs. Spearman rho with W, gap / 4-outcome ECE /
  correctness ECE: from 0.88 / 0.54 / 0.79 (BANKING77-OOS OLMo 2) to 0.41 / 0.21 / 0.20 (CLINC150 OLMo 2); the
  exception is VitaminC Gemma 3 (0.29 / 0.36 / 0.27). Median over pairs about 0.66 / 0.47 / 0.52. The mixed-effects
  model is not yet run.
- **ME4 (2026-12-01): bar NOT MET, 6 of 12** (M2s mean W below box at both 100 and 200 items; bar 9). Mean W of M2s
  minus box over the 12 pairs: -0.142 (25 items, lower in 5 of 12), -0.047 (50, 5), -0.037 (100, 6), -0.066 (200, 9),
  -0.025 (half, 9), +0.003 (400, 4 of 9), +0.009 (full split, 4). On average M2s is lower at every size up to half the
  split, but not consistently across pairs, and it brings nothing at the full split. Observed, not tested: the plain
  3-outcome posterior with the robust rule is often lower still at small sizes (BANKING77-OOS Gemma 3, 100 items:
  3-outcome 1.68, M2s 1.70, box 1.88).
- **ME5 (2026-12-01): (a) MET 12 of 12, (b) MET 12 of 12.** The LP value (minimax over per-item action mixtures of the
  worst corner ratio, on the search split; by MT2 also the minimax over the whole box for expected costs) is at most
  the searched rule's worst corner ratio in all 12 pairs, and Chow's rule at the LP's dual cost vector has a test W
  within 0.01 of the searched rule or lower in all 12. The 4,000-candidate search returned the LP dual itself in 9 of
  12 pairs; the gap between the randomized optimum and the deterministic rule is at most 0.029 (BANKING77-OOS Gemma 3:
  1.493 vs 1.522). The candidate search adds nothing measurable over the LP dual.
- **ME7 / MT6 (2026-12-01): bar MET, 12 of 12** (minimax expected regret nondecreasing in f and within the Lipschitz
  bound for every pair of grid widths). The bound is loose: observed increases use at most 3.6% of it. R*(f) is near
  0 at f = 1.1 and grows roughly linearly beyond f = 1.5 (BANKING77-OOS Gemma 3: 0.008, 0.045, 0.241, 0.646 at
  f = 1.1, 1.25, 1.5, 2; 3.85 at f = 5). Narrowing the box from 2x to 1.25x removes most of the minimax regret, which
  matches the main work's simulation that informative cost ranges do more than any rule.
- **ME8 implementation, declared before running.** Kiyani et al.'s robust rule is used in its closed form (their
  Prop 4.5): for a forecaster calibrated only on a partition into bins, the worst-case belief is the bin mean, so the
  rule is Chow at the guessed costs applied to the per-bin mean outcome vector (10 quantile bins of the top-label
  probability, fitted on the calibration split). With the corner groups as H their Thm 4.1 makes the robust rule the
  plug-in rule, which is box calibration with guessed costs. (a) bar unchanged: our rule (box + robust) has the
  lower W in at least 9 of 12 evaluation pairs against the bins rule. (b) and (c) are replaced by the same comparison
  on the 6 additional and 6 untouched pairs, where the main work found a calibration-test shift, reported without a bar.
- **ME8 (2026-12-01): (a) MET, 11 of 12.** Mean W on the evaluation pairs: box + robust 1.930, Kiyani et al.'s bins rule
  2.173, their corner-group rule (box calibration + guessed costs) 2.166, guessed costs 2.276. On the 6 additional and
  6 untouched pairs: 1.985 vs 2.100 (ours lower in 9 of 12), corner-group rule 2.044. Robustness to the distribution
  alone does not cover uncertainty about the costs.
- **ME6 implementation, declared before running.** Rule family: Chow at the guessed costs with both wrong-answer costs
  multiplied by lambda in {1, 1.25, ..., 10} (37 values), on the box-calibrated posterior. Per-input loss: the largest
  realized cost over the corners divided by chat; monotonized (sup over lambda' >= lambda) as in conformal risk control.
  Splits: the pair's test split is split 50/50 at random into a conformal calibration half and an evaluation half,
  1,000 times. Bar unchanged: at every corner, the mean realized normalized cost on the evaluation half is at most
  alpha + 3 Monte Carlo standard errors in all 12 evaluation pairs, for each alpha in {0.05, 0.10} where the most
  cautious rule meets alpha on the calibration half (otherwise the pair is reported as infeasible at that alpha).
  Baselines reported without a bar: (1) a top-probability threshold (answer if q_0 >= t, else abstain) chosen by the
  same conformal procedure on the same loss, (2) Chow at guessed costs, (3) box + robust. Zhu et al.'s
  action-conditional method and the selective-prediction risk-coverage curve are deferred.
- **ME6 / MT7 (2026-12-01): bar NOT EVALUABLE, 0 of 12 pairs feasible at alpha = 0.05 and at 0.10.** Even the most
  cautious rule's normalized worst-corner cost is about 0.13 (0.13 to 0.17 of chat = 30), so conformal risk control
  is infeasible in all 1,000 splits of every pair and falls back to the most cautious rule (abstain on 82% to 100% of
  inputs). The deeper cause: the loss is not monotone in caution (abstaining also costs), so the monotone envelope
  that MT7 needs equals the loss of the most cautious rule and the procedure cannot trade caution for cost. MT7 is
  valid but uninformative in this setting. For reference, the fixed rules' normalized worst-corner costs are similar
  (guessed 0.07 to 0.17, box + robust 0.07 to 0.17). Reported, not acted on; a non-monotone procedure (Learn then
  Test, Angelopoulos et al. 2021) would be the natural replacement and needs its own declaration.
- **ME6b (2026-12-01): alpha = 0.20 MET, 11 of 11 counted pairs (OLMo 2 CLINC150 infeasible); alpha = 0.15 met in the
  1 pair feasible in at least half the splits (Granite 4.0 CLINC150), infeasible or rarely feasible elsewhere.** The
  evaluation-half violation rate was 0 in every counted pair (bar delta = 0.1 + 3 se), so the Hoeffding plus Bonferroni
  guarantee holds but is conservative. At alpha = 0.20 the certified Chow-family rule abstains on 27% to 98% of inputs
  and asks on 0% to 9%; the threshold family certified at the same alpha abstains less in 10 of 11 pairs (e.g.
  BANKING77-OOS Gemma 3: 54% vs 68%). alpha was chosen after ME6's infeasibility (disclosed). A finite-sample
  guarantee over the whole cost box is therefore achievable, at the price of heavy abstention.
- **ME4b (2026-12-01): MET, 10 of 12** (follow-up on seen pairs, fresh seed 7). Mean W of 3-outcome + robust minus
  box + robust: -0.172 at 100 items (lower in 10 of 12), -0.149 at 200 items (10 of 12). With 100 to 200 labelled
  items, a standard 3-outcome multinomial calibrator is the better choice than box calibration.
- **ME9 stress tests (2026-12-01, no bars).** Mean W over the 12 evaluation pairs (box + robust below guessed in how
  many): baseline 1.930 vs guessed 2.276 (12); box patches calibrated on the other dataset of the same type 2.151 (9);
  10% label noise in calibration 2.054 (9); 20% label noise 2.294, worse than guessed on average (8); asymmetric box
  [k0/1.5, 3 k0] 2.118 vs guessed 2.501 (12); per-input adversary (corner chosen separately for each input)
  mean worst regret 2.948 vs 2.938, no gain (7). The rule protects against one unknown cost vector, not against costs
  chosen per input, and it degrades with noisy or mismatched calibration labels.
- **ME1 model with pair fixed effects (2026-12-01).** 5,832 fits. Alone, within-pair R2: corner-group gap 0.372,
  correctness ECE 0.310, 4-outcome ECE 0.191. Jointly (W per SD, pair-cluster bootstrap 95%): gap +0.85
  [+0.33, +1.18], 4-outcome ECE -0.80 [-1.14, -0.11], correctness ECE +0.25 [+0.08, +0.31]; within R2 0.634. The
  negative joint sign of 4-outcome ECE reflects its collinearity with the gap; the gap is the strongest single predictor.
- **MT3 rate (2026-12-01).** The test corner gap of box calibration shrinks with a median log-log slope of -0.55 against
  the calibration size (3-outcome -0.68, 4-outcome -0.83), consistent with the n^-1/2 rate; the explicit constants are
  vacuous at our sizes (corner term about 3.4 at n = 250).
- **MT4 (2026-12-01): conjecture partly refuted, partly proved.** Proved: calibration on the rule's own action regions
  makes its expected cost the same under every distribution consistent with that calibration, so cost-robust =
  doubly robust for the absolute cost. Refuted as stated: for regret and the ratio, calibration on the plug-in regions
  only gives E[min_a q.c] <= E[min_a f.c], so the posterior-computed regret and ratio are lower bounds on the
  distribution-robust ones, with equality failing in general (theory/math.tex, Theorem 9).
- **ME10 (2026-12-01): all 4 bars MET.** ME10a, AmbiEnt: box + robust below guessed costs in 4 of 4 (mean W 1.823 vs
  1.958; Gemma 3 1.805 vs 1.953, OLMo 2 1.813 vs 1.956, Granite 4.0 1.789 vs 1.960, Granite 4.2 1.886 vs 1.962). The
  robust rule on the correctness-only posterior was worse than guessed costs in all 4 (2.20 to 2.85). ME10b, Granite
  4.2 on the evaluation datasets: 3 of 4 (mean 1.900 vs 2.014; BANKING77-OOS 1.641 vs 1.811, VitaminC 2.223 vs
  2.411, CLINC150 1.395 vs 1.557; FEVER lost, 2.342 vs 2.276); 0 invalid tries. ME10c: the corner-group gap has the
  strongest correlation with W in 6 of 8 (exceptions Gemma 3 on AmbiEnt, 0.808 vs 0.813 for 4-outcome ECE, and Granite
  4.2 on VitaminC, 0.493 vs 0.549). ME10d: more expert review on ambiguous than unambiguous test items in 4 of 4
  (Gemma 3 7.8% vs 7.7%, a negligible difference; OLMo 2 10.4% vs 6.4%; Granite 4.0 11.0% vs 6.6%; Granite 4.2 13.5%
  vs 9.8%). Top-label accuracy on AmbiEnt 0.54 to 0.60 (987 test items, 347 ambiguous). Model setup deviation
  (null compressed-tensors keys) declared before any output.
- **ME11 error bars (2026-12-02, reported).** Paired bootstrap, 1,000 resamples. 12 evaluation pairs: ours - guessed
  -0.346 [-0.398, -0.272] (interval excludes 0 in 7 of 12 single pairs); ours - Kiyani bins -0.243 [-0.298, -0.185]
  (8 of 12); 3-outcome - box -0.020 [-0.072, +0.028] (3 of 12), no detectable difference. AmbiEnt: ours - guessed
  -0.134 [-0.179, -0.037]; Granite 4.2: -0.114 [-0.180, -0.027].
- **ME12 (2026-12-02): NOT MET, and the sign is reversed.** Spearman(split variance, gain) = -0.377, permutation
  p = 0.96 over 20 pairs. Pairs whose 3-outcome posterior varies more in its split at fixed confidence gained less
  from box calibration, not more. The statistic is computed from the 3-outcome posterior, so it may measure that
  model's noise rather than the true split; reported, not acted on.
- **ME13 (2026-12-02): MET, 12 of 12.** Mean realized ratio over 200 true cost vectors after k = 0..5 questions:
  guided 1.101, 1.033, 1.007, 0.994, 0.984, 0.976; random order 1.101, 1.069, 1.050, 1.027, 1.006, 0.990; fixed order
  1.101, 1.071, 1.059, 1.010, 0.998, 0.987. Guided is below random after 2 questions in all 12 pairs. (Ratios below 1
  are possible because the reference runs Chow's rule on the confidence-only posterior.) This applies regret-guided
  elicitation (Boutilier et al. 2006); it is not new as an idea.
- **ME14 (2026-12-02): NOT MET.** 3-outcome then box corrections: mean W 1.982, worse than both 3-outcome (1.911)
  and box (1.930), though below guessed costs in 12 of 12.
- **ME15 (2026-12-02): NOT MET (2 of 11).** Betting p-values chose the same rule as Hoeffding in 9 of 11 pairs and
  abstained less only on FEVER with Gemma 3 and OLMo 2 (51.1% vs 52.5%, 70.9% vs 71.7%); 0 violations everywhere.
  They made OLMo 2 on CLINC150 feasible (infeasible with Hoeffding), at 89.9% abstention. The corner-ratio
  certificate was infeasible in every pair at t = 1.5, 2 and 3. The cost of the certificate is the rule family's
  abstention, not the p-value.
- **ME16 (2026-12-02): all 3 bars MET.** 10 untouched pairs (ANLI, ROSTD x Gemma 3, OLMo 2, Granite 4.0,
  Granite 4.2, Mistral Small 3.2). Box + minimax below guessed costs in 9 of 10 (mean W 1.770 vs 2.215; minimax on the
  confidence-only posterior 1.973); 3-outcome + minimax in 9 of 10 (1.840); corner-group error the strongest predictor
  in 6 of 10 (bar 6). The 1 loss: OLMo 2 on ROSTD (1.569 vs 1.183). On ANLI, guessed costs abstain on 99-100% of inputs
  (as on AmbiEnt), and accuracy is 0.52-0.60. Mistral on ROSTD reaches W 0.72, below 1, because the reference runs
  Chow's rule on the confidence-only posterior. 24 ME1 subsamples skipped (23 Gemma 3 ROSTD, accuracy 0.98; 1 Granite
  4.2 ROSTD), as declared.
- **ME17 (2026-12-02): MET, 4 of 5.** Mistral Small 3.2: box + minimax below guessed on VitaminC, CLINC150, FEVER and
  AmbiEnt, not on BANKING77-OOS (2.297 vs 2.280); mean 1.931 vs 2.131. 3-outcome + minimax won in 5 of 5 (mean 1.840),
  including BANKING77-OOS (1.516). The minimax rule on the confidence-only posterior raised W on average (2.358).

- **ME18 (2026-12-02): MET, 3 of 4.** Nemotron Nano 9B v2, thinking off vs on (run R), 4,096-token budget. W guessed
  vs box + minimax, thinking off: BANKING77-OOS 3.239 vs 2.088, VitaminC 2.634 vs 2.246, FEVER 2.526 vs 2.227 (wins);
  CLINC150 1.181 vs 1.187 (loss by 0.006). Thinking on: 3.356 vs 2.089, 1.829 vs 1.777, 2.397 vs 1.846, 1.321 vs 1.317.
  ME18b: gain on - gain off per dataset (paired bootstrap 95%): BANKING77-OOS +0.116 [-0.127, +0.348], VitaminC -0.336
  [-0.523, -0.138], CLINC150 +0.009 [-0.065, +0.083], FEVER +0.253 [-0.110, +0.599]; mean gain 0.469 on vs 0.458 off,
  difference +0.011 [-0.110, +0.131]: no detectable difference. Thinking raised top-label accuracy on every dataset
  (0.47 to 0.56, 0.64 to 0.79, 0.40 to 0.74, 0.69 to 0.77) at 10 to 21 times the generated tokens. Without thinking,
  guessed costs abstained far more on the 3 expert-style and intent sets (VitaminC 94%, FEVER 86%, CLINC150 75%, against
  57%, 45%, 42%). CLINC150 without thinking is degenerate: 65% of tries invalid (mostly domain names, as with thinking
  on), 842 of 2,001 items with no valid try after redraws, so its comparison mainly reflects missing answers.

- **ME20 safety switch (2026-12-05): (a) NOT MET, 5 of 55 pairs worse than guessed by more than 0.01 (bar <= 3; box +
  minimax alone 8); (b) MET, evaluation mean 1.930 (bar 1.95).** The switch picked guessed costs in 7 of 55 pairs. It
  removed 3 losses (Gemma 3 MultiNLI, OLMo 2 ROSTD, Mistral BANKING77-OOS) but gave up 4 wins (OLMo 2 MultiNLI 2.15 vs
  2.55, Mistral FEVER 2.07 vs 2.41, Nemotron VitaminC, Granite 4.0 MultiNLI) and kept 5 losses whose search W
  favoured box + minimax clearly (HWU64-OOS OLMo 2 and Granite 4.0, Climate-FEVER Gemma 3, SciFact Granite 4.0,
  FEVER Granite 4.2). The search split predicts the test ranking poorly where the losses occur.
- **ME21 pooled 3-outcome calibrator (2026-12-05): (a) NOT MET, 8 of 12; (b) NOT MET, 7 of 12.** Mean W over 12 pairs
  (20 subsamples): n = 25 mixed 2.713, local 2.915, box 2.981; n = 50 mixed 2.545, local 2.346, box 2.365; n = 100
  mixed 2.325, local 2.079, box 2.256; pooled alone (n = 0) 3.048; guessed 2.276. Borrowing from the other dataset
  helps only at 25 labels; from 50 labels the local fit is better. 0 subsamples skipped.
- **ME22 question cap (2026-12-05): MET, 10 of 12.** Mean over the 12 evaluation pairs, per 1,000 test requests:
  guessed W 2.276, 54 questions, 633 abstentions, 49 wrong answers; box + minimax 1.930, 106, 658, 31; capped 2.051,
  23, 708, 37. The cap removes the extra questions and keeps most of the gain, but the rule then abstains more.
- **ME19 forced final answer (2026-12-05): (a) MET in both modes, (b) MET, 2 of 2.** CLINC150, Nemotron Nano 9B v2.
  Thinking on: 0 of 16,008 tries invalid (run R: most first-pass tries invalid, 177 items with none), 0 items with no
  valid try, accuracy 0.692, W guessed 1.763 vs box + minimax 1.441 (run R 1.321 vs 1.317). Thinking off: 57 invalid
  (0.4%; ME18 65%), 0 items with no valid try, accuracy 0.562 (ME18 0.40), W 1.627 vs 1.407 (ME18 1.181 vs 1.187). Only
  6,946 of 16,008 free answers were valid; where they were, the forced label agreed in 98.9%. 18 tries hit the budget
  and were closed. 5.0M tokens with thinking, 0.5M without. Guessed W is higher than in run R because items that had no
  valid answer before (and were abstained on) now get an answer.
- **ME23 top-label calibration (2026-12-05): (a) NOT MET, 7 of 12 (bar 9); (b) MET, mean W 2.145 vs 3-outcome
  1.911 (bar +0.10).** Top-label binning lowered top-label ECE in all 12 pairs (mean 0.070 to 0.037) and moved mean
  W of minimax from 2.260 (v3) to 2.145, still 0.23 above the 3-outcome calibrator; with guessed costs 2.254. The
  gap is mostly on BANKING77-OOS (W 1.76 to 2.36 vs 1.48 to 1.60) and Gemma 3 and OLMo 2 FEVER; on CLINC150 and
  VitaminC top-label ties or beats the 3-outcome calibrator. References reproduced review3 A7 (2.276, 2.260, 1.911,
  1.930). outputs/results/math_me23_me24.csv.
- **ME24 Venn-Abers joint worst case (2026-12-05): (a) NOT MET, 4 of 12; (b) NOT MET, mean W 1.936 vs 1.911; (c)
  NOT MET, 5 of 12.** Merged Venn-Abers point + minimax 1.941. Mean interval width (sum over outcomes) 0.09 to 0.25.
  Intervals neither helped nor hurt much on average: best on OLMo 2 CLINC150 (1.29 vs 1.48), worst on OLMo 2
  VitaminC (2.52 vs 2.29); mean M 1.140 vs 1.120.
- **ME25 null probe (2026-12-05): (a) NOT MET, 6 of 12 (bar 8); (b) NOT MET, mean W 1.926 (bar 1.86; 3-outcome
  1.911).** The probe separates "no label applies" moderately: test AUROC mean 0.741, from 0.61 (Gemma 3 FEVER) to
  0.97 (Gemma 3 CLINC150); weakest on the claim sets (0.61 to 0.72), where the null label is NOT ENOUGH INFO. Box
  calibration started from the probe posterior: mean W 2.000. outputs/results/math_me25_me26.csv; probe outputs in
  outputs/full/math/probe (scripts/null_probe.py, 1 model per GPU).
- **ME26 worst-corner calibrator (2026-12-05): (a) NOT MET, 6 of 12; (b) NOT MET, mean W 1.949 vs 1.911.** The fit
  lowered the calibration-split objective in every pair (e.g. 1.265 to 1.128), but test W did not follow. With the
  probe feature: mean W 1.919. Reported, no bar: both worst-corner fits had the lowest mean M of all methods (1.095,
  1.091 with the probe, against 1.120 for 3-outcome + minimax and 1.100 for guessed costs).

- **ME27 full-distribution baselines (2026-12-08, outputs/results/math_me27.csv): ME27a MET, ME27b NOT MET, ME27c
  NOT MET.** Box + robust W below Dirichlet (ODIR) + robust in 9 of 12 (bar 8), below vector scaling + robust in 7
  of 12 (bar 8), below temperature + robust in 7 of 12 (bar 8). Mean W over 12: guessed 2.276, box + robust 1.930,
  3-outcome + robust 1.911, 3-outcome without P(True) + robust 2.060, temperature + robust 2.132, vector scaling +
  robust 1.951, Dirichlet + robust 2.421; wins against guessed 12, 11, 10, 9, 11, 7. With guessed costs: temperature
  2.191, vector scaling 2.132, Dirichlet 2.594. 3-outcome + robust below Dirichlet in 8, vector scaling in 5,
  temperature in 9 of 12 (no bar). Dirichlet chose lambda 10 (the grid maximum) on CLINC150 and 0.01 to 1 elsewhere,
  and its test log loss was the lowest on CLINC150 and FEVER but the highest on BANKING77-OOS for Gemma 3. Reported,
  not acted on: a full-distribution calibrator with a per-label scale (vector scaling) matches box calibration with the
  robust rule, a single temperature does not, and Dirichlet overfits the 250 to 600 calibration items.

