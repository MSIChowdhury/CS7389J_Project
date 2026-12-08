# Status — VerbTrust

Updated after every work session. `AGENTS.md` stays stable; all
progress logging lives here instead.

## Current Phase / Last Action / Next Action

- **Update (2026-12-05): round 4 robustness fixes ME19-ME22.** Met: ME19 forced final answer for the reasoning reader
  (CLINC150 invalid tries 0% on, 0.4% off; box + minimax beats guessed in both modes, 1.44 vs 1.76 and 1.41 vs 1.63);
  ME22 question cap (10/12; questions 106 -> 23 per 1,000, W 2.05 vs guessed 2.28, more abstentions); ME20b. Not met:
  ME20a safety switch (5 of 55 losses vs 8; search split is a weak guide), ME21 pooled calibrator (helps only at 25
  labels). Not rerun (already done): ME15 betting p-values, ME9a transfer. Not yet in paper_final.
- **Update (2026-12-05): paper_final updated with round 4.** Forced answer and the 2 failed repairs in Section 7,
  question cap in "Is the Gain Worth It", M15-M21 in the claims table. Cut to keep 8 pages: pilot details of the rule
  search, the split-variance statistic, the audit clause and the overfit detail of small calibration sets. Body,
  Limitations and Ethics end on page 8; 31 pages; 0 overfull, 0 undefined, 30 references.

- **Update (2026-12-02): paper_final revised after a check against finalReport.pdf.** Added the label distribution
  and source of every dataset (appendix table), an Acknowledgments section, and a redrawn Figure 2 with legible labels.
  References cut from 69 to 30 core papers (method foundations, compared baselines, datasets). Body, Acknowledgments,
  Limitations and Ethics all end on page 8.
- **Update (2026-12-05): paper_final clarity revision (faculty-style review, 13 points).** Writing only, no new results.
  Correctness-calibrated posterior named throughout; pooled answer is $\hat{y}$, the answer label $m_1$, the action $a$;
  null label called a task-specific designation; corner, extra costs and a worked cost example defined in 4.1;
  predicted worst ratio $\hat{W}$ (search split, expected costs) separated from observed $W$; reference = Chow with
  known costs and estimated probabilities; intro uses the evaluation maximum 3.00 (3.25 was development); 3 pair
  groups (12 evaluation, 20 of Fig. 2, 16 untouched) defined in Data; softer claims; SQuAD mapping stated in Data and
  Limitations; pointers fixed (Guarantees -> new Appendix app:ltt from math_me6b.csv, expert errors -> sec:fails);
  known-cost L1 relabelled C9 (declared as L1); claims table split into 3 tables; learned calibrator 5 of 7 features
  stated; software versions and SHA check moved to Appendix B. Body still 8 pages, 0 overfull boxes.
- **Update (2026-12-02): paper_final = the final course report.** Follows finalReport.pdf: abstract under 200 words
  (187), sections in the course order, 8 body pages, references and appendix after. Findings first, no research
  questions in the body, pre-registration in 1 sentence with all bars in the appendix. Appendix A has every prompt
  rendered from the code, Appendix B every model, revision and run setting. Team roles follow the proposal (Sameer:
  modeling, Sawgat: costs, baselines, error analysis). No mention of the code repository anywhere.
- **Update (2026-12-02): paper_v2b = paper_v2 + later results, no heavy math.** Built from paper_v2 (tag main-work
  untouched): untouched ANLI/ROSTD (9/10), AmbiEnt, Granite 4.2, Mistral, thinking on/off, the distribution-robust
  baseline and the mechanism result in RQ2/RQ3; new Appendix D "Why Confidence Alone Fails" (plain-language theory,
  2 paper_v3 figures, the 3 misses); claims M1-M14; ANLI/AmbiEnt/ROSTD licences. Body 8 pages (dataset table moved to
  the appendix, several paragraphs tightened). report.pdf and main.pdf build clean.
- **Update (2026-12-02): ME18 thinking on vs off MET (3 of 4).** Nemotron Nano 9B v2 with thinking off: box + minimax
  below guessed on BANKING77-OOS, VitaminC, FEVER; CLINC150 lost by 0.006 (842 items with no valid answer). Gain from the
  method is about the same with thinking on and off (mean 0.469 vs 0.458, difference +0.011 [-0.110, +0.131]). Thinking
  raised accuracy everywhere at 10-21x the tokens. Results in outputs/results/math_me18.csv; not yet in either paper.
- **Update (2026-12-02): round 3 done (ME11-ME17).** Met: ME13 guided elicitation 12/12, ME16 untouched ANLI and
  ROSTD (9/10, 9/10, 6/10), ME17 Mistral Small 3.2 (4/5). Not met (reported): ME12 split variance (rho -0.38),
  ME14 3-outcome then box (1.98), ME15 betting p-values (2/11). ME11 error bars added. Prior art cited (Boutilier et
  al. 2006, Anunrojwong et al. 2024, Gupta and Ramdas). paper_v3 updated: body 8 pages, Ethics, earlier-study
  appendix, per-pair table for the 15 new pairs. Open: human read of proofs; author names; venue.
- **Update (2026-12-01): ME10 run and all 4 bars met** (AmbiEnt 4/4, Granite 4.2 3/4, mechanism 6/8, more review on
  ambiguous items 4/4; see docs/MATH_SPEC.md). paper_v3 has Figure 1 (separation curve), a proofreading pass and an
  ME10 subsection. Open: a human read of the proofs (Sameer, later), author names and venue (later).
- **Current state (2026-12-01, branch math-direction):** all MATH_SPEC experiments run and recorded (ME1-ME9, ME4b,
  ME6b, ME1 fixed effects; MT4 proved for absolute cost, refuted as stated for regret and ratio). First full draft of
  `paper_v3/` (ACL review format, 9 pages with appendix; body about 5 pages): separation, corner theorem, exact
  decomposition, doubly-robust limit, Learn-then-Test certificate, experiments, declared-claims table. Open: ME10 on
  GPU (needs its own spec), a Figure 1, a human read of every proof, named build.
- **Current state (2026-11-23, course update report):** separate report in `update_report/` (8 pages, ACL), written
  to explain every step for a general reader, following the course rubric (intro, data, related work, methodology,
  evaluation with baselines, work plan). New baselines on the 12 evaluation pairs (`update_report_baselines.csv`):
  random action, always answer/ask/abstain, most frequent label. Always abstain is close to Chow's rule at the guessed
  costs (and as cheap as box + robust on VitaminC and FEVER) but has mean W 2.82 against 1.93. Open: affiliations,
  emails and the final report deadline. Revised the same day after a reader review: status paragraph, explicit cost
  tables, nominal-cost naming, reference and metrics defined together, component table (W 2.28/2.26/2.17/1.93, action
  shares), supplementary results in Results (E1 3 of 6 named), cut-off answers section, uncertainty, work plan with
  owners (Sawgat: data and part of the literature; Sameer: the rest), reproducibility appendix. Affiliations filled.
  Open: the final report deadline.
- **Current state (2026-11-21, update experiments):** `docs/UPDATE_SPEC.md` declared (4f76c7e) before any result.
  E1 not met (3 of 6), E2 met (6 of 6), E3 met (3 of 4), E4 met (0.81). Paper presented as an update: abstract and
  conclusion sentences, new Appendix "Update: Further Experiments" with `tab_update`, claims table rows E1-E4,
  limitations updated. Main text still ends on page 8. Reasoning arm run after Sameer approved remote code for the
  pinned Nemotron revision (2026-11-21): exploratory, box + robust beat guessed in 3 of 4, mean W 1.77 vs 2.25;
  CLINC150 57% of tries invalid (183 items with no valid try); review 4 R showed these were NOT truncation (0 tries at a 4,096 limit, same invalid share) but labels outside the set, mostly domain headings.
- **Current state (2026-11-30, review 4 by the course faculty):** all 4 requests run (docs/REVIEW4_SPEC.md).
  F: worst additive regret 1.68 (guessed) vs 1.35 (box + robust) per item on the 12 evaluation pairs, ~325 units per
  1,000 requests; W described as a measured worst case. D1 met (5 of 5 losses classified): HWU64-OOS losses from a
  calibration/test shift in the no-label share (41% vs 24%); Climate-FEVER, SciFact, MultiNLI losses from corrections that
  do not transfer (also seen in 6 of 7 wins), with less room (guessed W 1.81 vs 2.20). S1a met (11 of 12 at f = 3), S1b
  met (cut 0.21 at f = 1.25 vs 0.27 at 2). S2a met (12 of 12 at half the split); 50/100/200 items win 67/64/75% of fits.
  R0 met (0 of 16,008 CLINC150 tries at 4,096 tokens); R1 box + robust beats guessed in 4 of 4, mean 1.76 vs 2.23;
  R2/R2b: invalid CLINC150 tries are labels outside the set (529 of 530 in 100 random items), mostly domain headings.
  R3 (prompt variant asking for an intent name): R3a NOT MET (19.8% invalid, bar < 10%); empty items 177 -> 7, accuracy 0.74 -> 0.86, box + robust W 1.53 vs guessed 1.64. Appendix only; R stays the reported result.
  D component view (tab:comp): Climate-FEVER and MultiNLI losses trace to the robust rule trusting box-calibrated probabilities (worst corner predicted 0.52 / 0.38 too low) and are not losses in worst additive regret; SciFact is rule selection; HWU64-OOS is split shift. Post hoc, untested.
  K (F7 MET, 9 of 12, at the bar): per 1,000 requests box + robust gives 18 fewer wrong answers (48.5 -> 30.5) for 51 more asks and 58 fewer correct answers; untouched: no fewer wrong answers (38.8 -> 41.0).
  paper_v2 benefit framing (Sameer: state what the method buys): abstract (184 words) adds 18 fewer wrong answers per 1,000 for 51 more questions and +0.5% typical cost; intro gains a 'what this buys a deployer' paragraph (insurance framing, 27% smaller worst-case excess, 325 units per 1,000 against a typical 1,850); RQ2 reports F7; RQ3 trade-off adds 58 fewer correct answers, 21 more needless abstentions, no fewer wrong answers on untouched; conclusion opens with the benefit; appendix E gains the decision counts, claims table F7. Overstated-cost hedge and noise-aware fitter sentences moved to the appendix for the page fit.
  2026-12-01, writing only (Sameer: add items 1 and 2 of the acceptance advice): title now "Correctness Calibration Is Not Enough", abstract (199 words) and contribution 1 framed as the finding that correctness-only calibration does not suffice for a worst-case rule; 2 claim-bar asides trimmed from RQ1/RQ2. No number changed; main text still ends on page 8.
  2026-12-01, writing review Phase 1 (corrections): mean vs per-pair wording for the 3 calibrators (box 12/12, 3-outcome 11/12, 4-outcome 10/12 from external_review.csv); 7 robustness checks, not 6; S2 bar points to tab:claims-unknown; audit total 50,400 = 42 pair-expert pairings x 3 x 2 x 200 (factor list corrected, total was right); paper claim IDs made unique: tab:claims-unknown E1-E4 -> A1-A4, open-answer G1/G2 -> T1/T2 (added to the table), review-4 claims added as F1-F6 (D1, S1a, S1b, S2a, R0, R3a). Doc IDs unchanged. Intro simulation preview cut for the page fit.
  2026-12-01, writing review Phases 2-4 (Sameer approved the plan and the abstract with the absolute number): abstract 162 words (problem, approach, main comparison with 325 units per 1,000, 1 limitation); intro adds a 2-sentence gap and a 3-number limits paragraph; setup defines evaluation vs additional experiments, held-out vs fresh-test, follow-up, rerun and refit; RQ1-RQ3 paragraphs lead with the finding; Table 3 header split into (a) primary worst case and (b) typical-cost trade-off, shorter caption; appendix reasoning-reader item rewritten; claim IDs A3, F1-F6 cited where their results appear. No number changed. Paper 27 pages, main text ends on page 8.
  2026-12-01, coherence pass (/ml-paper-writing review): intro gap moved after the measurement, RQ2/RQ3 paragraphs signposted; method overview explains the rule-before-calibrator order; setup defines 'tier'; RQ3 reorders expert condition before the trade-off, audit sentence joins the expert paragraph; 5.4 opens with a bridge. Writing only.
  paper_v2 rewritten as a full paper (named build report.tex, anonymous main.tex), appendix regrouped into 9 sections.
