# Cross-family replication of full-v3 (approved by Sameer 2026-11-12)

Drafted and approved 2026-11-12, after the confirmation run. Sameer chose
these two families over adding Mistral or Nemotron because their sizes match
the Gemma 3 ladder. Question: do the full-v3
findings hold for other open-weight, non-Chinese model families, or are they
specific to Gemma 3?

## 1. Models

Each family runs the whole pipeline: its largest model is the reader and the
largest rule writer, as Gemma-3-27B is now. All are Apache 2.0, ungated and
supported by our vLLM (0.12.0); prompts fit the 4,096-token context (longest
CLINC150 prompt 2,830-2,886 tokens with these tokenizers).

| Slot (Gemma 3) | OLMo 2 (AI2, US) | Granite 4.0 (IBM, US) |
|---|---|---|
| ~1B (1B) | OLMo-2-0425-1B-Instruct | granite-4.0-1b |
| ~4B (4B) | OLMo-2-1124-7B-Instruct (no ~4B release) | granite-4.0-micro (3B) |
| ~27B (27B), reader | OLMo-2-0325-32B-Instruct | granite-4.0-h-small (32B, 9B active MoE) |

- Revisions pinned at download. 32B weights are BF16 on disk (~64 GB each),
  served with vLLM's online FP8, as the Gemma FP8 checkpoints are.
- Not chosen: Llama 3.2 (no ~27B model; gated, and our token lacks access),
  Mistral (no ~1B; Ministral 3 needs transformers v5), Nemotron (no ~1B;
  thinking mode on by default; post-training data provenance), Phi-4-mini
  (no ~1B or ~27B sibling).

## 2. Data and protocol

- The confirmation manifests (`docs/CONFIRMATION_SPEC.md`): calibration,
  search, and the fresh test rows. Sameer agreed to use them (2026-11-12):
  this runs the frozen v3 recipe with a different model, not a variant of
  the method. It is declared here before any run, and nothing is selected
  on the results.
- The v3 recipe unchanged: v1 signals (for the baselines), option-B tries,
  P(True), two-feature logistic, costs with u = 2, k = 2 menu.
  Combination weights and baseline fits are refit per reader on its own
  calibration split, as the recipe prescribes.
- Searches: CLINC150 default costs × 3 writer sizes × 5 seeds; FEVER
  default × largest writer × 5 seeds; 50 rounds, 8 candidates. The u-sweep
  is not repeated.

## 3. Claims (bars unchanged)

C1, C2, C3 existence, C4, C5, C6, C7 and C8 are re-applied per family with
the METHODOLOGY §5 bars. Reported, not claims: a*'s answer rate and
accuracy, the P(True) threshold baseline's cost against a*, and, for each
writer, whether its best rule is a constant action.

A family where a* never answers (as the pilot's 8B Llama reader did) is
reported as such; C4 is then trivial for that family and is flagged.

## 4. Runs and budget

| Step | GPUs | Estimate |
|---|---|---|
| Downloads (~155 GB; 239 GB free, the CLAUDE.md floor is 50 GB) | none | ≈ 1 h |
| Reader, per family (2,001 CLINC150 + 3,000 FEVER rows, all new) | GPU 0 CLINC150, GPU 1 FEVER | ≈ 5-6 h |
| Searches, per family (20) | both | ≈ 1 h |
| Report | CPU | minutes |

About 13-14 h in total, one family after the other. Same headroom checks
and watchdog; one model per GPU. Artifacts go to
`outputs/full/replication/<family>/`.

Code: `configs/model.yaml` `replication_families`; `--family` in
`src/experiments/full_study.py`; `scripts/run_replication.sh <family>`;
`scripts/download_models.py <family>`.
