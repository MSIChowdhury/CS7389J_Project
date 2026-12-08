# Improvements Spec (declared 2026-11-15, before any of these results exist)

Sameer approved steps 1 to 4 on 2026-11-15 ("do all those, except 5"). This
file fixes every design choice and bar **before** any result below is
computed. Nothing here changes a v3 result; v3 stays the paper's primary,
confirmatory method.

What has been seen so far: an exploratory diagnostic on the **search split
only** (fit on calibration, scored on search; the confirmation test split was
never read) showed that the v3 posterior under-predicts the null probability
on the items Chow's rule answers, and that a 3-outcome calibration lowered
search-split a* cost in 7 of 9 pairs and raised it in 2. That diagnostic
motivated step 1. Its numbers are not evidence for any claim below.

---

## Step 1: decision-relevant calibration (v4)

### 1.1 Scope check (AGENTS.md)

- **Sentence:** calibrating the 3 outcomes that the cost table distinguishes
  (top answer right / no label applies / another label) lowers the realized
  cost of Chow's rule compared with calibrating only "top answer right".
- **Literature:** decision calibration (Zhao, Kim, Sahoo, Ma and Ermon,
  NeurIPS 2021) already requires predicted and true distributions to be
  indistinguishable to the decision maker, and gives a recalibration
  algorithm. v4 is a simple instance of it (multinomial logistic over the
  cost-relevant outcomes). We claim no new method: the contribution is
  testing it on LLM abstention with an ask action, where top-label ECE is the
  common practice. Zhao et al. are cited.
- **Evidentiary work:** it tests the paper's own takeaway ("validate
  calibration by decision cost") and addresses the 3 weak spots: the P(True)
  threshold beating a*, FEVER, and OLMo 2 on PubMedQA.

### 1.2 Method (frozen)

- Features (each clipped at ±20): logit of the pool's probability of the top
  answer a; P(True) log-odds; logit of the pool's null probability.
- Target, 3 classes: 0 = a is correct; 1 = the true label is null and a is
  not null; 2 = anything else.
- Model: multinomial logistic regression, `C=1e6`, fit on the calibration
  split (the same rows v3 uses).
- Posterior: P0 on a (plus P1 if a is the null label); P1 on the null label
  if a is not null; P2 spread over the other non-null labels in the pool's
  proportions (evenly if that mass is 0).
- Everything else as v3: costs (u = 2), menu k = 2, Chow's rule, grid. No new
  OPRO searches.

### 1.3 Test set (confirmation-2)

- **FEVER:** 600 per label from the eligible claims that neither the full
  study nor confirmation-1 drew (same eligibility rules, seed 42).
- **CLINC150:** 5 per intent (750) from train requests unused by every
  earlier manifest, review pool and prompt. **No unused out-of-scope
  requests exist**: every OOS item in CLINC150 and its OOS+ file has been
  used. The 151 OOS items are therefore drawn (seed 42) from the original
  full-study test split. Gemma 3 read those items during v1 to v3
  development (aggregate costs only); OLMo 2 and Granite 4.0 never read them.
  This is stated in the paper.
- **PubMedQA:** no unused labelled items. v4 is scored by 5-fold
  cross-fitting over calibration + search + test (fit on 4 folds, score the
  5th), and reported as **exploratory**, not a claim.
- Calibration and search rows are unchanged, so the v3 and v4 fits are the
  same as before. Confirmation-2 is used once.

### 1.4 Claims (bars fixed now)

Pairs: 3 families × {CLINC150, FEVER} on confirmation-2 = 6 pairs.
Relative reduction = (cost_v3 − cost_v4) / cost_v3, paired bootstrap over
test items (1,000 resamples).

| ID | Claim | Bar |
|---|---|---|
| D1 (primary) | v4 a* is cheaper than v3 a* | relative reduction ≥ 3% with 95% CI excluding 0, in ≥ 4 of 6 pairs |
| D2 | v4 a* is no worse than the P(True) threshold | v4 cost ≤ 1.02 × P(True)-threshold cost, in ≥ 4 of 6 pairs |
| D3 | v4 fixes the null under-prediction | among items a* answers, \|mean predicted p_null − true null rate\| is smaller under v4 than v3, in ≥ 5 of 6 pairs |
| D4 (harm check) | v4 never does real harm | in no pair does v4 raise cost by ≥ 5% with 95% CI excluding 0 |

Reported, not claims: v3 numbers on confirmation-2 (a replication of v3 on
new items), ECE under both, the PubMedQA cross-fit result.

---

## Step 2: cost decomposition (CPU, no new runs)

On the existing confirmation-1 / replication / PubMedQA results, per pair:

- **Rule gap** = C(largest writer, mean over seeds) − C(a*).
- **Posterior gap** = C(a*) − C(hindsight-best grid rule, selected on test
  labels): the cost of acting on the posterior's beliefs instead of the best
  thresholds of the same form.
- Both as a share of C(always) − C(hindsight).

This is METHODOLOGY §6's exact split. Descriptive, no bar. Output:
`outputs/results/cost_decomposition.csv` (a view of T4's gap-split columns).

## Step 3: second annotator for the FEVER NEI check

**Dropped 2026-11-15 (Sameer): Sawgat will not label.** No result was produced; the blind sheet stays in
`outputs/review/` unused. The paper reports the check as 1-annotator, indicative only.

- Sawgat judges the same 50 claims **blind** to Claude's judgements, with
  the same question: does the shown evidence settle the claim (SUPPORTS /
  REFUTES), or not (NOT ENOUGH INFO)?
- Sheet: `outputs/review/fever_nei_second_annotation.csv` (claim, evidence,
  blank judgement column). Agreement is reported as raw agreement and
  Cohen's κ.
- Re-scoring: on the items both annotators judge settled, the gold label is
  replaced by the agreed judgement, and a* and the reader's own decision are
  re-scored on the 50. Reported, not a claim. Until Sawgat returns the sheet,
  the paper reports the single-annotator numbers as now.

## Step 4: cost sweep on all 9 pairs (CPU, no new runs)

Frozen v3 posteriors on the existing test sets, one cost changed at a time:

- CLINC150: the 7 settings in `configs/experiment.yaml`
  `full_study.cost_settings` (ask 0.5 / 2, wrong 5 / 20, missed 1 / 5,
  symmetric), each with u = 2 except symmetric (all costs 1, u = 1, as `full_study.py` already defines it; corrected
  from "u = 0" on 2026-11-15 before any sweep result existed).
- FEVER and PubMedQA: wrong 5 / 20, missed 1 / 5, defer 1 / 4, symmetric.
- Per setting: always-answer, a* (v3), a* uncalibrated (pool), grid
  (search-selected), hindsight. Grid S and the calibration effect.
- Robustness expectations, declared now and reported as counts:
  - **R1:** grid S ≥ 0.85 in every setting and pair where C(always) > C(a*).
  - **R2:** calibration lowers a*'s cost in every CLINC150 and FEVER setting
    and pair.

Output: `outputs/results/cost_sweep_all.csv`; figure F4 extended to all pairs
(F4 already exists in docs/FIGURES.md; this widens its scope, no new figure).

---

## Order and resources

1. Steps 2 and 4: CPU only, minutes.
2. Step 3: sheet exported now; Sawgat's time.
3. Step 1: confirmation-2 manifests (CPU), then reader passes (8 tries +
   P(True) only) for 3 readers on about 2,700 items: GPU 0 and GPU 1 in
   parallel, one model per GPU, with the usual headroom checks and the
   watchdog. Estimated 1 to 2 hours.
