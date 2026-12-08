"""The worst-case ratio W, the mean ratio M and the bootstrap interval (report Definition 4 and Section 5)."""
import math

import numpy as np

from aaa.posterior import onehot
from aaa.rules import chow, corners, q_costs


class Pair:
    """Cost settings of 1 pair (the corners of the cost range, then 200 log-uniform draws inside it), the realized test
    costs of every action at each setting, and the known-cost reference: Chow's rule at the true costs on q."""

    def __init__(self, s, factor=2, draws=200, seed=42):
        self.s, self.costs, self.factor = s, s['costs'], factor
        self.corners = corners(self.costs, 1 / factor, factor)
        rng = np.random.default_rng(seed)
        random = [{k: v * math.exp(rng.uniform(-math.log(factor), math.log(factor))) for k, v in self.costs.items()}
                  for _ in range(draws)]
        self.settings, self.nv = self.corners + random, len(self.corners)
        t = s['test']
        self.real = [q_costs(onehot(s['o'][t]), c) for c in self.settings]  # test rows x action
        self.ref = np.array([self.cost(chow(s['q'][t], c), i) for i, c in enumerate(self.settings)])

    def cost(self, acts, i):
        return self.real[i][np.arange(len(acts)), acts].mean()

    def ratios(self, acts):
        return np.array([self.cost(acts, i) for i in range(len(self.settings))]) / self.ref

    def wm(self, acts):
        """(W, M): the largest ratio over all settings and the mean ratio over the random ones."""
        r = self.ratios(acts)
        return float(r.max()), float(r[self.nv:].mean())

    def worst_regret(self, acts):
        """The largest difference in mean cost per input from the reference over all settings."""
        return float(max(self.cost(acts, i) - self.ref[i] for i in range(len(self.settings))))

    def default_cost(self, acts):
        """Mean realized cost per input at the default costs."""
        return float(q_costs(onehot(self.s['o'][self.s['test']]), self.costs)[np.arange(len(acts)), acts].mean())

    def predicted_worst(self, acts, q):
        """W predicted without labels: the largest ratio over the corners of the expected cost of `acts` under q to
        the expected cost of the reference under the correctness-calibrated posterior."""
        t, qref = self.s['test'], self.s['q'][self.s['test']]
        return float(max(q_costs(q[t], c)[np.arange(len(acts)), acts].mean() / q_costs(qref, c).min(axis=1).mean()
                         for c in self.corners))

    def gap_bootstrap(self, guessed, ours, seed=42, resamples=1000):
        """W(guessed) - W(ours) on each of `resamples` paired bootstrap resamples of the test items, the reference
        recomputed on each resample."""
        n = len(ours)
        rows = np.arange(n)
        item = lambda acts: np.stack([r[rows, acts] for r in self.real])
        ref = np.stack([r[rows, chow(self.s['q'][self.s['test']], c)] for r, c in zip(self.real, self.settings)])
        w = np.random.default_rng(seed).multinomial(n, np.full(n, 1 / n), size=resamples).T / n
        return ((item(guessed) @ w) / (ref @ w)).max(0) - ((item(ours) @ w) / (ref @ w)).max(0)


def corner_group_error(q, o, cs):
    """Mean over the corners of the share-weighted gap between expected and realized cost of each action in the group of
    inputs Chow's rule sends to it: the error box calibration reduces (Section 6.1)."""
    z, out = onehot(o), []
    for v in cs:
        e, r = q_costs(q, v), q_costs(z, v)
        acts = e.argmin(axis=1)
        out.append(sum((acts == a).mean() * abs(e[acts == a, a].mean() - r[acts == a, a].mean()) for a in range(3) if (acts == a).any()))
    return float(np.mean(out))


def correctness_ece(q, o, bins=10):
    """Expected calibration error of P(answer correct) over 10 equal-mass bins."""
    p, y = q[:, 0], (o == 0).astype(float)
    edges = np.quantile(p, np.linspace(0, 1, bins + 1))
    idx = np.clip(np.searchsorted(edges, p, side='right') - 1, 0, bins - 1)
    return float(sum(abs(p[idx == b].mean() - y[idx == b].mean()) * (idx == b).mean() for b in range(bins) if (idx == b).any()))


def conformal_worstcase(P, candidates):
    """Conformal abstention tuned for the worst case: the candidate with the lowest worst corner ratio on the search
    split. Its outcomes are those of the pool's own answer, since the method answers with the pool's top label."""
    from aaa.posterior import outcome_view
    s = P.s
    _, o_pool = outcome_view(s['pool'], s['y'], 'defer' not in s['costs'])
    K = [q_costs(np.eye(4), c) for c in P.settings]  # outcome x action
    srch, test = s['search'], s['test']
    ref_s = np.array([k[s['o'][srch], chow(s['q'][srch], c)].mean() for k, c in zip(K[:P.nv], P.corners)])
    worst = {key: max(k[o_pool[srch], acts[srch]].mean() / r for k, r in zip(K[:P.nv], ref_s)) for key, acts in candidates.items()}
    best = min(candidates, key=lambda key: worst[key])  # ties: first
    r = np.array([k[o_pool[test], candidates[best][test]].mean() for k in K]) / P.ref
    return float(r.max()), float(r[P.nv:].mean()), best
