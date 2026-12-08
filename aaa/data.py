"""Cached reader outputs and the pairs of the report (Section 3)."""
from pathlib import Path

import numpy as np

from aaa.posterior import correctness_posterior, outcome_view

READERS = Path('outputs/readers')
FAMILIES = {'gemma3': 'Gemma 3', 'olmo2': 'OLMo 2', 'granite4': 'Granite 4.0'}  # the 3 main readers
READER_NAMES = {**FAMILIES, 'granite42': 'Granite 4.2', 'mistral': 'Mistral Small 3.2', 'llama70b': 'Llama 3.3 70B',
                'nemotron': 'Nemotron Nano 9B v2'}
NAMES = {'clinc150': 'CLINC150', 'fever': 'FEVER', 'pubmedqa': 'PubMedQA', 'banking77': 'BANKING77-OOS', 'vitaminc': 'VitaminC',
         'ambient': 'AmbiEnt', 'hwu64': 'HWU64-OOS', 'climatefever': 'Climate-FEVER', 'scifact': 'SciFact',
         'multinli': 'MultiNLI', 'anli': 'ANLI', 'rostd': 'ROSTD'}
EVAL = ('banking77', 'vitaminc', 'clinc150', 'fever')
MENU_DATASETS = ('clinc150', 'banking77', 'hwu64', 'rostd')  # asking shows a menu; the others defer to an expert

# Default costs (Table 1), in this order: the order sets the random cost settings drawn in evaluate.Pair.
MENU_COSTS = {'wrong': 10, 'wrong_null': 15, 'ask': 1, 'ask_null': 1, 'missed': 3, 'ask_unneeded': 2}
EXPERT_COSTS = {'wrong': 10, 'wrong_null': 15, 'defer': 2, 'missed': 3, 'ask_unneeded': 2}

# The 12 evaluation pairs (held out: never seen during development; fresh test: new test items) and the 9 development pairs.
GROUPS = {
    'held': [(f, d) for f in FAMILIES for d in ('banking77', 'vitaminc')],
    'fresh': [(f, d) for f in FAMILIES for d in ('clinc150', 'fever')],
    'dev': [(f, d + '_dev') for f in FAMILIES for d in ('clinc150', 'fever', 'pubmedqa')],
}

# Experiment 3 (Section 5, Table 9 of the report): further readers, additional and untouched datasets.
NEW_DATA = {
    'Llama 3.3 70B reader': [('llama70b', d) for d in EVAL],
    'Reasoning reader': [('nemotron', d) for d in EVAL],
    'Reasoning reader, thinking off': [('nemotron', d + '_nothink') for d in EVAL],
    'Granite 4.2 reader': [('granite42', d) for d in EVAL],
    'Mistral Small 3.2 reader': [('mistral', d) for d in EVAL + ('ambient',)],
    'AmbiEnt (ambiguous)': [(f, 'ambient') for f in (*FAMILIES, 'granite42')],
    'HWU64-OOS, Climate-FEVER': [(f, d) for f in FAMILIES for d in ('hwu64', 'climatefever')],
    'SciFact, MultiNLI (untouched)': [(f, d) for f in FAMILIES for d in ('scifact', 'multinli')],
    'ANLI, ROSTD (untouched)': [(f, d) for d in ('anli', 'rostd') for f in (*FAMILIES, 'granite42', 'mistral')],
}
# Experiment 2: reader reruns with sampling seeds 43 and 44 (the Gemma 3 held-out pairs were not rerun).
SEED_RERUNS = [(f, f'{d}_seed{k}') for k in (43, 44) for f, d in GROUPS['held'] + GROUPS['fresh']
               if not (f == 'gemma3' and d in ('banking77', 'vitaminc'))]


def default_costs(dataset):
    return dict(MENU_COSTS if dataset.split('_')[0] in MENU_DATASETS else EXPERT_COSTS)


def load_pair(family, dataset, root=READERS):
    """One reader on one dataset: the pooled answers, P(True), the correctness-calibrated posterior and its outcome view.
    The null label is the last label. `dataset` may carry a suffix (clinc150_dev, fever_seed43)."""
    z = np.load(Path(root) / family / f'{dataset}.npz')
    split, y, pool = z['split'], z['y'], z['pool']
    cal, search, test = split == 'calibration', split == 'search', split == 'test'
    odds = z['odds']
    p = correctness_posterior(pool, odds, y, np.flatnonzero(cal))
    costs = default_costs(dataset)
    q, o = outcome_view(p, y, 'defer' not in costs)
    return dict(family=family, dataset=dataset, ids=z['ids'], labels=z['labels'], y=y, pool=pool, odds=odds, p=p, q=q, o=o,
                cal=cal, search=search, test=test, costs=costs)


def refit(s, cal_rows, search_rows=None):
    """A copy of pair state `s` whose correctness-calibrated posterior is refit on `cal_rows` (indices, repeats allowed),
    for the refits of Experiment 2."""
    p = correctness_posterior(s['pool'], s['odds'], s['y'], cal_rows)
    q, o = outcome_view(p, s['y'], 'defer' not in s['costs'])
    return dict(s, p=p, q=q, o=o, cal=cal_rows, search=s['search'] if search_rows is None else search_rows)
