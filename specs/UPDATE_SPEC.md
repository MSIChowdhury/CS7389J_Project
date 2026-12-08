# Update Experiments Spec (declared 2026-11-20, before any of these results exist)

Sameer asked on 2026-11-20 to implement and run the 4 planned experiments ("Implement ALL of them and run them and
show me") so the paper can be shown as an update. Each experiment answers one weakness named in the evaluation of
2026-11-20. Bars are fixed here and are reported, not acted on (AGENTS.md). The tuned box setting (m, eta) is the one
chosen on the development pairs (`box_calibration_dev.csv`), unchanged. Evaluation as everywhere else: corners + 200
log-uniform draws (seed 42), W = evaluated maximum ratio, M = mean over the draws, reference = Chow's rule on v3 with
the true costs.

## Scope check (AGENTS.md)

1. *Claims:* E1-E4 below, one sentence each. 2. *Literature:* no new technique except E4 (cost elicitation by
   comparison queries is standard in preference elicitation; its use to shrink the cost box of a robust LLM
   abstention rule was not found in the 2026-11-17 search logged in STATUS). 3. *Evidentiary work:* E1 is the only
   test on data never examined; E2 replaces the independent-error asking model; E3 tests a stronger and a reasoning
   reader; E4 tests the narrowing named as future work in the Limitations. 4. Added at Sameer's request.

## Resources (CLAUDE.md budget)

- Readers as before: 1 model per GPU, `gpu_memory_utilization` 0.75 (73 GB of 96 GB, 25% free).
- Llama 3.3 70B FP8 (72.7 GB): tensor parallel over GPUs 0 and 1 (about 37 GB per GPU), utilization 0.75 each;
  `max_num_seqs` 64 (set 2026-11-20 after 8 gave 174 output tokens/s; the KV cache, about 33 GB per GPU, holds
  64 sequences of 1,500 tokens 2 times over, and GPU memory stays capped by the utilization).
- Nemotron Nano 9B v2 (BF16, online FP8, about 10 GB): 1 instance per GPU, utilization 0.75; `max_num_seqs` 64 for
  batched reasoning (the utilization cap, not the batch, sets GPU memory).
- Downloads about 91 GB; 230 GB free before. Host RAM: under 40 GB in total for any stage.

## E1: fresh datasets

- **HWU64-OOS (menu).** HWU64 from the pinned Few-Shot-Intent-Detection commit used for BANKING77-OOS. 16 of the
  64 intents, drawn with seed 42, are held out as "no label applies" (as BANKING77-OOS holds out intents). Few-shot:
  the first train request of each of the 48 kept intents. Calibration and search: 3 train requests per kept intent
  each, and 100 held-out-intent train requests each. Test: the official test split (held-out intents as null).
  Prompts and costs: those of CLINC150. Intents grouped by their domain prefix.
- **Climate-FEVER (expert).** `tdiggelm/climate_fever` at ae61ccb9. Claims labelled DISPUTED are dropped; label
  NOT_ENOUGH_INFO is the null label. Evidence: the 5 evidence sentences with their article titles. Per label, a
  seed-42 shuffle; the first 20% calibration, the next 20% search, the rest test. Prompts and costs: those of FEVER.
- Readers: the 3 family readers (Gemma 3 27B, OLMo 2 32B, Granite 4.0-H-Small), unchanged protocol. 6 new pairs.
- **Claim E1.** Box + robust has a lower W than guessed costs in at least 4 of 6 new pairs, and a lower mean W.

## E2: asking simulated by an LLM

- Simulator: Llama 3.3 70B Instruct (a family that is no reader of the 12 evaluation pairs), temperature 0,
  constrained output.
- Menu user (BANKING77-OOS, CLINC150 fresh): shown the request, what they meant (the gold intent, or "something the
  assistant does not offer") and the menu "Did you mean A or B?" (the 2 most likely non-null labels of v3); answers
  A, B or NEITHER. Expert (VitaminC, FEVER fresh): shown the reader prompt (claim and evidence) and returns 1 label.
- Realized cost of asking: the asking cost plus the cost of what comes back: the right label 0, a wrong label the
  wrong-answer cost (the no-label wrong cost if no label applies), NEITHER the missed cost (the ask-null cost if no
  label applies). A perfect simulator reproduces the cost table exactly (asserted).
- Error rate, measured on the calibration split: menu u = share of right picks among items whose label is listed;
  expert e = share of right labels. Refitted rules use the analytic model of analysis N with that rate; frozen rules
  are fitted for perfect asking. Reference: Chow on v3 refitted with the measured rate, scored on realized costs.
- **Claim E2.** Refitted box + robust has a lower W than refitted guessed costs in at least 4 of 6 expert pairs.
  Menu pairs reported without a bar.

## E3: stronger and reasoning readers

- **Llama 3.3 70B Instruct FP8** (RedHatAI, f50dbad2), standard protocol (8 tries + P(True)), batched, on the 4
  evaluation datasets (BANKING77-OOS, VitaminC, CLINC150 fresh, FEVER fresh).
  **Claim E3.** Box + robust has a lower W than guessed costs in at least 3 of 4 pairs.
- **Nemotron Nano 9B v2** (NVIDIA, 6533e8de), reasoning on for the 8 tries (system "/think", up to 1,024 new
  tokens, the answer JSON parsed after the reasoning; an unparsable or truncated try is invalid as before), reasoning
  off for P(True) (system "/no_think"). Same 4 datasets as time allows, BANKING77-OOS and VitaminC first.
  Exploratory, no bar.

## E4: narrowing the cost range by asking the deployer (new method)

- The deployer knows the true costs and answers k in {0, ..., 5} questions. Question j asks whether cost
  key_j (sorted key order, cycling) lies above the geometric midpoint of its current range; the answer halves that
  range in log scale. After k answers the cost box is the product of the current ranges.
- Rules on the narrowed box: guessed costs at its geometric centre, and the robust rule (LP start and the
  4,000-candidate search, seed 42, spread x[1/4, 4] around the centre) on its corners, both on the box-calibrated
  posterior fitted on the full range. For every evaluation setting, the rule fitted to the box its answers lead to is
  scored at that setting. 12 evaluation pairs, CPU only.
- **Claim E4.** With 3 answers, the mean W of box + robust over the 12 pairs is at most 0.9 times its mean W with 0
  answers.

## Deviation (2026-11-20, before any E1, E2 or E3 result was computed)

The E1 Gemma 3 run stopped on 1 HWU64-OOS item: vLLM 0.12 constrained decoding spliced all 8 samples into a label
outside the set ("email remove"; the known splicing bug, STATUS 2026-11-13). A spliced sample still casts no vote. When
every sample of an item is outside the set, its 8 tries are redrawn as 8 single-sample calls (seed offsets + 100000 + j)
for every update reader; the redrawn items are counted and reported. Earlier pairs are unchanged. If the redrawn tries are still all outside the set (the
grammar itself admitted "email remove" with single samples), the item casts no vote: its pool is the uniform smoothing
term, and it is counted. Before this change such an item stopped the run, so no earlier result can change.

E2 simulator replies (set 2026-11-21 before any E2 result): up to 64 tokens; a reply that does not parse or lies
outside its enum is retried once (temperature 0.8, seed 42); still invalid, it is a non-answer, counted, and scored as
NEITHER for the menu user and as a wrong label for the expert.

Nemotron remote code (2026-11-21, before any Nemotron result): vLLM loads Nemotron Nano 9B v2 only with
`trust_remote_code`. The code it runs is the 244-line config class of the pinned revision 6533e8de (imports `re` and
the transformers config base only). Sameer approved it on 2026-11-21 for that revision only; `src/config.py` rejects
remote code for any other checkpoint or revision. Every other reader keeps it off.

## Outputs

`scripts/update.py` (stages: data, download, reader, reason, simulate, elicit, report) and `scripts/run_update.sh`;
`outputs/results/update_e1.csv`, `update_e2.csv`, `update_e3.csv`, `update_e4.csv`.