- **Current state (2026-11-19, second review):** reviewer raised to 3/5 (Findings). Spec `docs/REVIEW2_SPEC.md`
  declared (28c7a2e) before the run. Analysis N (`scripts/noisy_ask.py`, `outputs/results/noisy_ask.csv`): the R8
  imperfect-asking result used frozen rules (fitted for perfect asking), so it measured misspecified reliability.
  Refitted with the error rate known, box + robust beats refitted guessed costs in 5 and 6 of 6 expert pairs
  (N1 met). Paper: abstract, Section "Which Rule to Use", limitations and conclusion narrowed; per-pair ablation
  table (`scripts/paper_ablation_table.py`); outside-method implementation details; conditional wording of the
  guarantee; optimality condition of Chow's rule stated for the outcome vector; answer = top non-null label;
  claims table split in 2; expert cost-vector folding fixed; W "over the evaluated cost settings" in captions;
  rule writer compressed; 4-outcome mean W corrected from 1.94 to 1.93 (1.9348, a rounding slip).
  `make review` builds the anonymized `main-review.pdf`; `main.pdf` stays the named course report. Main text
  ends on page 8. Open: author affiliation and email placeholders (need Sameer's values).

- **Current state (2026-11-19):** external ARR-style review (2/5) answered. Spec
  `docs/EXTERNAL_REVIEW_SPEC.md` declared (1325437) before the run; analyses R1-R9 and claims H1-H7 in
  `outputs/results/external_review.csv` (`scripts/external_review.py`, CPU only, cached reader outputs).
  Paper retitled ("Worst-Case Rules Need Calibrated Outcomes"), Finding 3 reframed around calibrating the
  outcome vector, the wrong "corners give all the groups" argument replaced by a counterexample and a
  proposition with explicit assumptions (Appendix "What Box Calibration Guarantees"), new Section "The Gain
  Is Not an Artifact of the Reference", per-pair winners and imperfect asking in "Which Rule to Use",
  reproducibility appendix, Kiyani et al. (ICLR 2026) cited. Kept: ACL preprint format, private code,
  report length (main text ends at the bottom of page 8). Next: Sameer reads the PDF.

- **Current state (2026-11-17):** Box calibration (`docs/BOX_CALIBRATION_SPEC.md`,
  K1-K4) measured on 6 held-out pairs: K1 and K4 met, K2 and K3 not met
  (`outputs/results/box_calibration.csv`; development choice in
  `box_calibration_dev.csv`). New OLMo 2/Granite reader caches for BANKING77-OOS
  and VitaminC in `outputs/full/extension/`. Earlier the same session: U1-U6 and
  V1-V4 (see Findings). Addendum (d2b3280): confirmation-2 replication K1r-K4r
  all met; bootstrap intervals in `box_calibration_ci.csv`. Nothing is
  running. Paper rewritten 2026-11-17 around the unknown-cost premise
  ("Calibrated for Every Cost"), told as the 5 steps from the original
  proposal; revised the same day (docs/PAPER_REVISION_SPEC.md), S2 met (12 of
  12). Trimmed to fit: body (through the Conclusion) ends on page 8. Disk stop line lowered to 10 GB (Sameer, 1d2a896).
- **Next action:** Sameer to review the rewritten paper (`paper/main.pdf`).
- **Current phase (2026-11-11, superseded):** Phase 0 measured and **frozen at
  `phase0-v5`** (run `phase0-b1d46c5d721bacd2`; Sameer agreed to stop
  iterating the pilot). Awaiting Sameer's go/no-go for Phase 1. No Phase 1
  work has started. Summary below; details in Findings and Open Issues.
- **Phase 0 result (v5, Gemma 3; evaluation n=70 per dataset, one seed):**
  C1 met (ECE CLINC150 0.306→0.043, FEVER 0.392→0.011). C8 met (CLINC150
  0.524 [0.33, 0.65], FEVER 0.191 [0.04, 0.33]). C4: 27B matches a* on FEVER
  (gap 0%, S 1.000); on CLINC150 its rule overfits the search split and is
  worse than always-ASK on evaluation, though S = 0.789 [0.64, 0.92] clears
  the 0.75 bar (S is measured against always-answer; report S against
  always-ASK alongside it). 1B and 4B repeat one rule all 10 rounds. C3:
  existence rho 0.57 CLINC150 / 0.30 FEVER; identity 0.17 (below 0.3). Under
  the confirmed costs and this reader, a* never answers (answer rate 0).
  Caveats for the write-up: five protocol versions on the same calibration
  and search rows; v4/v5 share an evaluation split; CLINC150 reader signals
  drift between identical runs (vLLM nondeterminism); AI annotation.
- **Phase 1 (2026-11-11, go from Sameer):** built and running.
  Manifests (`data/processed/*/full_manifest.json`, near-OOS slice), C3
  grades for all 4,500 in-scope test items, reader/search stages
  (`src/experiments/full_study.py`), report (`full_report.py`: C1-C8,
  baselines, near-OOS, cost sweep, T1-T4/T6, F1-F5) and latency stage (T5)
  are committed and tested (65 tests). `scripts/run_full_study.sh` is
  running in container `verbtrust-full` on both GPUs: reader passes, then
  30 rule searches. Artifacts: `outputs/full/full-v1/`.
- **Next action:** when the run ends, run `python -m src.experiments.full_study
  latency` (one GPU), then `report`; commit results, tables and figures;
  update Findings; report the claim results to Sameer and stop.
- **Last action (2026-09-24):** Implemented reviewed-manifest construction,
  local signal caching, tau calibration, entropy decomposition, separate expected
  and realized cost evaluators, bounded JSON OPRO with resumable logs, pilot
  action baselines, bootstrap cost/gap intervals, and result reporting. Downloaded
  all three pinned AWQ checkpoints and 300 review candidates per dataset.
- **Verification:** Passed in the new Docker image: actual RTX 5080 CUDA
  computation, required imports, config validation, and 31 tests. Runtime:
  PyTorch 2.9.0+cu129, vLLM 0.12.0. Engineering-only evidence is saved in
  `outputs/results/scaffold_verification.csv`; it is not a pilot result.
- **Last action (2026-10-29):** Revised the design after proposal feedback,
  before any result: RQ1 (calibrated cost rule vs. the reader deciding itself)
  is primary, RQ2 (rule writer vs. known optimum) is a secondary measurement;
  menu-based ASK and per-dataset action semantics; three reference points and
  share-of-improvement C4; new primary claim C8; prompted-decision baseline;
  near-domain OOS stress test; reduced FEVER scope; specified prompt/sampling
  settings. Updated `docs/METHODOLOGY.md`, `docs/FIGURES.md`; drafted revised
  proposal text in `docs/PROPOSAL_REVISION.md`. Docs only — no code or config
  changed yet.
- **Last action (2026-10-29, later):** The course ruled out Chinese-origin
  open-weight models. Replaced every Qwen model with Meta Llama (RedHatAI FP8):
  reader Llama-3.1-8B; rule writers Llama-3.2-1B, Llama-3.2-3B, Llama-3.1-8B.
  Config, loader, validation, docs updated; tests and config check pass. The
  Qwen FP8 smoke tests never ran (cancelled before the GPU freed).
- **Last action (2026-10-30):** Smoke-tested all three Llama FP8 checkpoints
  on the RTX 5080 (GPU otherwise idle): each passed both a plain JSON check and
  the actual decision-rule JSON schema (`outputs/results/smoke_Llama-*.csv`).
  Llama-3.1-8B at 0.75 utilization: 8.49 GiB weights, 2.16 GiB KV cache
  (17,648 tokens), no OOM. Environment checks (CUDA op, imports, config, 31
  tests) pass. Engineering only; timings mix first-run compilation with
  cached runs and are not compute estimates.
- **Last action (2026-10-30, later):** Rewrote `docs/ANNOTATION_RUBRIC.md` for
  graded ambiguity (0 clear / 1 two plausible / 2 unclear), confusable-label
  sets, and blind double labeling of 100 CLINC150 items with linearly weighted
  kappa. Candidate CSVs (all still unannotated) gained `ambiguity_grade` and
  `confusable_labels` in place of `alternative_label`; manifest validation
  enforces grade/stratum/set consistency. Generated
  `outputs/review/clinc150_second_annotation.csv`. C3 identity now correlates
  with the grade on in-scope items only, as §5 specifies. Deleted the Qwen
  weights from the Docker `hf-cache` (~20 GB) and the three Qwen smoke CSVs
  (user-approved; still in git history). 39 tests pass.
- **Last action (2026-11-10):** Made the repo cloneable onto another PC.
  Committed the raw CLINC150/FEVER files (6.8 MB), added `.gitattributes`
  (`data/raw/** -text`), and wrote a step-by-step fresh-machine runbook in
  `README.md` that stops at the pilot and Phase 1+ gates. Deleted the 24.5 GB
  `verbtrust_FULL.zip` (Docker image + hf-cache export; user-reported not working).
  Not yet tested on a clean machine; no code, config, or result changed.
- **Last action (2026-11-10, evidence):** Attached label-blind FEVER evidence
  (Nie et al. 2019 NLI-FEVER dev, pinned HF mirror) to the 300 FEVER
  candidates via `scripts/attach_fever_evidence.py`: 264 filled, 36 excluded
  for empty evidence (26 NEI, 7 SUPPORTS, 3 REFUTES). Pool left: 74 NEI,
  190 SUPPORTS/REFUTES.
- **Next action (plan agreed with Sameer 2026-11-10):**
  1. *Done (2026-11-10):* `phase0-v2` protocol, configs and code.
  2. *Agent:* label all 300 CLINC150 and the 264 evidence-bearing FEVER
     candidates under the rubric (AI annotation, disclosed in the report);
     hand-check ~50 NEI items for whether evidence settles them.
  3. *Agent:* build manifests, then run the pilot on both GPUs.
  4. *Agent:* report the measured numbers to Sameer and stop (Phase 1 gate).
  No real pilot examples have been sent through a model yet; no pre-declared
  claim result is available.

## Waiting On People (2026-11-10)

**Sameer**
1. Paste `docs/PROPOSAL_REVISION.md` text into the LaTeX source; add the Gemma
   Terms of Use notice and the AI-annotation disclosure to the report (the
   models are now Gemma 3, not Llama).
2. Give the final Phase 1 go (all gate items filled 2026-11-11).

**Sawgat:** nothing pending (rubric signed off, costs confirmed 2026-11-10).

## Phase Checklist

- [x] Phase 0: Pilot (Q1 calibration + Q2 rule discovery + Q3
      cross-task, both datasets, `docs/METHODOLOGY.md` §2-3)
- [x] Phase 0 gate: proposal written using pilot numbers, submitted,
      human confirms proceed
- [x] Phase 1: full study run (full-v1; Gemma 3 1B/4B/27B rule writers, both datasets); claims reported, awaiting Sameer
- [ ] Phase 2: Rule-proposer size control
- [ ] Phase 2: Task-type control (FEVER)
- [ ] Phase 2: Cost-asymmetry control
- [x] Phase 3: Deployment latency (§8, T5): votes ≈ 0.26 s + 0.003 s·N; end to end 0.80 s (N=1) → 0.84 s (N=8)
- [ ] Phase 3: Figure/table catalog complete (see tracker below)
- [ ] Phase 4: Write-up

## Environment Checklist

- [x] `docker compose build` succeeds
- [x] `torch.cuda.is_available()` returns True and actual CUDA computation passes
- [x] `vllm`, `transformers`, `scipy`, `sklearn` importable
- [x] `python scripts/validate_config.py` passes (scaffold validity, not pilot readiness)
- [x] `pytest tests/ -q` passes — 31 tests, including a synthetic end-to-end pipeline
- [x] (superseded) Qwen3-8B/0.6B/1.7B AWQ passed structured-output smoke tests (2026-09-24)
- [x] (superseded, never run) Qwen3 FP8 smoke tests — Qwen no longer permitted
- [x] Llama-3.1-8B FP8 generates structured output locally within VRAM budget (2026-10-30)
- [x] Llama-3.2-1B FP8 generates structured output locally (2026-10-30)
- [x] Llama-3.2-1B/3B/3.1-8B FP8 generate valid output under the actual decision-rule JSON schema (2026-10-30)
- [ ] Fresh-clone setup (README runbook steps 1-5) verified on a second PC
- [x] New PC (2x RTX PRO 6000 Blackwell, 2026-11-10): NVIDIA Container Toolkit
      1.20.2 installed, `docker run --gpus all` sees both GPUs, image rebuilt,
      `verify_environment.sh` passes (39 tests)
- [x] New PC: pinned models downloaded (8B 8.5 GB, 3B 4.2 GB, 1B 1.9 GB)
- [x] New PC: vLLM structured generation passes on both GPUs at once
      (3B on GPU 0, 8B on GPU 1, ~118 s init each with a cold kernel cache;
      8B has 61 GiB KV cache at 0.75 utilization). Not recorded as
      `smoke_*.csv`: those files hold the RTX 5080 evidence and are write-once.

## Figure/Table Completion Tracker

Mirrors `docs/FIGURES.md`. **full-v1 (2026-11-11): F1-F5 (pdf+png) and T1-T6 generated** (`outputs/figures`, `outputs/results/table*.csv`); not yet reviewed for the write-up.
(F1-F5, T1-T6 — see that file for the full definitions.)

## Findings

One row per pre-declared claim from `docs/METHODOLOGY.md` §5. **Never
edit the Threshold column after a result comes in** — if a threshold
turns out to be wrong in hindsight, that's a note in Open Issues, not a
silent edit here.

| Claim | Threshold | Measured Value | Confirmed? |
|---|---|---|---|
| C1 (calibration) | ECE drops ≥50% relative, both datasets | Pilot: CLINC150 0.304→0.093 (−69%), FEVER 0.440→0.024 (−95%), n=70 each. **v4 (Gemma-3-27B, unseen eval):** CLINC150 0.287→0.073 (−75%), FEVER 0.392→0.011 (−97%)<br>**Full study (full-v1, n=5,500 CLINC150 / 1,800 FEVER test):** CLINC150 0.302→0.072 (−76% [71, 80]); FEVER 0.253→0.032 (−87% [81, 95]) | **Met** |
| C2 (fusion beats single signal) | AUROC +0.03 vs. both, p<0.05 FDR | **Full study (full-v1, n=5,500 CLINC150 / 1,800 FEVER test):** fusion is *worse*: AUROC CLINC150 full 0.666 vs verbalized-only 0.873 (−0.207), vs SC-only 0.668; FEVER 0.519 vs verbalized-only 0.629, = SC-only (FEVER stated confidence is 100 on 67%, 95 on 23% of items) | **Not met** |
| C3 (entropy decomposition) | \|rho\|≥0.3 both terms | Pilot (no CI): existence rho 0.30 CLINC150, 0.17 FEVER; identity rho −0.32 CLINC150 (n=47, **negative sign**). **v4:** existence 0.67 CLINC150, 0.30 FEVER; identity 0.16 CLINC150<br>**Full study (full-v1, n=5,500 CLINC150 / 1,800 FEVER test):** existence rho 0.62 [0.59, 0.64] CLINC150, 0.44 [0.40, 0.49] FEVER; identity 0.05 [0.02, 0.08] CLINC150 | Existence met; identity **not met** |
| C4 (share of achievable improvement) | S ≥ 0.85 full study / ≥ 0.75 pilot (redefined 2026-10-29, pre-result; was gap-to-Chow ≤15% / ≤25%) | Pilot, 8B, CLINC150: S = 0.949 [0.926, 0.976]; FEVER 0.981. **The selected rule is the constant "always ASK" seed** (5 of 6 searches never beat it). **v4:** S = 0.920 [0.90, 0.94] CLINC150, 0.967 [0.93, 1.01] FEVER, but all 6 searches return the always-ASK seed; gap to a* 26% on both. **v5 (feature quantiles in prompt):** 27B FEVER finds a*'s cost (gap 0.0%, S 1.000); 27B CLINC150 S = 0.789 [0.64, 0.92], gap 34%, worse than always-ASK on evaluation; 1B and 4B stay on the seed<br>**Full study (full-v1, n=5,500 CLINC150 / 1,800 FEVER test):** 27B S = 0.927 CLINC150, 0.933 FEVER (all 5 seeds identical). a* answer rate 0 on both; rules ≈ always-ASK (CLINC150 search cost 2.088 vs a* test 1.762); 1B/4B reach the same S | Numerically met; see Open Issues |
| C5 (cost-sensitivity matters) | ≥15% relative cost reduction | **Full study (full-v1, n=5,500 CLINC150 / 1,800 FEVER test):** asymmetric vs symmetric-optimal a* under default costs: 0.521 [0.511, 0.530] | **Met** |
| C6 (rule-proposer capacity) | S(8B) − S(1B) ≥ 5pp, 5 seeds, CI of difference excludes 0 (revised 2026-10-29, pre-result). Models now 27B vs 1B, threshold unchanged (confirmed 2026-11-11; see Decisions Log) | **Full study (full-v1, n=5,500 CLINC150 / 1,800 FEVER test):** S(27B) − S(1B) = 0.001 (all seeds converge to near-identical rules) | **Not met** |
| C7 (cross-task generalization) | C1+C2 hold on both datasets | **Full study (full-v1, n=5,500 CLINC150 / 1,800 FEVER test):** C1 holds on both, C2 fails on both | **Not met** |
| C8 (primary: cost rule beats reader's own decision) | ≥15% relative cost reduction vs. prompted-with-costs baseline, CI excludes 0 (added and confirmed by user 2026-10-29, pre-result) | Pilot: CLINC150 0.199 [0.084, 0.310]; FEVER 0.403 [0.158, 0.561]. **v4:** CLINC150 0.505 [0.29, 0.64]; FEVER 0.191 [0.04, 0.33]<br>**Full study (full-v1, n=5,500 CLINC150 / 1,800 FEVER test):** CLINC150 0.450 [0.430, 0.470]; FEVER 0.112 [0.074, 0.147] | CLINC150 met; FEVER **not met** |
| R1 (improvements step 4: grid S ≥ 0.85 in every cost setting, all 9 pairs) | every setting where always > a* | 64 of 69 settings; misses: 2 equal-cost settings, 3 Granite 4.0 PubMedQA settings (outputs/results/cost_sweep_all.csv) | **Not met** |
| R2 (calibration lowers a* cost in every CLINC150/FEVER setting) | every setting | 45 of 48, by 8–284%; the 3 exceptions are equal-cost settings, change < 2% | **Not met** |
| D1 (v4 ≥ 3% cheaper than v3, CI > 0, confirmation-2) | ≥ 4 of 6 pairs | 1 of 6 (Gemma FEVER +5.1% [0.5, 9.5]); others +2.1, +0.1, −0.3, +2.1, +2.1%, CIs include 0 (outputs/results/confirm2_v4.csv) | **Not met** |
| D2 (v4 ≤ 1.02 × P(True)-threshold cost) | ≥ 4 of 6 | 5 of 6 (miss: OLMo CLINC150 2.506 vs 2.413) | **Met** |
| D3 (smaller null error among answered items) | ≥ 5 of 6 | 4 of 6 (worse: OLMo CLINC150 0.0005→0.0020, Granite FEVER 0.041→0.052) | **Not met** |
| D4 (no pair ≥ 5% worse with CI < 0) | none | none | **Met** |
| G1 (DCE ranks calibrators by cost better than ECE) | mean Spearman difference ≥ 0.20, CI > 0 | 0.056 [−0.080, 0.206]; mean ρ DCE 0.49, ECE 0.44, 72 groups (outputs/results/decision_regret.csv) | **Not met** |
| G2 (DCE flags OLMo 2 PubMedQA harm) | DCE(v3) > DCE(raw) | 1.074 vs 1.492 | **Not met** |
| G3 (search-split DCE picks a calibrator within 3% of best) | ≥ 7 of 9 and more than ECE | 5 of 9; ECE also 5 | **Not met** |
| E1 (v3 + Chow within 5% of cheapest external baseline) | ≥ 6 of 9 | 7 of 9 (outputs/results/external_baselines.csv) | **Met** |
| E2 (learned calibrator ≥ 5% cheaper than v3) | ≤ 3 of 9 | 1 of 9 | **Met** |
| E3 (conformal menu ≥ 5% dearer than v3) | ≥ 6 of 9 | 8 of 9 | **Met** |
| I1 (3 calls within 5% of 9 calls) | ≥ 7 of 9 | 7 of 9 (outputs/results/calls_per_input.csv) | **Met** |
| I2 (1 try + P(True) cheaper than 8 tries alone) | ≥ 6 of 9 | 2 of 9 | **Not met** |
| X1a (raw-signal writer S ≥ 0.85) | ≥ 6 of 9 | 9 of 9; S 0.86–1.36 (outputs/results/extension_raw_signal_search.csv) | **Met** |
| X1b (same, 4 pairs where constant S < 0.85) | ≥ 3 of 4 | 4 of 4 (0.86–0.99) | **Met** |
| X2a (writer S ≥ 0.85 at informative costs) | ≥ 4 of 5 pairs with a setting | 5 of 5 (0.91–1.19); 4 pairs had no setting (extension_informative_costs.csv) | **Met** |
| X2b (writer S − constant S ≥ 0.30) | ≥ 4 of 5 | 5 of 5 (constant S −0.06 to 0.15) | **Met** |
| X3 (tuned P(True) threshold ≥ 5% cheaper than v3 + Chow) | ≤ 3 of 9 | 2 of 9 (Gemma FEVER, OLMo PubMedQA) (extension_ptrue_threshold.csv) | **Met** |
| X4a (domain shift: cost pick within 3% of best) | ≥ 21 of 30 and more than ECE | 16 of 30; ECE 11 (extension_domain_shift.csv) | **Not met** |
| X4b (v3 source fit keeps ≥ 90% of saving) | ≥ 21 of 30 | 30 of 30 (0.97–1.01) | **Met** |
| X5a (misstated cost ×0.5/×2 within 5% of a*) | ≥ 77 of 96 cells | 72 of 96; worst 1.10–1.54 (extension_cost_misspecification.csv) | **Not met** |
| X5b (random misstatement mean within 5%) | ≥ 7 of 9 | 3 of 9 (means 1.01–1.18) | **Not met** |
| X6 (transferred rule S ≥ 0.8 × own S) | ≥ 12 of 18 | 17 of 18 (extension_rule_transfer.csv) | **Met** |
| X7a (calibration lowers cost at every Gemma size, CLINC150/FEVER) | all 8 | 8 of 8 (extension_reader_size.csv) | **Met** |
| X7b (1B benefit > 27B benefit) | ≥ 2 of 3 | 3 of 3 (not monotonic: 4B FEVER largest) | **Met** |
| X8a/b/c (Banking77-OOS: ECE halves; a* ≤ 0.85 always; writer S ≥ 0.85) | each | ECE 0.375→0.078; a* 1.84 vs 7.24; S 0.955 (extension_new_datasets.csv) | **Met** |
| X9a/b/c (VitaminC: same) | each | ECE 0.237→0.049; a* 1.77 vs 6.76; S 0.997 | **Met** |

### Unknown costs U1-U6 (2026-11-16, docs/ROBUST_COSTS_SPEC.md)

| Claim | Bar | Result | Met |
|---|---|---|---|
| U1 robust Chow beats plug-in Chow on worst case | 7 of 9 and mean excess cut >= 0.25 | 5 of 9; mean cut -0.197 | no |
| U2 robust costs little on average | 7 of 9 within +0.01 | 2 of 9 | no |
| U3 writer reaches the robust optimum (S_W >= 0.85) | 6 of 9 | 7 of 9 | yes |
| U4 constant rule falls short (S_W < 0.85) | 4 of 9 | 5 of 9 | yes |
| U5 decision-refit v3 does not help (within 0.01) | 7 of 9 | 4 of 9 | no |
| U6 decision share of prompted excess >= 0.5 | 6 of 9 | 5 of 9 | no |

Addendum V1-V4 (direct cost search, declared 9ab452f before any V result):

| Claim | Bar | Result | Met |
|---|---|---|---|
| V1 direct Chow beats plug-in on worst case | 7 of 9 and mean cut >= 0.25 | 6 of 9; mean cut 0.115 | no |
| V2 direct costs little on average | 7 of 9 within +0.01 | 3 of 9 | no |
| V3 writer S against direct >= 0.85 | 6 of 9 | 7 of 9 | yes |
| V4 constant S against direct < 0.85 | 4 of 9 | 5 of 9 | yes |

The direct search fixes the search-split gap on FEVER (2.34-2.50 vs LP
2.23-2.32, was 3.7-4.2). What remains is search-to-test transfer: robustness
computed from the posterior's expected costs at the box corners does not hold
on realized test costs on FEVER (direct worse than plug-in in 2 of 3 FEVER
pairs; better in 5 of 6 CLINC150/PubMedQA pairs). Correction to the U
diagnosis below: the cause is a degenerate dual (289 of 600 near-ties on Gemma
FEVER), not mixed actions (2 fractional items).

Diagnosis (not a bar change): on all three FEVER pairs, Chow at the LP's dual
cost vector does not attain the LP value on the search split (about 4.1 vs
2.3; CLINC150/PubMedQA match within 0.1). The minimax solution there needs
mixed actions, so "robust = deterministic Chow at c_lambda" fails on FEVER;
this drives U1/U2 failures and inflates U3/U4 on FEVER (S_W > 1). Excluding
FEVER would be post hoc. U6 fails on FEVER because Chow on the raw pool is
worse than the prompted reader there (raw pool badly calibrated).

### Box calibration K1-K4 (2026-11-17, held-out, docs/BOX_CALIBRATION_SPEC.md)

| Claim | Bar | Result | Met |
|---|---|---|---|
| K1 robust rule on box-calibrated posterior beats plug-in v3 on worst case | 5 of 6 and mean cut >= 0.25 | 6 of 6; mean cut 0.265 | yes |
| K2 box calibration adds >= 0.05 over the robust rule on v3 | 4 of 6 | 3 of 6 (all BANKING77; none VitaminC) | no |
| K3 average price <= +0.02 | 4 of 6 | 3 of 6 (BANKING77 below 1.0; VitaminC +0.13 to +0.15) | no |
| K4 box DCE lower than v3 | 5 of 6 | 6 of 6 | yes |

Reported without bar: v4 + robust rule has the lowest worst case on all three
BANKING77 pairs (1.48-1.60 vs box 1.78-1.80). M below 1.0 on BANKING77 means
the reference (Chow on v3 at the true costs) is beatable there, because v3 is
badly calibrated on BANKING77 (box DCE 1.7-1.9).

### Box calibration replication K1r-K4r and intervals (2026-11-17)

Confirmation-2 (CLINC150, FEVER x 3 families; new test items, calibration and
search rows shared with development): K1r 6 of 6, mean cut 0.277 (met); K2r
4 of 6 (met); K3r 4 of 6 (met); K4r 6 of 6 (met).
95% bootstrap intervals of W_plugin - W_box exclude 0 in 5 of 6 held-out pairs
(not Gemma VitaminC) and 2 of 6 confirmation-2 pairs (Gemma and Granite FEVER;
the other 4 have lower ends -0.02 to -0.11). Average price on held-out
VitaminC is significant (+0.05 to +0.19); on BANKING77 the box rule is cheaper
on average (intervals below 0).

### Review analyses A1-A6, Z1-Z2 (2026-11-17, docs/REVIEW_ANALYSES_SPEC.md)

12 evaluation pairs (held out + fresh test). Z1 (narrow x1.5) MET: box + robust W < guessed in 11 of 12,
mean cut 0.271 (bars 9, 0.15). Z2 (wide x4) MET: 11 of 12, mean cut 0.277 (bars 10, 0.25); guessed-cost W
averages 8.07 in the wide range (box + robust 6.11, 3-outcome + robust 5.83).
Report only: A1 worst-10% average, mean over pairs: guessed 1.80, robust v3 1.87, box + guessed 1.71,
box + robust 1.63, 3-outcome + robust 1.63; box + robust lower than guessed in 9 of 12, interval above 0 in
5 of 12 and below 0 for Gemma 3 VitaminC. A2 best-of-5 reference: lowest mean W for box + guessed costs (1.39),
then guessed (1.47), box + robust (1.59), 3-outcome + robust (1.62), robust v3 (1.77). A3 50 refits on
resampled calibration and search rows: box + robust lower W than guessed in 78% of draws on average
(44% Gemma 3 VitaminC to 100% Gemma 3 CLINC150), median lower in 11 of 12. A5 search seeds: W range at most
0.044. A6 cap 400: unchanged in 10 of 12; on OLMo 2 and Granite 4.0 BANKING77-OOS, more corrections raised W
(1.80 to 2.04 and 2.00).

### Fresh-test reader seeds S2 (2026-11-17, docs/PAPER_REVISION_SPEC.md)

S2 MET: box + robust W < guessed W in 12 of 12 new reader runs (bar 9), seeds 43 and 44 on the 6
fresh-test pairs (`outputs/results/reader_seeds_fresh.csv`, caches `outputs/full/confirm2/*/seed-4*`).
Guessed vs box + robust W ranges: CLINC150 1.52-1.78 vs 1.32-1.45, FEVER 2.45-3.11 vs 2.13-2.28; close to
the seed-42 values. Run time about 3.5 h on 2 GPUs (paused once for disk, resumed from cache).
Descriptive: `action_mix.csv`, `worked_example.csv` (paper appendices).

### External review H1-H7 (2026-11-19, docs/EXTERNAL_REVIEW_SPEC.md)

Declared as E1-E7, renamed H1-H7 (labels only; the paper's E1-E3 were taken). Mean W over the 12 pairs:
guessed 2.28, robust 2.26, box + guessed 2.17, box + robust 1.93, 3-outcome + robust 1.91, 4-outcome (mn)
+ robust 1.94, bins + robust 2.18, random-interior + robust 2.00, candidate groups + robust 2.57.
- H1 MET (12/12): box lowers the interior cost gap (0.43 -> 0.15; v4 0.12, mn 0.11).
- H2 NOT MET (2/12): patching all 4,002 candidate groups overfits (W 2.57; estimated corner W 1.65 vs realized 2.57).
- H3 MET (9/12): corner groups beat confidence-bin patching.
- H4 NOT MET (3/12): mn differs from box by > 0.05 in 9 pairs, both directions; equal on average.
- H5 NOT MET (5/12): box after mn does not help.
- H6 NOT MET (7/12): 3-outcome with guessed costs 2.10.
- H7 MET (12/12): dense + local-search W changes mean W by at most 0.011.
Report-only: own-posterior reference box + robust 1.92 vs 2.28; common reference 1.95 vs 2.31; worst additive
regret 1.35 vs 1.68 per item; imperfect expert (5%, 10% wrong): box + robust beats guessed in 1 of 6 expert
pairs (box + guessed in 5); imperfect menu user: box + robust best (1.70, 1.78), 6 of 6.

### Outside methods under unknown costs J1-J3 (2026-11-19, docs/OUTSIDE_UNKNOWN_SPEC.md)

All met. Mean W: box + robust 1.93; conformal abstention tuned for the worst case 2.18 (M 1.09 vs 1.10 for
box + robust; wins 3 of 12: OLMo 2 and Granite BANKING77-OOS, OLMo 2 CLINC150), tuned at guessed costs
2.24, fixed alpha 0.1 2.93 (0.05: 2.42); conformal menu 4.42-4.76; learned calibrator (5 features) 2.77
guessed, 2.99 robust. J1 9 of 12, J2 12 of 12, J3 12 of 12 (`outputs/results/outside_unknown.csv`).

### Imperfect asking with refitted rules N1 (2026-11-19, docs/REVIEW2_SPEC.md)

| Claim | Bar | Result |
|---|---|---|
| N1 refitted box + robust W < refitted guessed W, expert pairs | 4 of 6 at e = 0.95 and 0.9 | **Met** (5, 6 of 6) |

Expert pairs, mean W frozen -> refitted: box + robust 2.40 -> 2.02 (e 0.95), 2.57 -> 1.85 (e 0.9); guessed
2.27 and 2.18 unchanged (never asks an expert). Menu pairs: refitted guessed stops asking, W 2.07/2.18 -> 1.68;
refitted box + robust 1.61 and 1.58, beats it in 3 and 4 of 6. Frozen values reproduce R8 exactly (asserted).

### Update experiments E1-E4 (2026-11-20/21, docs/UPDATE_SPEC.md)

| Claim | Bar | Result |
|---|---|---|
| E1 fresh datasets (HWU64-OOS, Climate-FEVER): box + robust W < guessed W | 4 of 6 and lower mean | **Not met** (3 of 6; mean 1.92 vs 1.97) |
| E2 LLM-simulated expert (Llama 70B, ~72% right), refitted rules | 4 of 6 expert pairs | **Met** (6 of 6; mean 1.63 vs 2.08; frozen 3.33) |
| E3 Llama 3.3 70B reader | 3 of 4 | **Met** (3 of 4; mean 1.96 vs 2.15) |
| E4 3 deployer answers, mean W of box + robust | <= 0.9 x k = 0 | **Met** (1.93 -> 1.56, 0.81; k = 5: 1.32) |

E1: on Climate-FEVER the robust rule alone was best in 2 of 3 pairs. E2 menu user always right when the intent was
listed; box + robust beat guessed in 6 of 6 menu pairs. E3 reasoning arm (Nemotron Nano 9B v2, exploratory, no bar,
`update_e3_reason.csv`): box + robust beat guessed in 3 of 4 (BANKING77 2.00 vs 3.46, CLINC150 1.28 vs 1.32, FEVER
1.97 vs 2.46; VitaminC 1.84 vs 1.74), mean 1.77 vs 2.25. Invalid tries: BANKING77 5%, VitaminC 7%, FEVER 8%,
CLINC150 57% (invalid labels, mostly domain headings, not truncation: review 4 R; 183 items empty). Remote code approved by Sameer for the pinned revision only. Deviations, each committed before
the result they touch: redraw of all-spliced items (1 HWU64 item of Gemma 3 cast no vote), Llama max_num_seqs 64,
simulator retry (13 retried, 0 non-answers).

## Open Issues

- **PubMedQA, third dataset (2026-11-14; `outputs/results/pubmedqa/<family>/full-v3/`, `label_budget_pubmedqa.csv`, `handoff_budget_pubmedqa.csv`).**
  Reported, not acted on. Test n = 600 (66 maybe).
  - Per family (Gemma / OLMo / Granite):
    - C1 met / met / **not met** (0.39; Granite's raw ECE is already 0.074).
    - C2 not met in all three: the fused posterior does not beat
      verbalized-only (+0.002 / +0.004 / −0.003).
    - C3 existence not met in all three (rho 0.17 / 0.02 / 0.10): no family
      detects "maybe".
    - C4 met in all three (0.996 / 0.998 / 1.031).
    - C8 met / **not met** (0.016) / met (0.27 / 0.02 / 0.20).
  - **Calibration does not reliably help decisions here.** a* vs a* on the
    uncalibrated pool:
    - Gemma 1.910 vs 1.985 (calibration helps, 4%);
    - Granite 2.205 vs 2.205 (no effect);
    - OLMo 2.645 vs 2.283 (calibration *hurts*, 16%; a* vs best baseline
      −0.158 [−0.223, −0.091]).
    - OLMo's fit gives P(True) a negative weight (−1.92). Its P(True) is at
      chance on PubMedQA (AUROC 0.49), and the fit has only 200 calibration
      rows. Better ECE (0.20 → 0.075) did not mean better decisions.
  - L1-P met (R(100) 0.990 / 1.030 / 1.050). For OLMo, R(0) = 1.25: no
    calibration was best.
  - B1-P met (budget-priced threshold −1.7% to +1.2% vs offline). **B2-P not
    met**: for OLMo, uncalibrated beats calibrated at every budget (−5% to
    −12%); Granite k = 0.25 also.
  - No out-of-list samples dropped.

- **FEVER flat-defer handoff variant (2026-11-14; `outputs/results/handoff_budget_fever_flat.csv`). B1-F and B2-F met.**
  Declared after the first run's vacuous FEVER cells (spec §6).
  - Budget-priced threshold vs offline optimum: −0.1% to +4.6% (the worst
    case, Gemma at k = 0.75, is near the 5% bar).
  - Uncalibrated: +40% to +77%.
  - Naive cap: −1.3% to +12.6%. At k = 0.25 it is level with, or slightly
    better than, the priced threshold.
  - Pacing (exploratory): −1.0% to +6.1%.
- **FEVER NEI hand-check (2026-11-14; `outputs/results/fever_nei_handcheck.csv`).**
  50 seeded NEI test claims, judged by Claude (AI annotator, disclosed).
  - The shown evidence settles 15/50 (30%; 11 refute, 4 support). The pilot
    found 38% of 74.
  - On those 15, the readers' top label matches the judgement 13-14 times,
    and a* answers 10 (Gemma), 6 (OLMo) and 2 (Granite) of them. Each answer
    is scored as wrong_null (cost 15).
  - On the 35 unsettled claims, a* answers at most 1.
  - So FEVER's NEI label noise penalises correct answers. It plausibly
    explains part of the FEVER shortfall (C8 FEVER, C7). One annotator,
    n = 50: indicative only.

- **Handoff budget (2026-11-14; `outputs/results/handoff_budget.csv`). B1 and B2 met, with a flag.**
  Reported, not acted on.
  - **Flag: the 9 FEVER cells are vacuous.** Under v3 costs, FEVER's defer
    cost (2 + 2·p_top) is never below abstaining (3·(1 − p_null)), so a* never
    defers (test: 0 human actions), every budget is 0, and every policy equals
    a*. B1 and B2 are therefore tested on the 9 CLINC150 cells only. The
    design was not changed after the result.
  - CLINC150, excess cost over the offline optimum:
    - budget-priced threshold +0.4% to +1.9%;
    - pacing price −0.4% to +0.7%;
    - unbudgeted a* with cap +0.9% to +5.6%;
    - uncalibrated priced threshold +10.9% to +46.2%.
  - FEVER's uncalibrated row (+36% / +50% / +66%) is the plain
    calibration ablation, as no budget applies.

- **Label budget, L1 met (2026-11-14; `outputs/results/label_budget.csv`).**
  Reported, not acted on. Mean R(100) >= 0.90 in all 6 cells (lowest:
  Granite FEVER 0.952, OLMo FEVER 0.953). As extra cost over full-calibration
  a*: CLINC150 1.2-2.5% at n = 100 in every family; FEVER 2.6% (Gemma),
  9.5% (OLMo), 10.5% (Granite) at n = 100 and <= 4.9% at n = 200. Without
  calibration (n = 0) the extra cost is 15-35% on CLINC150 and 36-66% on
  FEVER. No draw needed a redraw. Caveat: R is measured against
  always-answer, a weak baseline, so R(0) is already 0.70-0.94; the extra-cost
  view is the fairer one. One fix before the final run: always-answer now uses
  the calibrated posterior's top label, as the report does (the first run
  used the raw pool; no conclusion changed).

- **Replication, Granite 4.0 (2026-11-13; `outputs/results/replication/granite4/full-v3/`).**
  Reported, not acted on. Confirmation manifests; reader
  Granite-4.0-h-small-32B (online FP8); writers 1B / micro-3B / h-small.
  - Met: C1 (0.56 [0.02, 0.69] / 0.78), C2 CLINC150 (+0.163 / +0.131 /
    +0.097 vs verbalized / self-consistency / P(True)), C3 existence (rho 0.56 /
    0.37), C4 (S 0.995 / 0.995), C5 (0.29), **C6 (S difference 0.075
    [0.040, 0.129]; the first family where the larger writer is better)**,
    C8 CLINC150 (0.289 [0.203, 0.383]).
  - Not met: C2 FEVER (vs P(True) +0.012), C7, C8 FEVER (0.058 [-0.022, 0.135]).
  - a* answers 66% of CLINC150 test rows (92% accurate) and 30% of FEVER rows
    (84%). Grid vs a*: CLINC150 1.033 vs 1.024; P(True) threshold vs a* on
    FEVER 1.827 vs 1.880 (a* minus best baseline -0.029 [-0.104, 0.035]).

- **Replication, OLMo 2 (2026-11-13; `outputs/results/replication/olmo2/full-v3/`).**
  Reported, not acted on. Confirmation manifests; reader OLMo-2-32B (online
  FP8); writers 1B / 7B / 32B. 2 constrained samples dropped as out-of-list.
  - Met: C1 (ECE reduction 0.86 / 0.86), C3 existence (rho 0.36 / 0.37),
    C4 (S 0.99 / 0.94), C5 (0.43), C8 CLINC150 (0.166 [0.124, 0.202]),
    C2 FEVER (+0.124 / +0.060 / +0.078 vs verbalized / self-consistency /
    P(True)).
  - Not met: C2 CLINC150 (vs P(True) -0.041: P(True) alone ranks better),
    C6 (S difference 0.000: every CLINC150 seed of every writer ends on the
    same constant rule), C7, C8 FEVER (0.043 [-0.049, 0.129]).
  - Flag: the CLINC150 reader is weak. On in-scope rows its pooled argmax is
    "none of these" 48% of the time and correct 22%; a* answers 12.7% of
    test rows (accuracy 75%). C4 and C6 on CLINC150 are therefore close to
    trivial: never answering already costs 2.497 against a* 2.454.
  - P(True) threshold vs a*: CLINC150 2.376 vs 2.454; FEVER 1.889 vs 1.913
    (a* minus best baseline -0.012 [-0.110, 0.067]). With this reader the
    P(True) threshold is at least as good as a*.

- **`phase0-v5` pilot (2026-11-11, run `phase0-b1d46c5d721bacd2`;
  `outputs/results/phase0-b1d46c5d721bacd2{,-diagnostics}.csv`).** Reported,
  not acted on. (1) *27B leaves the seed on both datasets.* FEVER: "ACT if
  p_top >= 0.613; ABSTAIN if p_null >= 0.584; else ASK"; the ACT clause never
  fires (max p_top 0.6126), so it is "ABSTAIN on high p_null, else ASK" and
  matches a* on evaluation (1.814, gap 0%). CLINC150: "ACT if p_top >= 0.65;
  ABSTAIN if p_null >= 0.65; else ASK" beats the seed on the search split
  (expected 2.050 vs 2.104) but not on evaluation (expected 2.178 vs 2.049,
  realized 2.914 vs 2.057): it answers the unanimous items, a* never does.
  S = 0.789 [0.64, 0.92] still clears the 0.75 pilot bar only because S is
  measured against always-answer. (2) *1B and 4B propose one rule and repeat
  it all 10 rounds* (e.g. 4B CLINC150 cost 2.275, 1B CLINC150 6.99), so they
  never beat the seed; C6's capacity contrast (27B vs 1B) is visible but
  from one seed. (3) *Reader drift:* the CLINC150 reader cache was
  regenerated with identical prompts and seeds yet differs from v4 (ECE
  0.073 -> 0.043, a* 1.500 -> 1.571); FEVER is identical. Likely vLLM
  batching nondeterminism; comparisons across runs carry this noise.
  (4) C8 CLINC150 0.524 [0.33, 0.65], FEVER 0.191 [0.04, 0.33].

- **`phase0-v4` pilot (2026-11-10, run `phase0-c3a9ee30d2709390`, Gemma 3
  1B/4B/27B, reader Gemma-3-27B, unseen 70-row evaluation split;
  `outputs/results/phase0-c3a9ee30d2709390{,-diagnostics}.csv`).** Reported,
  not acted on. (1) *The rule search cannot move off the seed.* All six
  searches end on "always ASK". The calibrated posterior saturates:
  max p_top is 0.705 on CLINC150 and 0.613 on FEVER, because 78% (CLINC150)
  and 97% (FEVER) of items get unanimous votes, and alpha=0.01 smoothing plus
  the fitted tau (1.63 / 4.95) map unanimity to that ceiling. The 27B and 4B
  proposers only offer thresholds >= 0.9, which never fire; the 1B repeats
  one rule for all 10 rounds. The search prompt does not show feature ranges.
  (2) *a\* still never answers* (answer rate 0 on both datasets); it beats
  always-ASK by mixing ASK and ABSTAIN (CLINC150 realized 1.500 vs 2.014). So
  the gap to a\* is now 26% on both datasets, outside the 25% pilot gap, while
  S (vs always-answer) stays >= 0.92. (3) Reader zero-confidence problem is
  gone (0% on both). In-scope top-vote accuracy: CLINC150 0.50 (v3 Llama 0.56),
  FEVER 0.68 (grade-0 0.91). (4) Grid rule on CLINC150 1.500 = a\*;
  hindsight-best 1.471. (5) Prompted baselines got worse on CLINC150
  (3.03 with costs), so C8 rises to 0.505. Options for the user: show feature
  quantiles in the OPRO prompt; revisit smoothing/tau saturation; or revisit
  costs so answering is ever optimal. None applied.

- **`phase0-v3` pilot (2026-11-10, run `phase0-031171280c679880`, same 400
  items as v2; `outputs/results/phase0-031171280c679880{,-diagnostics}.csv`).**
  Reported, not acted on. (1) *Fix A partly worked:* FEVER null answers at
  confidence 0 fell 44%→0%; CLINC150 100%→81%, so the guard still carries it
  (29% of CLINC150 confidences are 0). (2) *Fix B traded one failure for
  another:* few-shot examples raised CLINC150 in-scope top-vote accuracy
  0.47→0.56 but the reader stopped voting "none of these": null vote share on
  true-null items 0.69→0.27, null recall 0.73→0.28; existence rho 0.30→0.22.
  The examples show only in-scope intents. (3) *C4 degeneracy unchanged:* a*
  still never answers; always-ASK scores S = 0.99 (CLINC150) / 0.98 (FEVER);
  5 of 6 searches again return the always-ASK seed. (4) *a* is not the best
  rule on realized cost:* CLINC150 grid search (picked on search labels)
  1.486 beats a* 1.700, so the calibrated posterior still misprices actions.
  (5) FEVER tau hit the upper bound (20): FEVER votes carry almost no signal
  (top-vote accuracy 0.52). (6) C8 point estimates: CLINC150 0.449
  [0.27, 0.57], FEVER 0.296 [0.06, 0.47], but the prompted-with-costs baseline
  got worse on CLINC150 (3.09 vs 2.16 in v2). Further prompt changes tuned on
  this same pilot set would overfit it; see the decision request.

- **Pilot diagnostics (2026-11-10, exploratory, cached signals only;
  `outputs/results/phase0-ebb1c6d8988ba070-diagnostics.csv`).**
  (1) *Null confidence artifact:* on CLINC150 every confidence answer naming
  "none of these" (84/200) had confidence 0, so the fusion zeroed the null
  votes; votes put 69% on null for true-null items, the fused posterior 1%.
  FEVER: 44% of NEI answers. Skipping confidence on null answers raises
  CLINC150 p_null on true nulls 0.01→0.47, existence rho 0.30→0.58, lowers
  a* cost 1.73→1.54. (2) *Weak reader:* top-vote accuracy on in-scope items
  0.47 CLINC150 (METHODOLOGY §4's "unusable accuracy" case), 0.51 FEVER; FEVER
  tau 14-20 (at the bound). Accuracy falls with the agent's ambiguity grade
  (CLINC150 0.60 / 0.39 / 0.11 for grades 0/1/2). (3) *C4 degeneracy persists
  after (1):* a* never answers on either dataset under any variant, and
  always-ASK scores S ≈ 0.92-0.98, because with C_wrong = 10 / 15 and a
  half-accurate reader ASK dominates. (4) *Negative identity rho was noise
  plus artifact:* −0.32 on 47 eval rows, −0.08 on all 133 in-scope rows,
  ≈0 after (1). (5) *1B CLINC150 search time:* first round 454 s (one-time
  setup), later rounds 2.6 s; exclude from the compute estimate.
  Fixes need a pre-full-study protocol revision; awaiting Sameer.

- **Pilot result needs review before acting (2026-11-10, run
  `phase0-ebb1c6d8988ba070`, `outputs/results/phase0-ebb1c6d8988ba070.csv`).**
  Reported, not acted on (AGENTS.md: stop and ask). (1) C4's S is high only
  because Always-answer is very costly (8.21 CLINC150, 7.93 FEVER): the
  constant "always ASK" seed alone gives S = 0.949 on CLINC150, and 5 of 6
  OPRO searches never beat that seed. S as defined does not separate rule
  discovery from a constant baseline here; the threshold is unchanged.
  (2) C3 identity rho is negative (−0.32): higher identity entropy goes with
  lower agent-labeled ambiguity. (3) The gap split's "calibration share" is
  negative on CLINC150 (a* 1.729 beats the hindsight-best grid rule 2.014),
  so the grid family cannot express a*; the split is not interpretable as
  written. (4) The posterior is very flat: CLINC150 mean top probability
  0.31, mean p_null 0.016 although a third of items are null; FEVER tau =
  13.9. (5) Prompted-without-costs beats prompted-with-costs on CLINC150
  (1.886 vs 2.157). Compute (measured, METHODOLOGY §3): reader signals +
  prompted calls 669 s CLINC150 and 800 s FEVER, run in parallel on two GPUs;
  OPRO 704 s summed over six runs (GPU 0 lane 595 s, GPU 1 lane 109 s; the
  1B CLINC150 search took 477 s, an outlier not yet explained). A crashed
  earlier run (`outputs/pilot/phase0-0afbd60af1d66748`, report-stage bug, no
  results) is left untracked, not deleted.

- **First-start kernel compile can exhaust RAM (2026-11-10):** vLLM's
  FlashInfer compiles sm_120 kernels on first start, ~4 GB RAM per job. Two
  lanes at 32 jobs each ran the 123 GB host out of memory and the OOM killer
  also hit desktop and audio services of logged-in users. Fixed in
  `compose.yaml`: `MAX_JOBS=8` and a persistent `flashinfer-cache` volume
  (locked, shared by both lanes, compiled once). Recheck if the image changes.
  `compose.yaml` also caps the container at 64 GB RAM with no swap, so a
  runaway job kills only this container. Measured peak with both lanes in one
  container and a warm kernel cache: 7 GiB (init ~28 s per model). The
  cold-compile peak (~35 GB estimated) has not been measured under the cap.


- **Schedule:** the proposal's Milestone 1 (Oct 21-27) has passed with no
  pilot run. Revised schedule is in `docs/PROPOSAL_REVISION.md` §6.
- **Ambiguous shortfall resolved by extending the pools (option 1, Sameer,
  2026-11-10, pre-result):** the first 300 candidates gave 29 (CLINC150) and
  21 (FEVER) ambiguous items against a quota of 66. Sameer chose to extend
  both pools to keep the datasets comparable. `scripts/extend_review_pool.py`
  appends the next non-null records in the same seeded order (verified: the
  existing pools are exactly the first 200 of that order). Final agent
  labels: CLINC150 900 candidates, 721 unambiguous / 75 ambiguous / 98 null /
  6 excluded; FEVER 700 candidates, 479 / 75 / 74 / 72 excluded (55 empty evidence,
  17 suspected label errors). Ambiguous rate in the extension
  was lower for CLINC150 (about 7%) than in the first 200 (15%); no labels
  were stretched to meet the quota. FEVER NEI hand-check: evidence settles
  28 of 74 (38%; one item corrected on re-check for consistency).
- **Second annotation file left blank on purpose (option b):** the agent is
  the only annotator, so filling `clinc150_second_annotation.csv` with the
  same labels would make `annotation_agreement.py` report a meaningless
  kappa of 1. Agreement is reported as not measured.
- **Pre-revision pilot code — resolved 2026-11-10.** `phase0-v2` protocol,
  configs and code implement menu ASK, FEVER defer, `P_menu`, the prompted
  baseline, grid search, hindsight-best, share S and C8 (49 tests pass).
- **FP8 headroom — resolved 2026-11-10.** On the old 16 GB RTX 5080 the 8B at
  0.75 utilization left only 2.16 GiB KV cache. On the 96 GB RTX PRO 6000 it
  leaves 61 GiB (499,232 tokens). Never stop another project's GPU job
  (now part of the `CLAUDE.md` memory rule).
- **Proposal text:** `docs/PROPOSAL_REVISION.md` "Model change" lists every
  Qwen passage in the PDF and its Llama replacement; paste into the LaTeX source.
- **Licence:** Llama 3.1/3.2 Community Licenses require "Built with Llama"
  attribution in the report; user to accept Meta's licence on Hugging Face.
- **Reconcile:** posterior smoothing differs — proposal Eq. 3 uses additive
  `alpha = 0.01`; `phase0-v1` uses a 1e-8 floor. Pick one in `phase0-v2`.
- **Reconcile:** pilot data design (`phase0-v1`: 200 + 200 stratified,
  60/70/70) vs. proposal Milestone 1 (200 CLINC150 rule-search messages).
- `docs/ANNOTATION_RUBRIC.md` rewritten 2026-10-30 (3 grades, confusable sets,
  100 double-labeled items); Sawgat, as the labeling-guide owner, should review
  it before labeling starts. Pilot split counts in it are still `phase0-v1`.
- FEVER `C_defer` proposed as 2; Sawgat's cost review should fix it.

- **Blocking pilot:** The 600 review candidates have no reviewed ambiguity
  annotations. Need at least 67 unambiguous, 66 ambiguous, and 67 true-null rows
  per dataset before the stratified 60/70/70 split can be created. Do not invent
  labels to meet the quota; if insufficient, report the shortfall.
- **Blocking FEVER:** The source includes gold sentence pointers, not a fixed
  label-blind evidence bundle. All selected labels, including NEI, need passage
  text and evidence provenance from one common process. The adapter deliberately
  rejects missing evidence; no claims-only or gold-presence shortcut is substituted.
- Docker verification uses the image's default user. An optional `--user`
  override using a host UID absent from the container passwd database fails
  during vLLM/PyTorch import; custom non-root execution is not configured.
- Full-study external baselines, AUROC significance tests, and publication plots
  remain outside this Phase 0 runner. No claim of full-study completion is made.
- Resolved 2026-10-29: all sizes now share one quantization source
  (RedHatAI FP8 Llama), removing the mixed-provenance confound from C6.
- `Project_Description.pdf` confirms Fall 2026, ACL LaTeX, and all six required
  content areas; see `docs/PROPOSAL_REQUIREMENTS.md`. It does not specify the page
  limit or deadline. Team composition/responsibilities also remain unspecified.
- Novelty statement re-checked by literature search on 2026-10-28. Closest
  prior work (Baan et al. 2026, Wagner 2026, Chen & Mueller 2024, Hou et al.
  2024) is now in the `docs/METHODOLOGY.md` §2 table; the submitted proposal's
  Related Work contains two sentences these papers contradict (fix drafted in
  `docs/PROPOSAL_REVISION.md`). Local PDFs are in `papers/` (git-ignored).
- NAACL 2027 deadline (Oct 12, 2026) has passed; no later venue confirmed.

## Decisions Log

- **2026-12-05, review fixes 1-2 (approved "Go").** Contribution 1 no longer says all 3 calibrators win in all 12
  pairs (box 12, 3-outcome 11, 4-outcome 10 of 12; review3 A7); the Conclusion ties 12 of 12 to box calibration.
  Section 7 restores the unconstrained baseline (57% invalid CLINC150 tries with thinking on, 65% off; review4_r,
  math_me18), and Appendix E.4 now states the 65%. To keep 8 pages: removed the Conclusion's future-work sentence
  (Section 9 says it) and the ME21 pooled-calibrator sentence of Section 7 (still in the appendix and MATH_SPEC).

- **2026-12-07, coherence pass and appendix trim (approved "Do these").** Contribution 1 range 1.91 to 1.93 (was
  1.94; 4-outcome is 1.93 in tab_ablation). Sections 5.2 and 6.1 no longer call 1.97 and 1.84 the search-split
  W-hat: they are the worst ratios predicted from the posterior on the test items (as the appendix says). Section 7
  says the reasoning reader had won by 0.004 and lost by 0.006 on CLINC150, not "tied". The Conclusion says "a correct
  estimate of the expert error rate". Section 6.1 now points to the conditional guarantee (Appendix D). Removed from
  the appendix: the targeted expert audit (never cited, nothing certified), the action-mix subsection, the duplicate
  absolute-cost item, the 50-refit item (the body cites the 100 joint refits), 2 pointer-only robustness items and
  the duplicate SQuAD F1 paragraph. No result was removed from outputs/ or MATH_SPEC. 35 to 33 pages, body 8.

- **2026-12-07, paper_final2 (Sameer: rewrite in the style and organisation of Au 2025, "Contingency Formation
  Planning for Interactive Drone Light Shows", as a separate report following finalReport.pdf).** Choices: 1 number in
  the abstract (2.28 to 1.93), ACL template kept, descriptive method names kept, no "first" claims. Course section
  order (Introduction, Data, Related Work, Methods, Evaluation, Discussion, Conclusion, Other, Differently). Au
  elements: abstract as setting/consider/devise/experiments show; intro with 2 named challenges, "This report
  addresses", 4 contribution bullets and a roadmap; Related Work ends on a "However" gap; Methods gain a plain-words
  setting (4.1), numbered Definitions 1-4 (4.2) and a System subsection with Algorithm 1 walked through by line (4.3);
  Evaluation opens with the list of experiments and uses "Experimental setup" and "Results:" run-in heads with a cause
  per result; Conclusion and Future Work carries the limits (the separate Limitations section folded in). To stay at 8
  body pages: the paper_v3 system figure was not used (Figure 1 traces the same request), the 3 example items moved
  inline into Data, the question-cap sentence of 6.2 (claims table keeps it), the Climate-FEVER, SciFact and AmbiEnt
  preprocessing details (appendix keeps them) and a few repeated numbers were cut. No new result. paper_final is
  unchanged. 33 pages, body 8, 0 overfull boxes.

- **2026-12-07, paper_final2 literature check and scoped novelty claim (Sameer: "Do it to the latest one").** 6 web
  searches and 3 papers read closely. Uncertain costs with worst-case rules exist (Wang and Tang 2012, Alaiz-Rodriguez
  2007, Zadrozny and Elkan, Boutilier 2006), calibration that serves every loss exists (U-calibration, omniprediction),
  and LLM answer/clarify/abstain exists without costs (Baan et al. 2026) or with 1 fixed penalty (RiskEval). No work
  found combining an LLM, 3 actions with asking, every cost varying in a range, a worst-case rule and the test of which
  probabilities it needs. Contribution 1 now says "To our knowledge, this is the first study of an LLM that answers,
  asks or abstains when every cost varies within a range at once"; no "first" for the calibration finding. Related Work
  cites U-calibration and omniprediction (existing references.bib entries), Wang and Tang (2012) and Baan et al. (2026)
  (arXiv BibTeX, paper_final2/bib/additions.bib). To stay at 8 body pages: the gap paragraph merged into the Uncertain
  costs paragraph, and 7 repeated clauses cut. paper_final unchanged.

- **2026-12-08, paper_final2 revised for the faculty-style review (Sameer: "Yes do those").** Factual fixes: Data now
  states that BANKING77-OOS and HWU64-OOS take calibration and search from the official training data (3 per in-scope
  intent + 100 out of scope each) and test from the official test data, so out of scope is 40%/41% of calibration
  against 35%/24% of test (checked in data/processed manifests and scripts/extension.py, scripts/update.py); all other
  datasets are stratified. Section 5 now calls the elicited statements "cost-tradeoff ranges, 1 of them" the
  answer-or-decline threshold. Contribution 3 now says fixed reader, both calibrations on the calibration split, rule on
  the search split. Review points: baseline explanation (6.1, Conclusion) separates the illustrative confidence-only
  rule from the implemented posterior; Definition 4 names the reference (Chow at true costs on the correctness-calibrated
  posterior, same for every method), W as an observed maximum, 1.93 as a mean over 12 pairs; Data opens with a Task
  paragraph (null label, menu vs expert asking, simulated users and experts); a pair is a reader on a dataset; Table 1
  gains Group and Readers columns; m1, m2 fixed before calibration, q3 = 0 on expert datasets, 3-outcome target
  wording, candidate costs explained; Results split by question with main results before sensitivity checks; Table 3
  adds the distribution-robust and conformal columns (scripts/paper_final2_table_w.py, same values as Figure 2 and
  Table 9, means 2.17 and 2.18, assert-checked); "win" defined; "bar" replaced by "success criterion"; scoped wording
  ("little mean improvement", "decision-based groups did better in this ablation", "may prefer this trade", "larger
  gains than any rule we tested"); 27% of the excess removed explained. To stay at 8 pages: roadmap, Definition 2
  worked example, thinking-mode and pairwise-comparison sentences (appendix keeps them) cut, Ethics merged into
  Acknowledgments. 33 pages, body 8, 0 overfull boxes. paper_final unchanged.

- **2026-12-08, round 7 declared (ME27 full-distribution calibration baselines) before any run.** Scope check: a
  mock ACL review asked whether standard multi-class calibration of the whole label distribution already fixes the
  worst case, which the paper must answer to claim "calibrate every outcome". Dirichlet was rejected on 2026-12-05 as
  close to the logistic fits; the review is new evidence that the comparison does evidentiary work, so it is added
  (TS, VS, DIR with ODIR; bars in docs/MATH_SPEC.md round 7). CPU only, cached reader outputs,
  outputs/results/math_me27.csv write-once. Cost grounding (review point 3) is not run: published figures price
  contacts (Gartner 2019 poll via MacTech: live $8.01, self-service $0.10 per contact), and the error-cost multipliers
  found (1.5x, 3-5x) are vendor estimates without a method, so the report cites the contact figure only. Generative
  setting (point 4): argued scope with SQuAD 2.0 as the bridge, no new run.

- **2026-12-08, ME27 results (reported, not acted on).** ME27a met (box + robust below Dirichlet + robust in 9 of
  12), ME27b not met (below vector scaling in 7 of 12, means 1.930 vs 1.951), ME27c not met (below temperature in 7 of
  12, means 1.930 vs 2.132). 3-outcome without P(True) 2.060. Reading: calibrating every label (vector scaling) works
  about as well as our outcome calibrators, 1 temperature does not, Dirichlet overfits. Details in MATH_SPEC.

- **2026-12-08, paper_final2 revised for the mock ACL review (Sameer: "Do all these on paper_final2").** (1) ME27
  baselines added: Table 3 now has temperature, vector scaling and Dirichlet with the robust rule beside the
  distribution-robust and conformal baselines (per-pair worst regret dropped from the table, means kept in the text;
  scripts/paper_final2_table_w.py asserts box + robust matches math_me27.csv), a Results paragraph reports M22 met and
  M23, M24 not met, Appendix B.1 describes the calibrators, claims M22-M24 added to the claims table. (2) Finding-first
  framing in the abstract, introduction and conclusion ("the probabilities limit the decisions more than the rule";
  4 calibrators including vector scaling; box calibration still named the declared main calibrator). (3) Section 4.1
  cites the Gartner contact-cost figure (via MacTech) and states that no published error-cost measure was found. (4)
  Scope argued in the introduction (fixed-label deployments, SQuAD 2.0 grouping). (5) Secondary results condensed
  (sensitivity checks, new data, cost information) with details left in the appendix. Body 8 pages incl.
  Acknowledgments, References start on page 8, 0 overfull boxes, abstract 173 words. paper_final unchanged.

- **2026-12-08, paper_final2 appendix cut (Sameer: appendix should cover prompts, models, setup, dataset details and
  basic tables and results).** Kept: A prompts; B implementation (calibrators, models and settings, data, costs,
  readers), without the LP and invalid-sample notes; C mechanism in half a page (separation numbers, Figure 3);
  D results: evidence map, full W/M table, ablation table, additional datasets and readers, range and calibration
  size, simulated cost information (table and the 5 questions), SQuAD 2.0, other checks (deterministic rule, expert
  errors, decision counts, HWU64-OOS diagnosis, Learn then Test in 1 paragraph each), error examples. Cut from the
  PDF: conditional-guarantee theory, worked example, robustness lists, absolute-cost and loss-diagnosis tables, the
  targeted-audit remnant, proposal expectations and baselines, the 3 claims tables (the body now points to the
  repository record in docs/MATH_SPEC.md and docs/STATUS.md). Claim IDs removed from the appendix text. 34 to 22
  pages, body 8, 0 overfull boxes. Cut files remain in paper_final and in git history.

- **2026-12-05, report frozen (Sameer: "leave all these, and we just keep what is there in the current report").**
  ME23-ME26 stay in docs/MATH_SPEC.md and outputs/results only; paper_final is unchanged (f6ad7185c). The proposed
  theory extension of Kiyani et al. to cost ranges was not pursued.

- **2026-12-05, round 6 results (reported, not acted on).** ME25 null probe NOT MET (6 of 12, mean W 1.926,
  probe AUROC 0.74); ME26 worst-corner calibrator NOT MET (6 of 12, mean W 1.949), though it had the lowest mean M
  (1.095, 1.091 with the probe). 9 calibrators now lie within 1.91 to 2.00 mean W. Details in docs/MATH_SPEC.md.

- **2026-12-05, round 6 ME25 null probe and ME26 worst-corner calibrator (approved "Do all these as
  recommended").** Gap: calibrators tie, top-label fails where null and other labels must be separated. Bars in
  docs/MATH_SPEC.md, committed before any run. Rejected: per-pair calibrator choice by cross-validation (ME20
  showed the search split ranks poorly). Literature: Wang and Tang 2012, arXiv 2510.23471; neither covers this.

- **2026-12-05, round 5 results (reported, not acted on).** ME23 top-label calibration: (a) NOT MET 7 of 12,
  (b) MET, mean W 2.145 vs 3-outcome 1.911, although top-label ECE halved. ME24 Venn-Abers joint worst case: NOT MET
  on all 3 bars, mean W 1.936. Details in docs/MATH_SPEC.md Results.

- **2026-12-05, round 5 calibrators ME23-ME24 (approved "Do your recommendations as experiments").** Gap: no
  test of the main finding against the strongest correctness-only calibrator (top-label, Gupta and Ramdas 2022), and
  no rule worst-case over probability uncertainty as well as costs (Venn-Abers intervals). Bars in docs/MATH_SPEC.md,
  committed before any run. Added: ME23 tests the main claim directly; ME24 is the 1 new method idea. Rejected:
  Dirichlet calibration (close to the 3-outcome and 4-outcome logistic fits already run), conformal risk control
  (close to Learn then Test, ME6b), Thermometer and calibration-tuning (need LLM training). Literature search for
  a joint cost-and-probability worst case for answer, ask or abstain not yet done.

- **2026-12-05, round 4 robustness fixes ME19-ME22 (approved "Do ALL of these and implement these").** Gaps: the
  reasoning reader's invalid CLINC150 answers (ME19), losses in a few untouched and additional pairs (ME20), the need
  for a few hundred labels (ME21), and the questions the rule adds (ME22). Bars in docs/MATH_SPEC.md, committed before
  any run. Literature: constrained decoding after reasoning is a standard vLLM feature; validation-based fallback and
  pooled-prior calibration are standard tools, applied here, not new. Rejected as already done: betting p-values
  (ME15, not met) and cross-dataset box patches (ME9a). Disclosed: the losses motivating ME20 were seen.

- **2026-12-02, ME18 thinking on vs off (approved "Do it").** Gap: the only reasoning reader never had a matched
  thinking-off run, so nothing showed whether thinking changes the method's gain. Falsifiable sentence and bar
  (3 of 4) in docs/MATH_SPEC.md, committed (91147db2c) before any output. Run-R protocol with /no_think and the tail
  without "Think it through". Added: does evidentiary work for the generality claim. Smoke test on 6 calibration items
  checked the reply format only. FEVER moved to the idle GPU 1 after lane 1 finished (cached, so lane 0 skipped it).
- **2026-12-02, round 3 (ME11-ME17, approved "Do ALL of them").** Literature check found prior art for MT2 and for
  regret-guided elicitation (Boutilier et al. 2006) and for maximin ratio via regret (Anunrojwong et al. 2024); both
  are cited and the claims reframed. ME16 adds 2 untouched datasets (ANLI, ROSTD) and ME17 a new family (Mistral
  Small 3.2), each with bars fixed before download. Rejected: costs varying per input, open generation, any human study.

- **2026-12-01, ME10 (added, approved "run it").** Sentence and bars in docs/MATH_SPEC.md ME10. Literature: AmbiEnt
  (Liu et al. 2023) measures whether models recognize ambiguity in NLI; no work we found evaluates answer / ask /
  abstain under a cost box on it. Evidentiary work: tests the paper's mechanism and rule on inputs whose ambiguity is
  real rather than induced by a menu, and on a newer model generation. Model: Granite 4.2 30B (non-Chinese rule rules
  out Qwen3, Gemma 4 needs a vLLM upgrade). Rejected: LLM-written cost scenarios (decorative, no claim depends on them).

- **2026-12-01 — Math direction, pre-proof literature checks for MT1 and MT2.** MT2 (worst expected-cost ratio at a corner): a standard fractional-programming property (Dinkelbach; vertex results for ratios, e.g. arXiv 2104.15025); stated as an application, not as new mathematics. MT1 (separation for correctness-only rules in answer/ask/abstain): no prior statement found; closest are score-based multi-class abstention theory (arXiv 2310.14770) and Plaut et al. (arXiv 2402.13213), to be cited. Results: MT2 check met 96/96; MT3 check met only vacuously (bound infinite in 96/96), reported, not acted on.
- **2026-12-01 — Math direction (branch math-direction, from tag main-work): theory MT1-MT7 and experiments ME1-ME10 declared (docs/MATH_SPEC.md) before any proof or run.** Sameer asked to recast the work around a theorem-method-experiment core after an ACL-style review, and approved the plan (docs/MATH_DIRECTION_PLAN.md). Falsifiable sentences: one per MT and ME item in the spec, each with its bar. *Literature (2026-12-01):* Kiyani, Hassani, Pappas, Roth (ICLR 2026) treat distribution uncertainty with a known loss (no cost uncertainty, no separation bound, no finite-sample bound, no abstain/ask, no LLMs); Rothblum & Yona (ITCS 2023) binary with known costs; Zhao et al. 2021 and Tang et al. 2025 decision calibration; Hegazy, Jordan, Dieuleveut 2025 utility calibration (evaluation, no decision rule, no worst case); conformal risk control (Angelopoulos et al.) and Zhu et al. 2026 assume known utilities. No work found combines cost uncertainty, a multi-outcome posterior with abstain/ask, and partial calibration. *Evidentiary work:* turns the main work's empirical finding into a separation result, a corner theorem, a regret decomposition with finite-sample rates and a method with a guarantee, each with a falsification check. *Added* at Sameer's request. Human cost elicitation stays out (no ethics approval).
- **2026-12-01 — Review 4 K: decision counts (F7), declared before running.** Sameer asked for the benefit to be stated in plain terms and for the optional counts analysis. Falsifiable sentence (F7): box + robust gives fewer wrong answers per 1,000 test requests than guessed costs in at least 9 of 12 evaluation pairs. *Literature:* the risk-coverage view of selective prediction (Geifman and El-Yaniv 2017) counts errors and abstentions; no new method. *Evidentiary work:* turns the W gain into outcomes (wrong answers, asks, needless abstentions) for the benefit statement in the paper and talk. *Added.* Spec: docs/REVIEW4_SPEC.md K.
- **2026-11-30 — Review 4 item 2, component view (tab:comp).** Sameer, after re-reading the faculty text ("compare probability calibration, action frequencies, and realized costs before and after each component"): "Do all these required things and update the report". Falsifiable sentence: none new; the table only presents quantities declared in REVIEW4_SPEC D and F, so no bar. *Literature:* covered by the review-4 check (component-wise diagnosis is standard). *Evidentiary work:* answers faculty item 2 directly. *Added.* The predicted-minus-realized pattern is labelled as after the fact in the paper.
- **2026-11-30, review 4 (course faculty):** added F (absolute regret, W wording), D (diagnosis of the 5 losses with a
  declared classification rule), S1 (range width 1.25 to 4), S2 (calibration-set size 50 to 100%) and R (Nemotron
  reasoning reader at 4,096 tokens). Each answers a faculty request and does evidentiary work for RQ3. Analyses of this
  kind are standard (minimax regret, calibration sample size), so none is claimed as new. Declared in
  docs/REVIEW4_SPEC.md before any run. Sameer approved all 5 losses, 4,096 tokens first, and the full-paper rewrite.

- **2026-11-26 — Open-answer dataset SQuAD 2.0 added at Sameer's request (docs/OPEN_ANSWER_SPEC.md, declared before any data).** Falsifiable sentence: on SQuAD 2.0, box calibration with the robust rule has a lower W than guessed costs in >= 2 of 3 family pairs (G1); G2 threshold questions <= 0.9 x the fixed range in >= 2 of 3. Literature search (2026-11-26): selective QA under domain shift (Kamath et al. 2020), risk-controlled refusal (2025), "Two Axes of LLM Abstention" (2026 preprint, fixed separate budgets), I-CALM (2026, known payoffs); none varies the costs of answer, ask and abstain over a range. Evidentiary work: answers the paper_v2 reviewer objection that every task is closed-label.
  **Results (2026-11-26, open_answer.csv):** G1 MET (3 of 3; mean W box + robust 2.23 vs guessed 2.91; robust rule alone 3.13) and G2 MET (threshold main 1.16 vs fixed 2.23, below in 3 of 3), reported, not acted on. Sensitivity with F1 >= 0.5 correctness: G1 3 of 3 (2.14 vs 2.92). Granite 4.0: box + guessed 1.89 beat box + robust 1.97. EM accuracy on answerable test items 0.69 / 0.78 / 0.85 (Gemma / OLMo / Granite); readers declined 10-18% of test items against 33% unanswerable; 8 invalid tries in total, no empty item. Deviation before the full run: open-v1 prompt drew full sentences in the 20-item smoke test, open-v2 asks for a short phrase; cache key now includes the prompt. Readers: about 3.5 s per item with 2 lanes; peak VRAM 71.5 GB (GPU 0) and 75 GB (GPU 1) of 98 GB.
- **2026-11-26 — No studies with people, permanently.** Sameer cannot get ethics approval, so no deployer pilot, user study, survey or human annotation round is to be planned or suggested again (meta-review item 1 stays answered by simulation and the limitation text). Rejected scope, not deferred.
- **2026-11-26 — paper_v2 coherence pass (no new numbers).** Paragraph-by-paragraph rewrite at Sameer's request: abstract cut to 200 words (ACL limit), "operator" replaced by "deployer", Section 3.4 now says 4 ways of asking and 2 without questions (was "6 ways" over 4 items), the LLM rule search in the Results opener is defined and cited (yang2024opro), the ambiguous "it" in the SQuAD sentence fixed, captions end with periods, SQuAD licence added, Limitations no longer lists studies with real deployers as future work. The "declared after all other results" note for SQuAD moved to Appendix D-open, and 2 redundant sentences were cut to keep the main text on 8 pages.
- **2026-11-26 — Review 3 (ACL review document): Track A, untouched datasets, audit (docs/REVIEW3_SPEC.md, declared and pushed in 9867ecbe before any run).** Scope checks are in the spec table. B0 gate (docs/AUDIT_NOVELTY.md): the certificate and query bound are routine, so no theorem is claimed and the paper stays empirical. Results: C1 NOT MET (centre baseline ties the robust fit: 1.18 vs 1.18), P2 MET, N2 NOT MET (understated expert rate 3 of 6), K5 NOT MET (1 table per type qualified), D1 MET 11/12, U1 MET 4/6 (2.05 vs 2.10, small), U2 MET (1.23 vs 2.05), B1 MET trivially (0 certificates), B2 NOT MET, B3 MET 4/6; A6 mean win share 0.74. Reported, not acted on. paper_v2 rewritten around 3 RQs (title "Outcome Calibration for Answer, Ask or Abstain Decisions under Uncertain Costs"), anonymous review option, rule-search branch and known-cost deployment cut from the paper (archive kept), local copy of the appendix (paper_v2/B-appendix.tex), new appendices E-spec (calibrator and replay pseudocode) and F-checks (checks and audit), Fig. 2 dropped from the main text, Table 4 = evidence map (scripts/paper_v2_evidence_table.py).
- **2026-11-25 — paper_v2 revision for meta-review items 2-6 (docs/PAPER_V2_REVISION_SPEC.md, declared before any result).** Sameer asked for a plan for items 2-6 of the simulated ACL review and then said "Go". Falsifiable sentences: (U0) the E5 fitter, made identical to `Pair.direct` on a scenario set, reproduces W_direct_box in all 12 pairs; (B1-B3) threshold questions keep mean W <= 0.9x Fixed and W below Fixed in >= 9 of 12 when answers are biased x1.3 either way, anchored halfway to the defaults, or the 3-action threshold question is misread; (L1) box + robust beats guessed on W in >= 10 of 12 when linked costs move together (copula rho 0.7); (L2) threshold questions beat Fixed in >= 9 of 12 there; (X1) box + robust beats guessed on W* (best known-cost Chow over 6 posteriors) in >= 10 of 12. *Literature (2026-11-25):* anchoring on the analyst's starting point is documented in value-function elicitation (Decision Analysis 2025, doi 10.1287/deca.2024.0308) and willingness-to-pay studies; robust classification under imprecise costs (Provost and Fawcett 2001; Wang and Tang 2012) treats costs as independent; no evaluation of a minimax cost rule under linked costs was found. *Evidentiary work:* each test answers 1 named reviewer objection (R1, R3). *Added* at Sameer's request. Items 4 (8 pages, rule-search remnants out of the main text) and 6 (expert error as a stated condition) are writing only. The pre-change E5 script is kept at legacy/elicitation_e5_original.py; new results go to new files (revision_v2.csv, elicitation_e5u*.csv).
  **Results (2026-11-25, revision_v2.csv):** L1 MET (12 of 12) and X1 MET (12 of 12), reported, not acted on. W on the linked settings equalled W in every pair and for every method: each worst case lies at a corner where the linked costs move together. Mean W* guessed 2.31, box + robust 1.95. Mean P95 of the ratio: guessed 1.74, robust 1.80, box + guessed 1.64, box + robust 1.59, 3-outcome + robust 1.59.
  **Results (2026-11-25, elicitation_e5u.csv, _seed43, _seed44, elicitation_e5u_llm.csv):** U0 met (Fixed reproduces W_direct_box in every pair). All claims T, A, P, I, H, B_up, B_down, B_anchor, B_misread and L2 MET at seeds 42, 43 and 44, below Fixed in 12 of 12 for every T/B/L variant (reported, not acted on). Mean W at seeds 42/43/44: Fixed 1.93/1.92/1.93; T main 1.18/1.17/1.15; noisy and wide 1.48/1.41/1.33; B_up 1.22/1.20/1.18; B_down 1.15/1.17/1.14; B_anchor 1.49/1.43/1.45; B_misread 1.62/1.51/1.48; L_T 1.15/1.15/1.14 (L_fixed 1.93); A_k3 1.42 vs C_k3 1.56 (seed 42); P_k5 1.19 noise-free but 1.96/2.25/2.12 with 10% flips (below Fixed in 5/3/3); I_flip0.1 1.12; H 2.15. LLM ranges under the common fitter: Gemma 3 2.47, OLMo 2 2.94. W* at seed 42: Fixed 1.95, T main 1.22. paper_v2 Table 4 from scripts/paper_v2_elicit_table.py; main text cut to end on page 8 (25 pages).
- **2026-11-24 — Cost elicitation E5 added at Sameer's request (docs/ELICITATION_SPEC.md, declared before any result).** The update presentation feedback named the hand-set costs as the main weakness. Falsifiable sentence: if the deployer supplies information about the costs (threshold ranges, range-halving answers, pairwise rule comparisons or logged decisions), the robust rule fitted to that information has a lower mean W than the fixed half-to-double box on the 12 evaluation pairs. Literature search (2026-11-24): decision curve analysis (Vickers and Elkin 2006), metric elicitation (Hiranandani et al. 2019), minimax-regret elicitation (Boutilier et al. 2006), inverse decision theory (Swartz et al. 2006), H-measure (Hand 2009), AutoElicit (Capstick et al. 2025). None found for an LLM choosing among answer, ask and abstain. Evidentiary work: tests whether the main limitation can be replaced by a protocol. Simulated deployers only; the human pilot is not run.
  **Results (2026-11-24, elicitation_e5.csv, elicitation_e5_llm.csv):** all 5 bars met (reported, not acted on). Mean W, common fitter: Fixed 1.98, nominal 2.17, averaging 2.15; threshold ranges 1.19 (main), 1.08 to 1.49 over noise; range halving k=3 cyclic 1.58 vs minimax-regret 1.43; pairwise k=5 1.19 noise-free but 1.99 with 10% flipped answers; logs 1.10. LLM ranges (exploratory): both models put a wrong out-of-scope answer at 5 to 20 times a wrong answer (nominal 1.5) and gave nearly the same ranges for every task.
  **Seed check (2026-11-24, elicitation_e5_seed43.csv, elicitation_e5_seed44.csv; declared in the spec before running):** all 5 bars met at both seeds. Mean W at seeds 43 and 44: Fixed 1.98/1.99; threshold main 1.18/1.15; A_k3 1.43/1.42 vs C_k3 1.57/1.58; pairwise k=5 noise-free 1.20/1.19 but 2.24/2.18 with 10% flips (below Fixed in 3 of 12 at both, 6 of 12 at seed 42); logs 1.11/1.14; averaging 2.15/2.15. tests/test_elicitation.py added; pytest 98 passed, validate_config passes.
- **2026-11-20 — Costs explained more concretely (wording only).** Sameer asked that the paper explain costs and their consequences with examples. Section 3.1 now says where a deployer gets the costs (refund and complaint for a wrong transfer, staff minutes for an expert review) and that our defaults are illustrative. Section 3.2 reads W in operator terms (1,000 requests) and states the headline numbers (W 3.3 on 1 development pair, mean W 2.28 to 1.93 on the 12 evaluation pairs). To stay within 8 pages: the intro's duplicate ratio remark was removed, the intro lead-in was tightened, and the conclusion's 4-item list became 1 paragraph with the same content. No result or claim changed.

- **2026-11-19 — Limitations: readers have no reasoning mode (wording only).** Sameer asked whether using non-reasoning models hurts the paper. Added one Limitations sentence describing the readers (open instruction models, 27B-32B, FP8 on 1 GPU, the kind used for assistant intent classification) and stating reasoning models are untested. The sentence describes the scope and does not claim it as the selection motive (the recorded reasons are the non-Chinese rule, size ladders, vLLM support and ungated checkpoints). No result or claim changed.

- **2026-11-19: second review response (Sameer: "Except for the parts involing making the code base public,
  adddress the rest").** Added analysis N (refitted rules under imperfect asking, CPU only, cached outputs)
  because the reviewer showed the R8 reversal could be misspecification; added the per-pair ablation table
  (catalog now 5 figures, 7 tables, justified in `docs/FIGURES.md`). Rejected: an anonymous code snapshot
  (excluded by Sameer). Added an anonymized review build (`make review`) without changing the named report.

- **2026-11-19: external review response (Sameer: "This plan is good, implement it and run it and update
  the manuscript accordingly"; "1. Yes, do both"; ACL format kept; code kept private; report length kept).**
  Scope check in `docs/EXTERNAL_REVIEW_SPEC.md`: the candidate-group variant and the 4-outcome multinomial
  calibrator are mechanism tests the reviewer asked for (no new data or reader run), added. No new figure or
  table (caps kept): new results go into the text, Appendix lists and the claims table. Rule writer kept at
  its current 3 sentences (no report page limit stated beyond the ACL 8 pages).

- **2026-11-17: paper revision plan (Sameer: "Do ALL of these (except for anything
  that goes against the requirements and stuff o the report)").** Spec
  `docs/PAPER_REVISION_SPEC.md` (0149caa), declared before any run. Scope checks:
  S2 (fresh-test reader seeds) repeats S1 on the 6 fresh-test pairs, an existing
  claim under reader noise, added. Action mix and worked example are descriptive
  (no claim), added as appendix text, not tables (cap unchanged). F8 replaced by a
  paired dot plot (cap unchanged), approved in the same message. Not done, by the
  "requirements" exception or for lack of facts: author affiliations and emails
  (unknown), public visibility of the repository (not checkable here), total GPU
  hours (never recorded; the S2 run duration is reported instead). Text changes:
  abstract and introduction lead with the unknown-cost result and the ablation;
  Step 4 retitled; LP-dual story moved to an appendix; related work on deferral,
  asking and trained OOS detectors (ADB, SELFOOD, DETER cited, no comparison,
  AGENTS.md); cost table shows the shared `missed` cost (6 costs, 64 corners);
  claims table no longer overflows; AI-assistance disclosure; writer temperature,
  bootstrap count, regularisation, GPU model stated.
  Follow-up (Sameer, 2026-11-17): the repository is private and the paper stays a
  course report, so the code-availability sentence and repository link were
  removed; author placeholders kept for now.
  S2 result (2026-11-17): met, 12 of 12; added to the claims table, Step 5, Limitation 1
  and the robustness appendix (run time). Reported, not acted on.
  Trim (Sameer, 2026-11-17): about 18 body lines cut (duplicate signposts, W values already
  in Table 3, best-of-5 detail moved to its appendix item, P1/P2 shortened); abstract, main
  result, lesson 4 and Limitation 1 now state the 20 seed reruns (S1 + S2).
- **2026-11-18: paper folder restructured (Sameer: "Go", layout from his screenshot).**
  `paper/main.tex` now only inputs `0-setting` (preamble), `1-introduction` (with abstract),
  `2-related`, `3-definition`, `4-algorithm`, `5-experiment` (setup and results), `9-summary`,
  `A-acknowledgment` (Limitations, Ethics), `B-appendix`. Bibliography in `paper/bib/`; figures,
  TikZ diagram and generated tables in `paper/figure/` (generators now write there; moved from
  `outputs/figures/paper/`). `make` builds in the container; `Z-idea.tex` is scratch, never input.
  ACL template kept; `acl_latex.tex` and `ACL_STYLE_README.md` (template leftovers) removed.
  The rebuilt PDF has the same text on all 18 pages.
- **2026-11-18: paper rewritten for readability (Sameer approved the plan: findings-first, 3 findings,
  Figure 1 replaced by the worked example, costs explained simply).** Abstract in 5 moves with 3 numbers;
  introduction with 3 finding bullets; Section 3 explains costs and Chow's rule (Equation over the outcome
  vector q, 70%/85% threshold intuition, Figure 1 example); Results = known-cost check + Findings 1-3 +
  which rule to use. Moved to appendix: known-cost table and S, rule-writer details, Q1/Q2, P1/P2, side
  comparisons. Cost table moved into Section 3 (table count unchanged). Limitations regrouped 10 -> 7.
  No result changed. Fix: worked-example expected costs were 2.13/4.83 (computed from rounded q); exact
  2.15/4.84 now in the appendix and Figure 1. `\raggedbottom` added. Body ends at the top of page 8.

- **2026-11-17: round-3 fixes (Sameer: "Do ALL the fixes and show me").**
  Spec `docs/ROUND3_SPEC.md` (53d70c4). P1 met (search-split criterion beats
  guessed costs in 10 of 12), P2 not met (6 of 12); Q1 not met (8 of 12),
  Q2 met (9 of 12), weak correlations; S1 met (8 of 8 new reader runs, seeds
  43/44 on the 4 untouched held-out pairs, caches in
  `outputs/full/extension/*/seed-4*`). Paper: abstract mentions the 3-outcome
  result, code availability URL, claim names in text, worst-10% average, P/Q/S
  results, tied minima bold. Anonymous mode still off by decision.

- **2026-11-17: readability pass, M back in Table 3 (Sameer: "Yes, do the
  readability pass and put M back in Table 3").** Table 3 = W and M for 6
  methods + interval on the 12 evaluation pairs; the best-of-5 comparison is
  text (Step 5) and Appendix (robustness). Abstract cut to the story plus
  3 numbers; Step 5 split into "Main result", "Why it works", "When to use
  the robust rule"; K2/K3, U6 and the writer-under-unknown-costs sentences
  moved to the appendix; long sentences split. Body ends on page 8.

- **2026-11-17: architecture figure (Sameer: "Draw one via TikZ and insert it
  in the paper").** `paper/fig_architecture.tex`, TikZ in the paper's fonts,
  colours from `scripts/plot_style.py`; at the top of Section 4. Figure cap
  now full (5 of 5). Conclusion lessons tightened to keep the body at 8 pages.

- **2026-11-17: round-2 review changes (Sameer: "No do not go anonymous. Do
  Steps 2,3,4,5,6,7").** Paper stays in named preprint mode. Overstated-costs
  baseline O1 declared (8d72eda) and met: box + robust beats it in 10 of 12;
  the heuristic beats guessed costs in only 6 of 12. Abstract/introduction
  now say calibrate for the decisions first, robust rule optional; Table 3 is
  held-out + fresh test only with an overstated column and the best-of-5
  reference; development block and M in a new appendix table (pre-declared
  robust-rule values); ECE folded into Table 2 to keep 6 tables; Steps 1-2
  merged and Figure OPRO moved to the appendix. Body ends on page 8.

- **2026-11-17: seaborn figure style (Sameer: "Go for seaborn").** Added
  seaborn 0.13.2 + pandas 2.3.3 as a separate Dockerfile layer (after TeX
  Live). The requirements.txt comment edit still invalidated the cache, so
  the rebuild used about 3 GB (free disk 59 -> 56 GB, above the 50 GB stop
  line; Docker build cache not pruned since it is shared). One shared style,
  `scripts/plot_style.py` (whitegrid, STIX serif to match Times, 8-9 pt at
  print size, validated palette, line styles as secondary encoding), used by
  all 4 paper figures. Figure 1 now full width. Future work moved into the
  Limitations opener to keep the body at 8 pages.

- **2026-11-17: review analyses added to the paper (Sameer: "Yes, make these").**
  Appendix D lists A1-A6; Step 5 reports Z1/Z2, the refits and the best-of-5
  reference; lesson 4 now says calibrate for the decisions first and add the
  robust rule only when the worst case matters more than the average; Z1, Z2
  in the claims table; 3 new limitations (seed spread, correction cap, Gemma 3
  VitaminC tail). Mock rebuttal updated with the actual results. Body ends on
  page 8.

- **2026-11-17: paper revision after mock reviews (writing fixes).** Sameer:
  "Do both, writing fixes first then the analyses". Table 3 now has box +
  guessed costs and 3-outcome + robust rule columns (all values exist in the
  committed CSVs; development values recomputed). Contribution reframed:
  decision-targeted calibration makes the robust rule work; box calibration
  is an instance of decision calibration + multicalibration patching and does
  not beat the 3-outcome posterior on the worst case (mean W 1.930 vs 1.911).
  Added citations hebertjohnson2018multicalibration and provost2001robust
  (checked: PMLR 80 page, arXiv 1711.08513, Crossref DOI). Figure 1 redrawn
  (`scripts/paper_opro_figure.py`); "confirmation-2" renamed "fresh test".

- **2026-11-17: paper rewrite (approved: "Yes, start the paper rewrite").**
  Title "Calibrated for Every Cost". Structure follows the 5 steps (rule easy ->
  calibration decides -> costs unknown -> robust rule fails -> box
  calibration). Figure F8 added in place of the cost sweep (cap kept: 4
  figures, 6 tables). Every number in Table 3 is recomputed and checked
  against the committed CSVs by `scripts/paper_unknown_costs.py`; the
  development robust-rule column differs from the V study by up to 0.18
  because the cost search resolves near ties differently (stated as a
  limitation). 7 new citations checked against arXiv.

- **2026-11-17: box calibration (K1-K4), scope check passed and added.**
  Sentence and literature in `docs/BOX_CALIBRATION_SPEC.md`: decision
  calibration / omniprediction exist as theory; no LLM work calibrates for a
  cost family or uses 3 actions with an exact optimum (searched 2026-11-17:
  BAS 2604.03216, CIC 2607.04430, ticket abstention 2610.31657). Evidentiary
  work: the method that answers the U/V finding (robustness fails where
  calibration fails). Claims on 6 held-out pairs; new OLMo 2/Granite readers
  on BANKING77-OOS and VitaminC. Certificate dropped before running (too
  loose at these sample sizes). Clarification/VoI direction rejected
  (crowded: Ask2Decide 2611.13015, RegretBench, 2606.03135, 2608.24087).

- **2026-11-16: unknown-costs study (U1-U6).** Approved by Sameer ("Do
  these and run these"). Spec and bars committed before code
  (b2f93fe); Part C's GPU prompt variant skipped (Moon 2611.14661 covers it).
  Code: `src/method/robust.py`, `scripts/robust_costs.py`, `objective`/`goal`
  passthrough in `discover` and `run_search` (defaults unchanged). Results
  reported to Sameer; no action taken on them.
- **2026-11-16 — Scope check (literature only, nothing built): new premise ideas 1 (decision gap) and 2 (cost-robust posterior).**
  - Idea 1, "LLMs know they are unsure but do not act on it": largely covered. RiskEval (Wang et al., arXiv 2601.07767,
    EMNLP 2026: regret vs optimal threshold on own verbal confidence, post-hoc threshold fixes it); Moon (arXiv 2611.14661,
    Nov 2026: open 3-8B models ignore stated thresholds even when given P(correct)); Kumaran et al. (Nature Mach. Intell.
    2026: confidence causally drives abstention, mediation 67% confidence / 26% policy). Left open: 3 actions incl. ask,
    cost-unit split against an exact optimum. Default: supporting analysis only, not a headline.
  - Idea 2, one posterior / decisions under unknown costs: theory exists (omnipredictors, Gopalan et al. ITCS 2022;
    U-calibration, Kleinberg et al. COLT 2023; decision calibration, Zhao et al. 2021; CDL, Hu & Wu FOCS 2024;
    Gamma-minimax regret classifiers, Alaiz-Rodriguez et al. JMLR 2007). LLM side: BAS (arXiv 2604.03216) aggregates
    answer/abstain utility over thresholds (2 actions, evaluation metric only); Detommaso et al. ICML 2024 multicalibrate
    LLM confidence (no costs). No work found on exact robust (minimax-regret) answer/ask/abstain rules for LLMs under
    cost ranges. Proposed as the new headline, pending Sameer's go and a declared spec.
- **2026-11-16 — Paper rewritten lean** (Sameer: "lean, talk about what worked for us and what we did finally").
  Body now covers the final method (v3) and results that held: C4 + harder searches (X1, X2, X6), C8 + outside
  methods (E1-E3, new "Outside best" column in tab:main), calibration (C1, R1/R2, X7, X4b, X8, X9), deployment
  (L1, I1, handoff budget, X5 as "overstate error costs"). Cut from the body: v1/v2 iteration narrative and
  Appendix A history, decision calibration v4 (§5.4), FEVER label-noise and weak-posterior analysis sections,
  1B-writer investigation, X3, X4a. Honesty kept: every pre-declared claim (C, L, R, D, G, E, I, X), met or not,
  is in tab:claims; Limitations names the posterior's failures (C2, C3 PubMedQA, OLMo PubMedQA harm), the 3
  calibration-selection attempts that failed (D1, G, X4a), cost sensitivity (X5), FEVER label noise, development
  on the original test set, and the post-hoc FEVER review cost. 3 references added (Sadinle 2019, Angelopoulos
  2024, Abbasi Yadkori 2024; checked against Crossref/arXiv). Body about 6.5 pages.
- **2026-11-16 — X1-X9 written into the paper** (Sameer asked). No new figure or table (FIGURES.md cap):
  prose in §5.1 (harder searches: X1, X2, X6), §5.2 (X3), new §5.4 (X4, X7, X8, X9) and §5.5 (X5, misstated
  costs), rows X1-X9 in tab:claims, BANKING77-OOS and VitaminC rows in tab:setup, 3 references from the ACL
  Anthology (Casanueva 2020, Zhang 2022, Schuster 2021), licences in Ethics. Numbers read from
  outputs/results/extension_*.csv. Body grew from about 7 to about 8.8 pages.
- **2026-11-15 — Scope check: extension items X1-X9 requested by Sameer ("Run ALL of these")** (`docs/EXTENSION_SPEC.md`).
  Added after a literature search: X1 raw-signal rule search (answers M1), X2 cost settings where a constant rule fails,
  X3 tuned P(True) threshold (M3), X4 CLINC150 domain shift (Kamath et al. 2020 closest; none selects calibrators by
  cost), X5 misstated costs, X6 rule transfer, X7 Gemma 3 reader size, X8 Banking77-OOS (ID-OOS null), X9 VitaminC
  (evidence-relative NEI; answers M5; CC BY-SA 3.0). SQuAD 2.0 rejected for X9: span answers do not fit a fixed label set.
  All bars declared before any result.
- **2026-11-15 — Scope check: revision work packages 1, 3, 4 approved by Sameer** (`docs/REVISION_SPEC.md`).
  WP1 decision-regret diagnostics (added: no prior work tests whether a calibration metric predicts LLM decision regret;
  closest Zhao et al. 2021, RiskEval arXiv 2601.07767, UCCI arXiv 2605.18796). WP3 external baselines (added: conformal
  menu, conformal abstention, learned calibrator; answers review point M4). WP4 calls per input (added: practical, low
  novelty). Deferred: raw-signal rule search (WP2), Banking77-OOS (WP5). Rejected: multi-turn clarification (crowded:
  SAGE-Agent ACL 2026 Findings, information-gain clarification, Bayesian self-escalation). Bars G1-G3, E1-E3, I1-I2
  declared before any result.
- **2026-11-15 — Step 3 (second FEVER NEI annotator) dropped** by Sameer: Sawgat will not label. The FEVER label check stays
  1-annotator (Claude), disclosed as indicative in the paper. v4 written into the paper as a pre-registered negative result
  (§5.4, D1–D4 rows in tab:claims), as recommended; v3 remains the method. CLINC150 (CC BY 3.0, LICENSE file) and FEVER
  (Wikipedia terms, else CC BY-SA 3.0, fever.ai licence page) licences verified and stated in the Ethics section.
- **2026-11-15 — Scope check: 4 improvements approved by Sameer** (`docs/IMPROVEMENTS_SPEC.md`)
  - Added: (1) decision-relevant calibration v4 on a fresh confirmation-2 set (an instance of decision
    calibration, Zhao et al. NeurIPS 2021, cited; motivated by a search-split-only diagnostic); (2) cost
    decomposition, a view of T4; (3) a blind second annotator (Sawgat) for the FEVER NEI check;
    (4) the cost sweep extended to all 9 pairs (F4 widened, no new figure).
  - Rejected: public release of cached signals (Sameer: not now).
  - All bars (D1 to D4, R1, R2) declared in the spec before any result.
- **2026-11-15 — Full paper draft written** (`paper/main.tex`, 11 pages: about 7 of body, then
  Limitations, Ethics, references and Appendices A to E). Written to docs/AUTHOR_WRITING_STYLE.md with
  every number re-read from outputs/results/. It uses figures F3, F6 and F7, and tables built from T2,
  T3 and T4, plus descriptive tables (setup, claims, costs). Still open: affiliations and emails, the
  CLINC150 and FEVER licences, and a pipeline figure, which is not in docs/FIGURES.md and needs an OK.
- **2026-11-15 — Literature review and reference check** (`docs/LITERATURE_REVIEW.md`)
  - All 11 starter references verified and completed; 42 added (53), then
    trimmed to 36 with Sameer's OK (17 kept in paper/references_reserve.bib),
    all cited, 0 BibTeX warnings. Authors set to MD Sameer Iqbal Chowdhury
    and Sawgat Ahmed Shuvo.
  - Outline corrections: the BOPRO "random beat OPRO" note was wrong; the
    Plaut "20 labels" note is not in the abstract.
  - Novelty re-check: 2 new close preprints (Moon 2026, Gupta 2026) calibrate
    LLM confidence and threshold by cost, but neither searches for a rule,
    has an ask action, or benchmarks against Chow's optimum. The closing claim
    holds, more narrowly.

- **2026-11-14 — Scope check: third dataset PubMedQA added** (`docs/PUBMEDQA_SPEC.md`)
  - Sameer chose PubMedQA (PQA-L, MIT, pinned `1cbae8e`) over Banking77 with
    held-out intents, or both, to answer "only two datasets" with a
    different, high-stakes domain and expert labels.
  - The frozen v3 recipe, FEVER's costs, the largest writer only, all three
    families. Claims C1, C2, C3 existence, C4, C8, L1-P, B1-P and B2-P,
    declared before any run.
  - Literature: PubMedQA is a standard LLM QA benchmark. Using it for
    cost-sensitive abstention with a known optimum was not found.
  - Code: `--third pubmedqa`; PubMedQA prompt branches (FEVER's prompts
    untouched); whole-word label matching for its no-null ablation; the
    report runs on the datasets present.

- **2026-11-14 — Scope check: handoff-budget experiment added** (`docs/HANDOFF_BUDGET_SPEC.md`)
  - Claims, declared before any run:
    - B1: online, the budget-priced Chow threshold is within 5% of the
      offline budget optimum in all 18 cells.
    - B2: calibrated is better than uncalibrated in all 18 cells.
  - Literature: budgeted deferral is studied (Lykouris & Weng 2024; online
    deferral under budget, arXiv 2409.20489; DeCCaF, arXiv 2403.06906), and a
    priced threshold is a known solution. The contribution is the test on
    LLM confidence signals across three families, not a new method.
  - Evidentiary work: the "adaptive cost" version of the reframed claim,
    with realistic limited human review. CPU only, cached outputs. Sameer
    asked for it (2026-11-14).

- **2026-11-14 — Scope check: label-budget experiment added** (`docs/LABEL_BUDGET_SPEC.md`)
  - Claim L1, declared before any run: refitting the v3 calibration on 100
    random calibration rows keeps >= 90% of the full-calibration improvement
    over always-answer (mean of 50 draws) in all 6 family × dataset cells.
  - Literature: scaling calibrators are sample-efficient in theory (Kumar et
    al., 2019); one LLM study set an abstention threshold from 20 labels
    (Plaut et al., 2024). No label-budget study of Chow decisions on fused
    LLM signals across families was found. The gap is modest.
  - Evidentiary work: it tests the practical side of the reframed claim
    (calibration, not the rule, does the work). It costs nothing: CPU refits
    on cached outputs only. Sameer asked for it (2026-11-14).

- **2026-11-13 — Replication: out-of-list samples cast no vote (Sameer's decision); Granite chat templates**
  - OLMo-2-32B, CLINC150 row `clinc150:train:5020`: 1 of 8 constrained samples
    came out as "remindezone" (tokens `rem·ind·ez·on·e`, the start of "reminder"
    plus the end of "timezone"), although the JSON enum forbids it. It
    reproduces deterministically: vLLM 0.12 constrained decoding with n > 1,
    not our code. The reader crashed at that row.
  - Sameer chose: such a sample is dropped and q is computed over the valid
    samples (`valid_samples` in `src/signals/reader.py`, applied to the v1
    votes and the v3 tries). Every dropped sample is counted (`invalid` in the
    cache) and is reported per family. Gemma never produced one, so its
    results are unchanged. Rejected alternative: switching to the `guidance`
    decoding backend, which would redo every cached row and differ from Gemma.
  - Granite 4.0 ships its chat template as `chat_template.jinja`, which
    `scripts/download_models.py` did not fetch; `*.jinja` was added. No Gemma
    or OLMo 2 checkpoint has such a file, so their earlier runs were unaffected.

- **2026-11-12 — Scope check: structured-cost experiment (H3) rejected; cross-family replication drafted**
  - H3 ("under non-threshold cost structures the 27B writer beats
    budget-matched random/evolutionary search by >= 0.05 S") was checked on
    the search split before any run (`docs/STRUCTURED_COSTS_SPEC.md`,
    `outputs/results/decision_headroom.csv`). A 3-threshold grid reaches S
    0.96-0.98 of a* under v3, routing and 20:1 / 40:1 domain-stakes costs,
    so the bar is unreachable by construction. **Not built.** Kept as
    evidence for the reframe: the posterior, not the rule, is what matters.
  - Literature: no benchmark of LLM rule writers against a known Chow
    optimum under example-dependent costs found. Closest: Charoenphakdee et
    al. (ICML 2021); BOPRO (ICLR 2025: OPRO below random search); 2026
    budget-matched HPO preprints (classical >= LLM; LLM gain = warm start).
  - Replication across non-Chinese open-weight families drafted for
    approval (`docs/REPLICATION_SPEC.md`): OLMo 2 (1B / 7B / 32B) and
    Granite 4.0 (1B / 3B / 32B-A9B) on the confirmation manifests.
    Llama 3.2 (gated, no ~27B), Mistral (separate tokenizer path) and
    Phi-4-mini (no size ladder) were not chosen.

- **2026-11-12 — Small-writer diagnostic (exploratory, Sameer: "try option a")**
  (`scripts/diagnose_small_writer.py`). Question: can the 1B rule writer
  close the gap to a* if the search loop helps it, without training? Under
  full-v3 all 5 1B seeds (and 4 of 5 4B seeds) stopped at "always abstain"
  on CLINC150.
  - Arms: 30 mechanical one-clause seed rules (each feature at its
    search-split median × action × default; no hand-derived thresholds), and
    32 candidates per round with no seeds. 5 seeds, 50 rounds each.
  - Scope check: RL was considered and not adopted (AGENTS.md hard rule;
    training on the scored landscape would teach the answer, and RL inside
    LLM search loops is published work). This diagnostic is not a claim,
    changes no study search (`seeds` defaults to none), and scores on the
    original test split; the confirmation set stays closed.
  - **Result** (`outputs/results/diagnostic_small_writer.csv`): no. Wide
    (32 candidates): all 5 seeds stay at "always abstain" (test S 0.673);
    the best rule the 1B itself wrote scores 4.30, no better than always
    answering. Seeded: all 5 seeds end on a seed rule ("abstain if
    p_null >= 0.001, else act", test S 0.998); the 1B's best own proposal
    (1.513) is worse than that seed (1.475) and never improves after round 1.
    The 1B can copy a scored rule but not search; the median seed alone
    matches the 27B (test 1.314 vs 1.323-1.565).

- **2026-11-12 — Confirmation run complete; claims reported, not acted on**
  (`docs/CONFIRMATION_SPEC.md`, `outputs/results/confirm/full-v3/`). Sameer
  chose full-v3 as the method; fresh test rows (CLINC150 901, FEVER 1,800),
  everything else frozen. Calibration/search rows and combination weights
  verified identical to full-v3 before the report.
  - **Met:** C1 (0.67 / 0.84), C3 existence (0.60 / 0.42), C4 (S 0.98 /
    1.01), C5 (0.43), C6 (0.303 [0.282, 0.318]), C8 CLINC150 (0.57),
    C2 FEVER (+0.051 / +0.141 / +0.049).
  - **Not met:** C2 CLINC150: vs P(True) +0.021 (bar +0.03; p_BH 0.005),
    so C7 fails too. C8 FEVER 0.026 [−0.08, 0.11]. C3 identity not run.
  - Not a claim: the search-selected P(True) threshold is cheaper than a*
    on FEVER (1.832 vs 2.128; CI of a*'s reduction [−0.29, −0.06]) and on
    CLINC150, not significantly (1.341 vs 1.414). On the original test a*
    beat it on CLINC150 (1.306 vs 1.373).
  - a* answers 63% of CLINC150 (88.1% accurate) and 53% of FEVER (80.7%).

- **2026-11-12 — full-v3 complete; claims reported, not acted on**
  (`outputs/results/full-v3/`). **Met:** C1, C2 on both datasets, C3
  existence, C4, C5, C6, C7, C8 on CLINC150. **Not met:** C3 identity
  (0.107), C8 on FEVER (0.112 [0.019, 0.206]).
  - C2 (full vs each single signal): CLINC150 +0.072 verbalized, +0.193
    self-consistency, +0.035 P(True); FEVER +0.044 / +0.138 / +0.063.
  - a* answers 61% of CLINC150 test items (89.5% accurate) and 53% of FEVER
    (82.9%). It is the cheapest decision method on CLINC150 (1.306 vs
    P(True) threshold 1.373 and pool only 1.414). On FEVER P(True) adds
    nothing (fit weight 0.004; a* 1.943 vs pool only 1.947).
  - C6: 27B − 1B = 0.302 [0.275, 0.322]. C4 S = 0.975 CLINC150, 1.000
    FEVER.
  - Near-OOS: near-null cost 4.80 (v1 1.75, v2 5.41); null-detection AUROC
    0.78 (v1 0.56, v2 0.70).
  - End-to-end latency 0.55 s (v1 0.80 s): one n-try call replaces two.
  - Caveat: C1's "before" is the uncalibrated pool (ECE 0.127), not v1's
    fused posterior (0.302).
  - The first v3 launch failed on a 0/0 before writing any output; the pool
    is now smoothed (7d225fc).

- **2026-11-12 — full-v3 approved and built** (`docs/FULL_V3_SPEC.md`).
  The posterior is an option-B opinion pool over 8 label+confidence tries,
  plus P(True) on its answer, combined by a two-feature logistic fit on the
  calibration split. Costs and searches are as v2. Scope check: (1)
  falsifiable: the v3 posterior ranks answers better than any single signal
  (C2) and lets a* answer selectively. (2) Literature: confidence-weighted
  self-consistency is established (CISC, Taubenfeld et al., Findings of
  ACL 2025); v3 uses a linear opinion pool, which keeps absolute
  confidence, and claims no novelty. (3) Evidentiary work: it targets the
  diagnosed C2 failure. Third post-hoc protocol. The stopping rule is
  still open with Sameer.

- **2026-11-12 — Exploratory diagnostic: option B opinion pool** (Sameer's
  idea; `scripts/diagnose_opinion_pool.py`,
  `outputs/results/diagnostic_opinion_pool.csv`). Each of 8 tries returns
  label + confidence, and p is the mean of the per-try distributions.
  Search split only; no test items were generated or read. CLINC150:
  answer accuracy 0.773 (v1 fused 0.645, verbalized-only 0.753),
  correctness AUROC 0.838 [0.80, 0.88] vs verbalized-only 0.783 and v1 fused
  0.666; P(True) on v1's answer scores 0.892, but on a less accurate answer
  set. FEVER: AUROC 0.666 [0.62, 0.71], the best of the four signals
  (verbalized 0.630, P(True) 0.581, v1 fused 0.528). Plateaus remain:
  68% of CLINC150 and 57% of FEVER items share one pooled value. Each
  signal is scored on its own answers, and there is no paired test. Not a
  claim; it informs whether to propose a v3.
  **Paired follow-up** (`diagnostic_opinion_pool_paired.csv`; every signal
  scores option B's answer, DeLong, BH over 10 tests): option B beats
  verbalized-only on both datasets (CLINC150 +0.057, p 0.0005; FEVER +0.029,
  p 0.010) and v1 fused (+0.235 / +0.132). On items where B and v1 answer
  alike: vs P(True), CLINC150 −0.010 (p 0.68, tie), FEVER +0.079 (p 0.007).

- **2026-11-12 — full-v2 complete; claims reported, not acted on**
  (`outputs/results/full-v2/`). a* now answers 52% of CLINC150 test items
  (84% accurate) and 38% of FEVER (81%). Met: C1, C3 existence, C4, C5, C6
  (27B − 1B = 0.169 [0.161, 0.177]), C8 CLINC150 (0.438). Not met: C2 (full
  0.825 vs verbalized-only 0.861 and P(True) 0.829 on CLINC150), C3
  identity, C7, C8 FEVER (0.053 [−0.03, 0.14]). Caveats: S > 1 (1.014
  CLINC150, 1.007 FEVER), i.e. the found rules beat a* on test, so a* is
  optimal only under its own posterior; a* on verbalized-only is still
  cheaper on CLINC150 (1.44 vs 1.80); the near-OOS near-null slice cost
  rose from 1.75 to 5.41, while its null-detection AUROC rose from 0.56 to
  0.70. P(True) adds about 0.04 s per item (end to end 0.93 s). The claim
  printout crashed on a NumPy bool after every file had been written; it is
  fixed.

- **2026-11-12 — full-v2 approved and built** (`docs/FULL_V2_SPEC.md`). Sameer
  approved u = 2 (an extra cost for asking or deferring when the top answer
  was right), a posterior whose top-answer mass is calibrated P(True), and
  the GPU run. Why: under full-v1, a* never answers, because 58% of
  CLINC150 and 75% of FEVER items share one top probability. Scope check:
  (1) falsifiable: with a posterior that separates items, a* answers on some
  test items and C4/C6 test a non-trivial optimum. (2) Literature: combining
  P(True) with other confidence signals is established (Kadavath et al.
  2022; DINCO; agreement-weighted confidence), and so is costing
  clarification questions (value-of-information work, RegretBench); v2
  claims no novelty for either. (3) Evidentiary work: C4/C6 under v1 were
  tested against a trivial "always ask" optimum. Post hoc relative to v1;
  reported next to v1, thresholds unchanged.

- **2026-11-11 — full-v1 complete; claims reported, not acted on.** C1, C3
  existence, C4, C5, C8 (CLINC150) meet their bars; C2, C3 identity, C6, C7,
  C8 (FEVER) do not. Open for Sameer: a* never answers on either dataset;
  P(True) thresholding (1.652) and a* on verbalized-only (1.516) beat full
  a* (1.762) on CLINC150 test cost, i.e. the fused posterior is the weak
  link. Still not done: FEVER NEI hand-check (50 items). The raw signal cache
  (`outputs/full/full-v1/signals`, 115 MB) is on disk, not committed.

- **2026-11-11 — Truncated rule-search candidate counts as invalid.** The
  first launch finished all three reader passes, then the 1B search aborted
  in round 1: one of its 8 samples hit `max_tokens` (512), and the strict
  "no repaired response" check ended both lanes (27B CLINC150 seed 42 had 39
  rounds checkpointed; they resume). Search now drops a truncated sample and
  counts it in the round's `invalid`, like any other invalid rule (255f566).
  Reader passes keep the strict check. Not a scope or threshold change; the
  invalid counts per round are in the checkpoints and should be reported.

- **2026-11-11 — C3 grades for all 4,500 CLINC150 in-scope test items
  committed** (`outputs/review/clinc150_test_grades.csv`), before any
  full-study reader output was opened. 1,050 carry their pilot grades; 3,450
  were graded now (Claude, AI annotation; a grade-0 row not otherwise noted
  carries a standard reason). A first strict pass gave 2.3% ambiguous vs the
  pilot pass's 9.1%; to keep one standard, the pilot's conventions were
  re-applied (a near-neighbour intent sharing the request's wording counts as
  grade 1, e.g. account hold → freeze_account, trip time → traffic, "what do
  I need to make X" → recipe), giving 6.8%. The residual gap is a known
  annotator-drift limitation, to be reported with C3. Totals: grade 0 4,148,
  grade 1 308, grade 2 21, excluded (suspected label error) 23. No kappa
  (dropped by Sameer 2026-11-11).

- **2026-11-11 — Phase 1 go (Sameer), with three instructions:** (1) grade
  ALL CLINC150 in-scope test items for C3 (about 4,500; Claude, AI
  annotation, disclosed), not a subset; (2) drop the inter-annotator kappa
  for now (report as a limitation); (3) the proposal is done, no further
  proposal work. Config gates flipped (`phase: 1`). Full-study details that
  METHODOLOGY leaves open, fixed now, before any full-study inference
  (`configs/*.yaml` `full_study` blocks):
  - FEVER "1,800 / 600 / 600" read as 600 calibration / 600 search / 1,800
    test (test largest, as for CLINC150), stratified by label. Sample
    excludes repeated claim texts, empty-evidence claims and the 875 pilot
    review candidates (examined during development).
  - CLINC150 test is the official 5,500 in full; items graded "exclude"
    (suspected label error) stay in every cost/calibration metric and are
    left out of C3 only. The 1,052 in-scope test items graded during the
    pilot keep their grades (same rubric, same annotator).
  - C3 grading is done before any full-study reader output is opened;
    reader runs may proceed in parallel, but no test-set reader output is
    inspected until the grade file is committed.
  - C2 AUROC: one shared target, whether the full method's top answer is
    correct; each signal scores that same answer (full: its probability;
    self-consistency-only: its vote share; verbalized-only: the stated
    confidence if the verbal label is that answer, else (1 − c)/(K − 1)).
    Paired DeLong test, Benjamini-Hochberg across the pre-declared tests.
  - Symmetric cost setting: every cost = 1. Rule writer on the symmetric and
    `C_ask = 2` settings: 27B, the same 5 seeds.
  - "Minus null-option" ablation: one extra reader call per test item
    (8 samples, label list without the null option, unconstrained text);
    a sample matching no label counts as null (the post-hoc string-absence
    check). P(True) (Kadavath et al. 2022): one extra call per test item,
    next-token probability of "True" vs "False" for the full method's top
    answer.
  - Rule writer seeds: model sampling seed = each of 42–46.

- **2026-11-11 — C6 reads 27B vs 1B (Sameer).** The pre-declared C6 named
  "8B" because Llama-3.1-8B was the largest rule writer; the Gemma ladder
  (`phase0-v4`) was chosen before any Gemma result, and 27B is its largest.
  Threshold, seeds and CI rule are unchanged. Disclosure: this was confirmed
  after the single-seed v5 pilot had shown 27B leaving the seed and 1B not.
- **2026-11-11 — Full-study compute estimate filled in** (METHODOLOGY §10,
  gate item b), from the frozen v5 timings: ≈ 4.2 h reader + ≈ 2.7 h search
  (upper bound; 8-candidate factor unmeasured) ≈ 7 h on both GPUs.

- **2026-11-11 — APPROVED by Sameer and implemented (Phase 1 only; not run
  on the pilot): 8 candidate rules per OPRO round** (`configs/model.yaml`
  `search.candidates_per_round: 8`, enforced by `validate_config`). Scope check:
  (1) *Claim:* sampling k=8 candidate rules per round instead of 1 makes each
  rule writer score several distinct rules per round, so C6 measures search
  ability rather than whether a model repeats itself. (2) *Literature:* this
  is standard OPRO, not new technique: Yang et al. (ICLR 2024) generate up to
  8 solutions per optimization step (Fig. 1 caption, arXiv 2309.03409); our
  k=1 was the departure. (3) *Evidentiary work:* in the v5 pilot, 1B and 4B
  returned the identical rule in all 10 rounds on both datasets although
  each round uses a new seed (`seed + round`) at temperature 0.6; with one
  sample per round they never explored, so the C6 contrast (S(27B) − S(1B))
  would partly measure repetition. (4) *Cost:* scoring is cache arithmetic
  (zero reader calls); generation is one `n=8` call per round, about 8x the
  v5 rule-writer tokens (~2 s per round at k=1), negligible next to the
  reader stage. *Specification if approved:* each round draws `n=8` samples
  (seed `seed + round`), validates and scores all, appends every valid one to
  the history (an invalid one is logged and skipped), and the scoreboard
  stays the 10 best unique rules. Rounds stay 50 (full study), seeds 5.
  Report the number of distinct rules scored per search as a diagnostic.
  Must be frozen in `docs/PILOT_PROTOCOL.md`/METHODOLOGY before any Phase 1
  run. *Rejected alternatives:* raising temperature above 0.6 (pre-declared
  in METHODOLOGY §4, would change every model at once); a "do not repeat
  scoreboard rules" instruction (prompt engineering without literature
  support); re-running the pilot with k=8 (Phase 0 is frozen).
- **2026-11-11 — Phase 0 frozen at `phase0-v5` (Sameer).** Five protocol
  versions have used the same calibration/search rows; further changes after
  seeing results would weaken the pilot as evidence. Remaining weaknesses
  (CLINC150 overfitting, 1B/4B repetition, weak C3 identity, a* never
  answering) are reported, not fixed. Fixing CLINC150 overfitting with a
  larger search split was not pursued: the full study's 550-row search
  split and 5 seeds already address it as designed.

- **2026-11-10 — OPRO prompt shows feature quantiles (`phase0-v5`, Sameer
  approved after the v4 pilot).** Scope check: (1) Claim: telling proposers
  the observed range of each feature lets them propose thresholds that can
  fire, without changing the optimum. (2) OPRO's meta-prompt carries a task
  description by design (Yang et al. 2023); summary statistics of the
  scored data are within that, not new technique. (3) Does evidentiary work
  for C4/C6: in v4 no search could leave the seed, so C4/C6 measured
  nothing about discovery. Added. Rejected with it: changing smoothing/tau
  (the 0.71/0.61 ceiling is accurate calibration) and changing costs after
  seeing that a* never answers (post-hoc). Caveat: the v4 evaluation split
  is reused and its v4 results have been seen; v5 uses only search-split
  data in the prompt.

- **2026-11-10 — Unseen evaluation split for the Gemma pilot (option 3,
  Sameer).** The v2/v3 evaluation items were examined during development.
  Calibration/search rows are kept; 70 new evaluation rows per dataset come
  only from never-used reviewed candidates. Pools extended in the seeded
  orders: CLINC150 to 1,150 candidates (21 new ambiguous), FEVER to 875
  (23 new ambiguous, 22 new NEI; NEI pool extended with `--null`). New
  suspected label errors excluded: 4 CLINC150, 3 FEVER. Both manifests are
  now committed, since rebuilding from a grown pool would draw a different
  sample. Rejected: a fully fresh 200-item sample (about 1,250 more labels).
- **2026-11-10 — Model ladder switched to Gemma 3 1B / 4B / 27B
  (`phase0-v4`; Sameer chose it after the v2/v3 pilots).** Scope check: (1)
  *Claim:* a reader strong enough that a* sometimes answers makes C4
  informative (in v2/v3 a* never answered and the always-ASK seed scored
  S ≈ 0.99). (2) *Literature:* a model swap, not a new technique; no new
  claim. (3) *Evidentiary work:* needed for C4 and C6 to measure anything. (4)
  Added, because the v3 pilot showed C4 is otherwise uninformative. *Why
  Gemma 3:* no Llama text model sits between 8B and 70B; Gemma 3 has its own
  1B/4B/12B/27B ladder, so "one family, reader = largest writer" holds;
  Google is not a Chinese-origin developer; vLLM 0.12 supports Gemma 3 (not
  Gemma 4); the RedHatAI FP8 checkpoints are ungated. 27B over 12B for a
  real accuracy step while staying mid-size (about 28 GB of one 96 GB GPU).
  *Changed:* reader and writers, the config validator's allowed checkpoints,
  METHODOLOGY §3/§4/§6/§10 text. *Unchanged:* thresholds, costs, prompts
  (v3), data. Licence: RedHatAI lists apache-2.0, but the upstream Google
  weights are under the Gemma Terms of Use; follow the upstream terms.

- **2026-11-10 — `phase0-v3` reader fixes (Sameer approved A, B, D; after
  the v2 pilot, before the full study).** Reworded the confidence question
  and ignore a stated confidence of 0 (v2 zeroed CLINC150 null votes); one
  train example per CLINC150 intent in the prompt (METHODOLOGY §4 remedy,
  v2 accuracy 0.47). Re-run the pilot to check. Costs left unchanged on
  purpose: they were fixed pre-result, so changing them now would be tuning
  to the data. No threshold or claim changed.

- **2026-11-10 — `phase0-v2` implementation choices (pre-result, no claim or
  threshold changed).** (1) FEVER has only `C_defer` = 2 specified; its
  wrong / wrong-null / missed costs reuse the CLINC150 values (10 / 15 / 3).
  (2) Stated confidence scales the label the model names, as in v1; the
  proposal's Eq. 2 says "the top label", which is the same label whenever the
  model names its top-voted label. (3) OPRO keeps scoring rules by
  posterior-expected cost on search rows (label-free, as v1); S, C8 and the
  grid baselines use realized evaluation cost. (4) The prompted baseline's
  ASK is charged with the posterior's top-2 menu. (5) Confidence is asked on
  a 0-100 integer scale (METHODOLOGY §4). (6) CLINC150 domains come from the
  official `domains.json` at the pinned oos-eval revision. (7) k = 3 menu,
  FEVER reweighting and the near-OOS test stay full-study only.

- **2026-11-10 — Pilot decisions by Sameer (pre-result).** (1) Posterior
  smoothing: additive alpha = 0.01, as in the proposal (Eq. 3), replacing the
  `phase0-v1` 1e-8 floor. (2) Pilot data: 200 CLINC150 + 200 FEVER, 60/70/70,
  per METHODOLOGY §3. (3) Sawgat signed off `docs/ANNOTATION_RUBRIC.md`;
  costs confirmed: CLINC150 ASK 1 / 4 / 2, FEVER `C_defer` = 2. (4) The agent
  (Claude, a hosted model) labels all candidates instead of the human
  annotators. This changes "human ambiguity labels" (METHODOLOGY §6) to AI
  labels; the annotator is independent of the Llama reader, so C3 remains
  well-defined, but the report must disclose it. The "no hosted APIs" rule is
  read as covering inference only, with Sameer's agreement. (5) Option (b):
  the agent also labels the 100 double-labeling rows, so no inter-annotator
  kappa is measured; the report states that agreement was not measured.
  No threshold or claim changed.
- **2026-11-10 — FEVER evidence source and empty-evidence rule (pre-result).**
  Evidence is Nie et al. (2019) NLI-FEVER dev: one sentence-retrieval run for
  every claim, labels hidden, as METHODOLOGY §6 specifies. The original
  Dropbox release is deleted; the files come from the Hugging Face mirror
  `pietrolesci/nli_fever` at revision `1eddac6` (format conversion of the same
  release, label-checked against FEVER), committed with its sha256. All 300
  candidate claims match FEVER text exactly. Retrieval returned empty
  evidence for 16.7% of NEI dev claims vs. 4.1% SUPPORTS and 6.0% REFUTES, so
  an empty passage would leak the label; rows with empty evidence are
  excluded regardless of label. Added `pyarrow==21.0.0` to read the release.

- **2026-11-10 — Rule searches run in parallel on both GPUs (user decision).**
  `scripts/run_pilot.sh` runs the 8B search on GPU 1 and the 1B then 3B on
  GPU 0 at the same time. Each search writes its own files and records its
  own time, so per-model timings stay comparable; total wall-clock for (b) in
  METHODOLOGY §3 is now the longer lane, not the sum. Concurrent runs may add
  minor CPU contention to per-model times. No threshold or claim changed.
  The reader stage is also split: CLINC150 on GPU 0, FEVER on GPU 1, via
  `pilot.py reader --dataset`. Each process loads the reader once, so
  `reader_initialization_seconds` is now per dataset (two loads in total).
  Provenance is written once before the parallel lanes start, so concurrent
  processes never race on creating it.

- **2026-11-10 — Moved to a dual-GPU PC (no scope change).** Hardware is now
  2x RTX PRO 6000 Blackwell (96 GB each), same sm_120 architecture as the
  RTX 5080, so the vLLM 0.12.0 image is kept. User requires both GPUs be used;
  recorded as an `AGENTS.md` hard rule. Hardware references in `AGENTS.md`,
  `README.md` and `docs/METHODOLOGY.md` §3/§8/§10 updated; no threshold, model,
  dataset or claim changed. Past RTX 5080 entries are kept as history.
  `CLAUDE.md` now imports `AGENTS.md`, since Claude Code stopped loading
  `AGENTS.md` once `CLAUDE.md` existed.

- **2026-11-10 — code-review-graph dev tooling committed (no scope change).**
  Operational only; developer tooling for code navigation, not part of the
  method, so the Scope Discipline check does not apply. Adds `.mcp.json`,
  `.claude/` (hooks, skills), `CLAUDE.md` (graph instructions only; project
  rules stay in `AGENTS.md`), and ignores `.code-review-graph/`. The CLI runs
  on the host via `uv tool install code-review-graph`; nothing in the
  experiment pipeline depends on it.

- **2026-11-10 — Portable setup via git, not an archive (no scope change).**
  Operational only; no technique, dataset, config, or claim added, so the
  Scope Discipline check does not apply. The 24.5 GB ZIP restore was dropped;
  a fresh clone now rebuilds the image from the Dockerfile and re-downloads
  models at their pinned revisions. Raw datasets are committed (not
  re-downloaded) because the FEVER source URL is mutable and byte-identical
  inputs matter for fingerprints. Model weights and `papers/` stay out of git.

- **2026-10-30 — Graded ambiguity annotation operationalized (pre-result, no labels exist).**
  Implements `docs/METHODOLOGY.md` §6 (3 grades, confusable sets, 100 double-
  labeled, weighted kappa); no technique, dataset, or claim added. Choices:
  grade 1 = exactly one confusable label, grade 2 = two or more (a null reading
  counts); confusable sets exclude the gold label; pilot stratum `ambiguous` =
  grade 1 or 2, `unambiguous` = grade 0; double-labeled subset = 100 seeded
  non-null CLINC150 candidates (null items take no grade); **linear** kappa
  weights, fixed before any labels exist. C3 identity in the pilot runner now
  uses the grade on in-scope items, matching the §5 definition (previously a
  binary stratum over all items — a code/spec mismatch, not a threshold change).

- **2026-10-29 — Replace all Qwen models with Meta Llama (course rule, pre-result).**
  The course ruled out Chinese-origin open-weight models. User chose the
  Llama 3 family. Reader: Llama-3.1-8B-Instruct; rule writers: Llama-3.2-1B,
  Llama-3.2-3B, Llama-3.1-8B (the reader). All RedHatAI FP8 at pinned SHAs.
  *Reason:* the only non-Chinese family with three instruct sizes (1/3/8B) that
  all fit one 16 GB GPU in FP8, preserving the one-family size ladder for C6 and
  keeping the largest writer = reader; mature vLLM support; widely used in
  calibration studies. *Changed:* full-study ladder 4 sizes → 3 (no 4B-class
  Llama); C6 compares 1B vs. 8B instead of 0.6B vs. 8B (same threshold);
  thinking-mode setting removed (Llama has none); chat-template date pinned;
  vLLM reads the FP8 format from the checkpoint instead of a forced
  `quantization` argument; validation rejects non-Llama checkpoints.
  *Considered:* Ministral 3 (3B/8B; 14B does not fit), Gemma 3 (12B leaves
  almost no KV cache, 4B too weak as reader), Granite 4.0 (hybrid Mamba risk),
  OLMo 3 (no small sizes), gpt-oss-20b (reasoning model, barely fits).
  Avoided models distilled from Chinese models (e.g. DeepSeek-R1-Distill-Llama).
- **2026-10-29 — Design revision after proposal feedback (pre-result).**
  No experiment had produced any number. Agreed with the user:
  - *Research-question priority:* RQ1 (calibrated cost rule vs. the reader
    deciding itself) primary; RQ2 (LLM rule writer vs. exact optimum) a
    secondary measurement. *Reason:* reviewer asked why an LLM is needed when
    a\* is computable and a grid search exists; honest answer is that it is
    not needed, and the known optimum makes the optimizer measurable.
    Reverses the earlier emphasis; no technique added or removed.
  - *Menu-based ASK, per-dataset semantics:* CLINC150 ASK = top-2 menu with a
    gold-label simulated user (costs 1 / 4 / 2); FEVER ASK = defer to a human
    checker at fixed cost; FEVER ABSTAIN = output NEI. *Reason:* the old fixed
    `C_ask = 1` let asking "resolve" out-of-scope inputs, so ASK and ABSTAIN
    were not distinct. Refines an existing component; adds `P_menu` to rule
    features so a\* stays expressible.
  - *Added: prompted-decision baseline* (reader picks the action, with and
    without cost table). Falsifiable: "a calibrated cost rule lowers realized
    cost ≥15% vs. the reader's own prompted decision." Literature: Wang et al.
    2026 and I-CALM (2026) prompt models with payoffs, so it is an established
    comparison, not novel. Does evidentiary work: it is the direct test of RQ1
    (new claim C8). Cost: 2 extra calls per input. **Added.**
  - *Added: near-domain OOS stress test* (10 held-out intents, 900 test
    messages, rules/calibration transferred unchanged). Falsifiable: "near-
    domain null detection is worse than far-null detection under the same
    rule." Literature: Zhang et al., NLP4ConvAI 2022 established the held-out-
    intent protocol. Evidentiary: reviewer noted original `oos` may be too easy,
    which weakens any null-detection result. Cost: ~9,900 calls. **Added.**
  - *Added: hindsight-best rule reference and share-of-improvement S;*
    C4 redefined as S ≥ 0.85 (pilot 0.75); C6 requires a seed-level CI.
    *Reason:* a\* depends on the model's own probabilities; the hindsight rule
    separates optimizer loss from calibration loss. No new data or inference.
  - *Reporting additions:* AURC/risk-coverage (column in T3, curves not a
    numbered figure), Benjamini-Hochberg across pre-declared tests, 5 rule-
    writer seeds, 8-setting one-at-a-time cost sweep. No new inference except seeds.
  - *Reduced:* FEVER runs calibration, a\*, baselines, and the 8B rule writer
    only. Full-study rule writers aligned to the submitted proposal
    (0.6B/1.7B/4B/8B; DeepSeek-R1-Distill-8B dropped).
  - *Quantization: official Qwen FP8 for all models* (user decision). *Reason:*
    8-bit is closer to full precision than 4-bit, which matters for a
    calibration study; official FP8 exists for 0.6B/1.7B/4B/8B, removing the
    third-party-quantization confound from C6; matches the submitted proposal.
    Cost: 8B weights 9.4 GB vs. 6.1 GB, leaving ~2 GB for KV cache at 75%
    utilization — enough for the ~2k-token label prompt. Serving dtype changed
    half → bfloat16 to match the checkpoints.
  - *C8 threshold (15%) confirmed by the user.*
  - *Rejected: perfect-label oracle as reference.* *Reason:* it always picks the
    right action (cost 0) and carries no information.
  - *Specified, not changed:* thinking off, votes at temperature 0.8, stated
    confidence at temperature 0, structured decoding to the label set, label
    names grouped by domain. Matches `configs/model.yaml`.
- **2026-09-24 — Authorized pilot, review first:** User requested Phase 0 and
  then selected candidate/rubric review. Implemented the pipeline without
  starting measured study inference. Human review is a data prerequisite, not
  an extra request to reauthorize the already authorized pilot.
- **2026-09-24 — Protocol clarification before results:** Preserved all claim
  thresholds. Split the 200-row cache into 60 calibration/70 search/70 evaluation;
  label the all-cache gap as an optimization diagnostic. ACT excludes null from
  its wrong-label sum, and C4 uses posterior-expected cost. Fixed a 1e-8 numerical
  floor and four-clause DSL before results. Details: `docs/PILOT_PROTOCOL.md`.
  These operationalize the existing method; no dataset or technique was added.
- **2026-09-24 — No surrogate ambiguity:** Candidate strata stay blank until
  review. Reader entropy/errors cannot define their own correlation target.
  FEVER missing gold references cannot serve as an inference-time null signal.
- **2026-09-24 — Pinned local models:** Official Qwen 8B AWQ and Orion-zhen
  0.6B/1.7B AWQ at immutable revisions, local vLLM only. Small checkpoint cards
  disclose quantization-data differences; recorded this limitation. Reduced
  GPU allocation to 75% to leave room for existing GPU memory usage. Smoke
  results are engineering checks, not pilot findings or compute estimates.
- **2026-09-24 — Course brief reviewed:** Extracted all three PDF pages inside
  Docker using pinned pypdf. Proposal requires random and simple baselines;
  pilot uses the already-scoped random actions and constant ASK seed as these
  comparisons. No method expansion or extra figure was introduced.
- **2026-09-23 — Scaffold migration:** Preserved GRAPH-ASK under `legacy/graph_ask/`
  instead of deleting its implementation. It is excluded from active builds and
  tests. No new research technique, dataset, claim, or evaluation axis added.
- **2026-09-23 — Runtime repair:** Replaced PyTorch 2.3/CUDA 12.1 and vLLM 0.5
  with the pinned official vLLM 0.12.0 base. GPU availability alone gave a false
  impression of readiness; the verification script now executes a CUDA tensor
  operation before checking imports/config/tests. Installation reference:
  https://docs.vllm.ai/en/v0.12.0/getting_started/installation/gpu/
- **2026-09-23 — Honest readiness:** Unspecified artifacts/protocols remain
  explicit null values, separate from structural config validity. The preview
  reports them as blockers and cannot start a pilot. Checkpoint reference:
  https://huggingface.co/Qwen/Qwen3-8B-AWQ
- **Adopted:** grammar-constrained decoding for rule-proposer output
  (vLLM guided decoding). *Reason:* malformed rules would silently
  corrupt the OPRO trajectory.
- **Rejected:** temperature=0.0 for rule proposal. *Reason:* kills the
  exploration OPRO's search depends on; grammar constraints already
  guarantee valid syntax without needing greedy decoding too.
- **Adopted, conditional:** vocabulary pruning and layer truncation for
  the rule-proposer, ONLY if Phase 0 / C6 shows a real capability
  cliff below 4B. *Reason:* premature optimization otherwise — the
  pilot exists specifically to tell us whether this is needed before
  building it.
- **Rejected (for now):** full cross-product grid of all rule-proposer
  sizes x both datasets x full cost sweep. *Reason:* scoped as a
  stretch goal, not committed work, per the tiered-depth structure in
  `docs/METHODOLOGY.md` §4 — avoids overcommitting before the deep-dive
  config is even validated.
- **Adopted:** OPRO (frozen in-context search), explicitly not RL or a
  trained bandit, for rule discovery. *Reason:* state/action space is
  small enough that RL would be unjustified complexity — full
  justification in `docs/METHODOLOGY.md` §7.
- **Adopted:** four-file documentation structure (this system),
  replacing an earlier, less disciplined multi-file draft. *Reason:*
  hard line caps and mandatory pre-declared thresholds prevent scope
  creep and post-hoc goalpost-moving across a long multi-session project.
