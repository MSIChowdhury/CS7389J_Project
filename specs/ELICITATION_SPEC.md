# Cost Elicitation Spec, E5 (declared 2026-11-24, before any of these results exist)

Sameer asked on 2026-11-24 to test the cost-elicitation methods from the literature discussion ("I want you to test
ALL of these out now and show me what happens"). The presentation feedback named the hand-set costs as the main
weakness. E5 asks: if the deployer supplies information about the costs through one of these methods, how much
lower is the worst case than with the fixed half-to-double box? Bars are fixed here and are reported, not acted on
(AGENTS.md). Nothing here changes the reported E1-E4 results.

## Scope check (AGENTS.md)

1. *Claims:* T, A, P, I, H below, one sentence each. 2. *Literature (search of 2026-11-24, logged in STATUS):*
   threshold elicitation (decision curve analysis, Vickers and Elkin 2006), metric elicitation from pairwise
   classifier comparisons (Hiranandani et al. 2019), minimax-regret query selection (Boutilier et al. 2006), inverse
   decision theory (Swartz et al. 2006), averaging over a cost distribution (Hand 2009, H-measure), LLM-elicited
   priors (AutoElicit, Capstick et al. 2025). None was found applied to an LLM choosing among answer, ask and
   abstain. 3. *Evidentiary work:* it tests whether the main limitation (costs are our choice) can be replaced by a
   protocol. 4. Added at Sameer's request.

## Common setting

- The 12 evaluation pairs, box-calibrated posterior with the chosen (m, eta), evaluation as everywhere: corners +
  200 log-uniform settings (seed 42) of the half-to-double box, W = maximum ratio, M = mean over the 200, reference =
  Chow on v3 at the true costs.
- The simulated deployer knows the true setting x and answers according to the method. For every evaluation setting,
  the rule fitted to what the deployer said at that setting is scored at that setting.
- **Common rule fitter** (so all methods are compared on equal footing): given a scenario set S of cost vectors,
  the rule is Chow at the candidate cost vector with the lowest worst search-split ratio over S (the expected-cost
  ratio of `robust.scaled_expected`, box-calibrated posterior). Candidates: the nominal costs, 999 vectors nominal x
  exp(U(-ln 4, ln 4)) per key (seed 42), and per call the geometric centre of S plus 50 vectors drawn log-uniformly
  in the bounding box of S (seed 42). **Fixed** = this fitter on the 64 or 32 corners of the half-to-double box; it
  is the comparison point of every claim. Nominal Chow on the same posterior is reported too.
- Decisions are invariant to scaling all costs, so the deployer is asked only about ratios to the wrong-answer cost.

## Methods

- **T, threshold (trade-off) questions** (decision curve analysis). Per cost key k other than `wrong`, the deployer
  states a range for r_k = x_k / x_wrong: centre log r_k + e, e ~ N(0, sigma), half-width h in log space (seed
  [42, setting index]). The answer-versus-abstain question "above what confidence should the bot answer rather than
  decline" gives r_missed = 1 - threshold, so h = 0.25 is about plus or minus 8 points around 70%. S = the corners of
  the stated box (`wrong` at nominal). Variants (sigma, h): (0, 0.1), (0.15, 0.3) **main**, (0.3, 0.3), (0.3, 0.6).
  A stated range may miss the truth.
- **C and A, range-halving questions** (E4 and Boutilier et al.). C = E4's fixed cyclic key order. A = minimax-regret
  selection: at each step, the key whose halving gives the lowest worse-of-2-answers fitter value on the search split.
  k = 0 to 5, raw box (all keys including `wrong`), S = corners of the narrowed box.
- **P, pairwise rule comparisons** (metric elicitation). Hypothesis library H: the box corners and 4,000 log-uniform
  vectors of the box (seed 7). A query shows 2 rules' realized costs on the calibration split as outcome counts; the
  deployer prefers the one cheaper at x (linear in x). Each query is the pair, among 300 random candidate pairs
  (seed per step), that splits the still-consistent hypotheses most evenly. k in {3, 5, 8}; noise: none, or each
  answer flipped with probability 0.1. S = the consistent hypotheses with the lowest and highest value of each
  log-ratio plus up to 40 more (seed 42); none consistent: Fixed.
- **I, inverse decision theory from logs.** The deployer's earlier system decided the calibration split with Chow at
  x on v3 (each action replaced at random with probability 0 or 0.1, seed [42, setting]). S = the hypotheses of H
  whose Chow actions on v3 agree with the log at a rate within 0.02 of the best, reduced as in P.
- **H, averaging over costs** (H-measure). The candidate with the lowest mean search-split ratio over the first 500
  of the 4,000 interior hypotheses (for run time), a single rule.
- **L, LLM-proposed ranges** (AutoElicit). Gemma 3 27B on GPU 0 and OLMo 2 32B on GPU 1 (1 model per GPU,
  utilization 0.75) read a plain description of each of the 7 tasks and answer 1 trade-off question per cost key as
  a low and high value, 8 samples at temperature 0.8 (JSON-constrained). Box per model and dataset = the medians of
  the lows and highs. Reported: the boxes, whether the nominal costs lie inside, and W of the fitter on that box
  over the standard settings. There is no ground truth for the true costs, so L is exploratory, without a bar.
- **Human pilot:** not run (needs people and possibly approval). The questions of T are written out for it.

## Claims (12 evaluation pairs, mean W of the method against mean W of Fixed)

- **T.** Main variant: mean W at most 0.9 times Fixed, and lower than Fixed in at least 9 of 12 pairs.
- **A.** Mean W of A at k = 3 at most that of C at k = 3.
- **P.** k = 5 without noise: mean W lower than Fixed, in at least 9 of 12 pairs.
- **I.** Flip rate 0.1: mean W lower than Fixed, in at least 9 of 12 pairs.
- **H.** Mean W of H higher than Fixed (averaging does not protect the worst case).

## Seed check (declared 2026-11-24 after the seed-42 results, before any other seed was run)

The CPU stage is rerun with method seeds 43 and 44 (`--seed S` sets the candidate, noise, query and hypothesis seeds to
S and S - 35; the evaluation settings, splits and posteriors stay fixed). Reported: mean W per method and seed, and
whether each claim's bar holds at each seed. The bars above are unchanged, and seed 42 remains the reported result.

## Outputs

`scripts/elicitation.py` (stages: cpu, llm, report); `outputs/results/elicitation_e5.csv`,
`outputs/results/elicitation_e5_llm.csv`, `elicitation_e5_seed43.csv`, `elicitation_e5_seed44.csv`; LLM replies in `outputs/full/elicitation/`.
