"""Experiment 4 (report Section 5): a simulated deployer who states imprecise cost-tradeoff ranges, and the robust rule
refit over the costs that remain possible."""
import itertools
import math

import numpy as np

from aaa.rules import _scaled, chow, minimax_costs


class Fitter:
    """The robust rule of Algorithm 1 with the corners replaced by any scenario set S: among the defaults, the minimax
    solution on S and the same 4,000 random cost vectors, the one with the lowest worst ratio over S on the search rows."""

    def __init__(self, q, search, test, costs, factor=2, seed=42, draws=4000):
        self.qs, self.qt, self.nom, keys = q[search], q[test], costs, sorted(costs)
        rng, spread = np.random.default_rng(seed), factor ** 2
        self.draws = [{k: costs[k] * float(np.exp(rng.uniform(-np.log(spread), np.log(spread)))) for k in keys}
                      for _ in range(draws)]
        self.acts = np.stack([chow(self.qs, c) for c in [costs] + self.draws])

    def fit(self, S):
        start = minimax_costs(self.qs, S)
        cands = [self.nom, start] + self.draws
        acts = np.insert(self.acts, 1, chow(self.qs, start), axis=0)
        idx = np.arange(len(self.qs))
        worst = np.stack([sv[idx, acts].mean(axis=1) for sv in _scaled(self.qs, S)], axis=1).max(axis=1)
        return chow(self.qt, cands[int(np.argmin(worst))])  # ties keep the earlier candidate


def box_corners(lo, hi):
    keys = sorted(lo)
    return [dict(zip(keys, v)) for v in itertools.product(*[(lo[k], hi[k]) for k in keys])]


def threshold_ranges(x, nominal, i, noise=0.15, half_width=0.3, seed=42):
    """The deployer's stated ranges when the true costs are x: every cost relative to the wrong-answer cost, as a range
    of half-width `half_width` in log units around the true ratio misjudged by N(0, noise). The wrong-answer cost is the
    unit. `i` seeds the deployer's error (1 deployer per cost setting)."""
    g = np.random.default_rng([seed, i])
    lo, hi = {'wrong': nominal['wrong']}, {'wrong': nominal['wrong']}
    for k in sorted(nominal):
        if k != 'wrong':
            c = math.log(x[k] / x['wrong']) + g.normal(0, noise)
            lo[k], hi[k] = nominal['wrong'] * math.exp(c - half_width), nominal['wrong'] * math.exp(c + half_width)
    return lo, hi
