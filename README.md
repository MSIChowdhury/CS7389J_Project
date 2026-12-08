# AAA: Answer, Ask or Abstain When the Costs Are Unknown

MD Sameer Iqbal Chowdhury and Sawgat Ahmed Shuvo, Texas State University

Code for the CS 7389J (Advanced NLP, Fall 2026) project report *Answer, Ask or Abstain When the Costs Are Unknown*.

```bibtex
@misc{chowdhury2026answer,
  title  = {Answer, Ask or Abstain When the Costs Are Unknown},
  author = {Chowdhury, MD Sameer Iqbal and Shuvo, Sawgat Ahmed},
  year   = {2026},
  note   = {CS 7389J course project report, Texas State University},
  url    = {https://github.com/MSIChowdhury/CS7389J_Project}
}
```

## Summary

An LLM assistant that classifies a request can answer it, ask the user or an expert, or abstain, and what each mistake
costs is rarely known exactly. We let every cost vary within a range and score a decision rule by $W$, the ratio of its
cost at the worst costs in that range to the cost of a rule that knows the true costs. Over 3 open model families and 4
datasets, a rule chosen for the worst case helps only once every outcome of an input is calibrated: mean $W$ falls from
2.28 with guessed costs to 1.93 with box calibration and the robust rule.

![Expected cost of each action for 1 CLINC150 request](assets/fig_example.png)

*The cheapest action for 1 request depends on the costs: answering at the default costs (a), abstaining when errors
cost twice as much (b), and abstaining at the default costs once every outcome is calibrated (c).*

## Method

```mermaid
flowchart LR
    X["Input and its labels<br/>(+ a null label)"] --> R["Reader LLM<br/>8 answers with confidence<br/>+ P(True)"]
    R --> P["Correctness-calibrated<br/>posterior"]
    P --> C["Outcome calibration<br/>(box calibration)"]
    C --> D["Robust rule:<br/>Chow's rule at the cost vector<br/>with the lowest predicted W"]
    D --> A{"answer / ask / abstain"}
```

Each dataset is split into a calibration split, which fits both calibration stages, a search split, which chooses the
rule, and a test split, which measures $W$. The reader is never fine-tuned. The code follows the report:

| Report | Code |
|---|---|
| Reader, prompts (Section 4.4, Appendix A) | `aaa/reader.py`, `run_reader.py`, `configs/readers.yaml` |
| Correctness-calibrated posterior, outcome view | `aaa/posterior.py` |
| Box, 3-outcome and 4-outcome calibrators; temperature, vector and Dirichlet scaling (Section 4.5) | `aaa/calibrators.py` |
| Costs, Chow's rule, robust rule (Algorithm 1), distribution-robust rule, conformal abstention | `aaa/rules.py` |
| $W$, $M$, worst regret, bootstrap intervals | `aaa/evaluate.py` |
| Simulated deployer (Experiment 4) | `aaa/elicit.py` |

## Installation

Python 3.12. The CPU part (every result from the cached reader outputs) needs only `requirements.txt`:

```bash
git clone https://github.com/MSIChowdhury/CS7389J_Project.git && cd CS7389J_Project
python3.12 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

Running the readers needs vLLM 0.12.0 and NVIDIA GPUs. `docker/Dockerfile` pins the vLLM image by digest:

```bash
docker compose build
docker compose run --rm aaa bash
```

## Usage

```bash
# 1. Reader outputs: download the cached ones (5 MB) ...
curl -fLO https://github.com/MSIChowdhury/CS7389J_Project/releases/download/readers-v1/readers-v1.tar.gz
echo "ce39a3676e1f3b3a29503494f0d1a1e30c6fffd80b8165fa89beb4ff6179c294  readers-v1.tar.gz" | sha256sum -c
tar xzf readers-v1.tar.gz                    # -> outputs/readers/<reader>/<dataset>.npz
#    ... or run a reader yourself, inside the container (1 GPU, about 75 GB of its memory)
python run_reader.py --download --reader gemma3
CUDA_VISIBLE_DEVICES=0 python run_reader.py --reader gemma3 --dataset clinc150

# 2. Evaluate (CPU)
python main.py main

