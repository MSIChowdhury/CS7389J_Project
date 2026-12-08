# Confirmation run for full-v3 (Sameer, 2026-11-12)

Declared 2026-11-12, before any confirmation item was read by a model.
Sameer chose **full-v3 as the method** after seeing v1, v2 and v3 on the
original test split, which therefore informed the design. This run is the
untouched evaluation: its numbers are the ones the paper quotes as
confirmatory.

## 1. What is frozen

Everything learned before this run is reused unchanged:

- the v3 posterior (option-B pool, P(True), two-feature logistic), with
  the combination weights fit on the original calibration split;
- every temperature or Platt fit of the baselines (calibration split);
- the 35 rule searches (search split), copied from `outputs/full/full-v3/search`.

The calibration and search rows of the confirmation manifests are
byte-identical to the full-study manifests, and their reader calls are
cache hits. The run aborts before the report if the refit combination
weights or any calibration/search posterior differ from full-v3.

## 2. Fresh test sets (`data/processed/*/confirm_manifest.json`)

- **CLINC150, 901 items:** 5 requests per intent (750) from the official
  train split, excluding the calibration rows, the few-shot prompt
  examples, every pilot and review row, and any text seen elsewhere in
  `data_full.json`; plus the 151 `oos_train` queries that
  `data_oos_plus.json` (same oos-eval revision, sha256 pinned) adds over
  `data_full.json`. The null share is 16.8% (original test 18.2%).
- **FEVER, 1,800 items:** 600 per label from the eligible claims
  (`_fever_eligible`, same rules as the full study) the full-study draw did
  not take.
- Seed 42. No text overlaps any full-study row.

## 3. Claims and bars

C1, C2, C3 existence, C4, C5, C6, C7 and C8 are re-applied with the
METHODOLOGY §5 bars and the v2 costs (u = 2), exactly as in full-v3.

Not run, and stated as such in the write-up:

- **C3 identity:** needs ambiguity grades, which the fresh items lack.
  It failed on the original test (ρ = 0.11).
- **Near-OOS slice:** not a claim; reported from the original test only.
- **Latency:** unchanged from the full-v3 run (0.55 s end to end).

## 4. Stopping rule

This is the last evaluation of the method. No posterior, cost or rule
change is evaluated on the confirmation set. Whatever it shows is
reported, including claims that fail.

## 5. Disclosure

The write-up states that v1, v2 and v3 were run on the original test set
in that order, that v3 was chosen after seeing them, and that the
confirmation set was drawn and run afterwards with everything frozen.

## 6. Runs

| Step | GPUs | Estimate |
|---|---|---|
| v1 signals on fresh test rows (votes, verbal, prompted decisions, no-null, P(True)) | GPU 0 CLINC150, GPU 1 FEVER | ≈ 40 min |
| v3 tries and P(True) on fresh test rows | same lanes | ≈ 20 min |
| Frozen-state check, report | CPU | ≈ 5 min |

Command: `scripts/run_confirm_v3.sh`. Artifacts go to
`outputs/full/confirm/`, results to `outputs/results/confirm/full-v3/`,
figures to `outputs/figures/confirm/full-v3/`.
