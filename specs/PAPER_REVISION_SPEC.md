# Paper Revision Spec (declared 2026-11-17, before any result)

Sameer approved the paper revision plan on 2026-11-17 ("Do ALL of these (except for anything that goes against
the requirements and stuff o the report)"). Most items are text, table or figure changes that use existing
numbers. Three add computed output, and this file fixes their design (and the one bar) before any of them is run.

## Scope check (AGENTS.md)

1. **S2 (reader seeds on the fresh test):** repeats the existing S1 check on the 6 fresh-test pairs. It tests an
   existing claim (K1r) under reader sampling noise, raised by round-3 Reviewer 3. No new technique or dataset.
2. **Action mix:** descriptive. It reports how often each existing method answers, asks or abstains. No claim, no bar.
3. **Worked example:** descriptive. One CLINC150 fresh-test input traced through the existing pipeline (allowed as
   appendix text by docs/FIGURES.md, "Qualitative example transcripts"). No claim.
4. **Figure 2 swap:** F8 (sorted ratio curves) is replaced by a paired dot plot of W per pair and method. The cap is
   unchanged (one figure replaces another). Justification: the sorted curves sort each method independently, so a
   reader cannot compare methods at the same cost setting; the dot plot shows the ablation ("neither part works
   alone") that the reviewers called the strongest evidence. Approved by Sameer in the message above.

## S2: two more reader runs on the fresh test

Readers Gemma 3 27B, OLMo 2 32B and Granite 4.0 32B on the confirmation-2 (fresh-test) manifests of CLINC150 and
FEVER, with the experiment seed set to 43 and to 44 (the reported runs used 42), same prompts and settings, each
seed in its own cache directory (`outputs/full/confirm2/<family>/seed-<s>/`). The calibration, search and test rows
are all resampled by the reader. Both GPUs, one model per GPU, memory rules of CLAUDE.md. For each of the 12 new
runs: refit the calibrated posterior on its calibration split, then box calibration (m 50, eta 0.5, 200
corrections) and the robust rule (cost search seed 42), and evaluate on its test split as in K1r.

- **S2.** Box + robust has a lower W than guessed costs in at least 9 of the 12 new runs (the S1 rate of 6 of 8).

Report the W of both methods per run next to the seed-42 values.

## Action mix (descriptive)

For the 12 evaluation pairs (seed 42) and each of the 6 Table 3 methods: the share of test items on which the method
answers, asks and abstains at the default costs. For the methods whose rule does not depend on the true costs
(guessed costs, overstated, robust rule, box + guessed, box + robust, 3-outcome + robust), the action is the same at
every cost setting. Also the known-cost answer rate of Chow's rule on the 9 development pairs (from
`outputs/results/full-v3/table3_full_comparison.csv` and the replication equivalents).

## Worked example (descriptive)

Choose, by a fixed rule before looking at the outcome, the first CLINC150 fresh-test item of Gemma 3 (manifest
order) whose action under guessed costs differs from its action under box + robust. Report its request, true label,
top-2 labels, calibrated and box-calibrated outcome vector q, and the action of each method.

## Outputs

`outputs/results/reader_seeds_fresh.csv` (S2), `outputs/results/action_mix.csv`, `outputs/results/worked_example.csv`,
METHODOLOGY §9 schema. Reported to Sameer with the paper changes; results are reported, not acted on.