# 3. Figures (CPU) -> results/figures/
python figures.py all
```

## Reproducing the report

From the cached reader outputs, each command reproduces the numbers below. In the Docker image, every value matches the
original analysis code to 1e-9 and the figures are pixel-identical. With `requirements.txt` in plain Python 3.12, every
value except 1 matches too: the robust rule alone on Granite 4.0 and VitaminC gives $W$ 2.11 instead of 2.13, because
near-tied candidate cost vectors resolve differently with another NumPy build. This moves 1 marker of Figure 2 and some
points of Figure 3. No reported mean or count changes. Times are on 8 CPU cores.

| Report | Command | Reproduces | Time |
|---|---|---|---|
| Experiment 1, the main table and its text | `python main.py main` | $W$ of 10 methods on the 12 evaluation pairs, the 95% intervals, predicted $W$, worst regret | 30 s |
| Experiment 2, sensitivity checks | `python main.py sensitivity` | 20 reader reruns, joint refits, cost-range widths 1.25 to 4, 50 to 200 calibration items | 3 min |
| Experiment 3, new data and readers | `python main.py new-data` | 47 pairs: Llama 3.3 70B, Nemotron Nano 9B v2 (thinking on and off), Granite 4.2, Mistral Small 3.2, AmbiEnt, HWU64-OOS, Climate-FEVER, SciFact, MultiNLI, ANLI, ROSTD | 10 s |
| Experiment 4, better cost information | `python main.py elicit` | mean $W$ 1.93 to 1.18 with stated cost ranges | 4 min |
| Figures 1 to 3 | `python figures.py all` | the worked example, $W$ per pair, the mechanism scatter (5,832 refits) | 5 min |

Not included: the open-answer experiment on SQuAD 2.0, the appendix tables, and the approaches listed under "Other
Things We Tried". Their results are in the report.

To rerun a reader, prepare its dataset first. CLINC150, FEVER, PubMedQA, MultiNLI, BANKING77-OOS and VitaminC are in
`data/`. The other 6 are downloaded at a pinned revision and checked against the records the report used:

```bash
python prepare_data.py            # SciFact, ANLI, AmbiEnt, ROSTD, HWU64-OOS, Climate-FEVER
```

Each main reader ran on its own GPU (2 NVIDIA RTX PRO 6000, 96 GB each). Llama 3.3 70B needs both. Reruns of a reader
are not bit-identical to the cached outputs, because sampling with FP8 kernels on a GPU is not deterministic. Experiment
2 shows that reruns with other seeds give the same result.

### Results (Experiment 1)

Mean over the 12 evaluation pairs (3 readers on 4 datasets). Lower $W$ is better.

| Method | Mean $W$ | Lower $W$ than guessed costs |
|---|---|---|
| Guessed costs (Chow's rule at the defaults) | 2.28 | – |
| Robust rule | 2.26 | 8 of 12 |
| Box calibration + guessed costs | 2.17 | 10 of 12 |
| **Box calibration + robust rule** (declared main method) | **1.93** | **12 of 12** |
| 3-outcome calibrator + robust rule | 1.91 | 11 of 12 |
| Temperature scaling + robust rule | 2.13 | 9 of 12 |
| Vector scaling + robust rule | 1.95 | 11 of 12 |
| Dirichlet calibration + robust rule | 2.42 | 7 of 12 |
| Distribution-robust rule (Kiyani et al., 2026) | 2.17 | 7 of 12 |
| Conformal abstention, tuned for the worst case | 2.18 | 6 of 12 |

![W per pair](assets/fig_pairs.png)

## Declared claims

Each claim was written with its success criterion into a dated specification before the run that tested it. Results that
missed their criterion are reported as not met. The specifications are in [`specs/`](specs/README.md).

## Data

The repository includes the inputs below. Reader outputs contain item IDs, labels and probabilities, no dataset text.

| Data | In this repository | Licence (as stated by the source) |
|---|---|---|
| CLINC150 ([oos-eval](https://github.com/clinc/oos-eval)) | manifests, 1 example per intent | CC BY 3.0 |
| FEVER ([fever.ai](https://fever.ai/dataset/fever.html)), with NLI-FEVER evidence ([Nie et al., 2019](https://huggingface.co/datasets/pietrolesci/nli_fever)) | manifests | Wikipedia article terms, otherwise CC BY-SA 3.0; NLI-FEVER states none |
| PubMedQA ([repository](https://github.com/pubmedqa/pubmedqa)) | manifest | MIT |
| MultiNLI ([dataset card](https://huggingface.co/datasets/nyu-mll/multi_nli)) | manifest | mixed by genre (see the dataset card) |
| BANKING77-OOS ([Zhang et al.](https://github.com/jianguoz/Few-Shot-Intent-Detection), from [BANKING77](https://github.com/PolyAI-LDN/task-specific-datasets)) | manifest, 1 example per intent | none stated for the OOS split; BANKING77 is CC BY 4.0 |
| VitaminC ([repository](https://github.com/TalSchuster/VitaminC)) | manifest | Wikipedia article terms, otherwise CC BY-SA 3.0 |

SciFact, ANLI, AmbiEnt, ROSTD, HWU64-OOS and Climate-FEVER are not redistributed. `prepare_data.py` downloads them from
their sources.

## Acknowledgments

The readers run on [vLLM](https://github.com/vllm-project/vllm). We thank the authors of every dataset above and of the
open models we used.

## Contact

Please open an issue on this repository.

## License

Code: [MIT](LICENSE). Datasets keep their own licences (see Data).
