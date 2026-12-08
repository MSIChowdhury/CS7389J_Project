"""Costs, Chow's rule and the decision rules compared in the report (Sections 4.1, 4.3, 4.6 and 5)."""
import itertools

import numpy as np
from scipy.optimize import linprog

from aaa.posterior import onehot


def q_costs(q, c):
    """Expected cost of answer, ask and abstain for each row of the outcome vector q (realized costs on a one-hot q).
    Menu datasets ask at `ask` (+ `missed` if the right label is not shown, + `ask_null` if no label applies);
    expert datasets defer at `defer`. `ask_unneeded` is added when the top label was correct."""
    au = c.get('ask_unneeded', 0) * q[:, 0]
    ask = c['defer'] + au if 'defer' in c else c['ask'] + q[:, 3] * c['missed'] + q[:, 1] * c['ask_null'] + au
    return np.column_stack(((q[:, 2] + q[:, 3]) * c['wrong'] + q[:, 1] * c['wrong_null'], ask,
                            (q[:, 0] + q[:, 2] + q[:, 3]) * c['missed']))


def chow(q, c):
    """Chow's rule (Equation 1): 0 answer, 1 ask, 2 abstain."""
    return q_costs(q, c).argmin(axis=1)


def corners(costs, low=0.5, high=2.0):
    """Every cost at `low` or `high` times its default (Definition 3)."""
    keys = sorted(costs)
    return [dict(zip(keys, (costs[k] * m for k, m in zip(keys, ms)))) for ms in itertools.product((low, high), repeat=len(keys))]


def _scaled(q, cs):
    e = np.stack([q_costs(q, c) for c in cs])
    return e / e.min(axis=2).mean(axis=1)[:, None, None]


def _worst_ratio(scaled, acts):
    return float(scaled[:, np.arange(scaled.shape[1]), acts].mean(axis=1).max())


def minimax_costs(q, cs):
    """The minimax rule over per-input action mixtures is Chow's rule at c = sum_v lambda_v v / G(v), with lambda the
    dual solution of the linear program over the corners `cs`."""
    s = _scaled(q, cs)
    v, n, k = s.shape
    a_ub = np.hstack((s.reshape(v, n * k) / n, -np.ones((v, 1))))
    a_eq = np.hstack((np.kron(np.eye(n), np.ones(k)), np.zeros((n, 1))))
    res = linprog(np.r_[np.zeros(n * k), 1.0], A_ub=a_ub, b_ub=np.zeros(v), A_eq=a_eq, b_eq=np.ones(n),
                  bounds=[(0, None)] * (n * k) + [(None, None)], method='highs')
    if res.status != 0:
        raise RuntimeError(res.message)
    lam = np.clip(-res.ineqlin.marginals, 0, None)
    lam /= lam.sum()
    g = np.array([q_costs(q, c).min(axis=1).mean() for c in cs])
    return {key: float(sum(w * c[key] / gv for w, c, gv in zip(lam, cs, g))) for key in cs[0]}


def robust_costs(q, cs, center, seed=42, draws=4000, spread=4):
    """Algorithm 1, Line 4: among the defaults, the minimax solution and `draws` random cost vectors (each cost between
    1/spread and spread times its default), the one whose Chow rule has the lowest predicted worst ratio on q."""
    rng, keys = np.random.default_rng(seed), sorted(center)
    candidates = [center, minimax_costs(q, cs)] + [
        {k: center[k] * float(np.exp(rng.uniform(-np.log(spread), np.log(spread)))) for k in keys} for _ in range(draws)]
    s = _scaled(q, cs)
    scores = [_worst_ratio(s, chow(q, c)) for c in candidates]
    return candidates[int(np.argmin(scores))]  # ties keep the earlier candidate


def robust(q, search, test, costs, factor=2):
    """The robust rule: chosen on the search rows, applied to the test rows."""
    return chow(q[test], robust_costs(q[search], corners(costs, 1 / factor, factor), costs, spread=factor ** 2))


def bin_belief(q, o, cal, bins=10):
    """Distribution-robust rule (Kiyani et al., 2026, Prop. 4.5): the worst-case belief under bin-wise calibration is
    the mean calibration-split outcome of the input's confidence bin."""
    edges = np.quantile(q[cal, 0], np.linspace(0, 1, bins + 1))[1:-1]
    b = np.searchsorted(edges, q[:, 0], side='right')
    z = onehot(o)
    means = np.stack([z[cal][b[cal] == j].mean(axis=0) if (b[cal] == j).any() else z[cal].mean(axis=0) for j in range(bins)])
    return means[b]


def risk_control_tau(top, wrong, alpha):
    """Conformal abstention (Yadkori et al., 2024): smallest threshold t with (n R(t) + 1) / (n + 1) <= alpha, R(t) the
    rate of confident wrong answers; inf if none."""
    n = len(top)
    for t in np.sort(np.unique(top)):
        if ((top >= t) & wrong).sum() + 1 <= alpha * (n + 1):
            return float(t)
    return float('inf')


CONFORMAL_ALPHAS = (0.01, 0.02, 0.05, 0.1, 0.15, 0.2, 0.3)


def conformal_candidates(pool, y, cal):
    """Answer when the top non-null probability clears the threshold for error rate alpha, else ask (1) or abstain (2)."""
    top = pool[:, :-1].max(axis=1)
    wrong = pool[:, :-1].argmax(axis=1) != y
    out = {}
    for a in CONFORMAL_ALPHAS:
        tau = risk_control_tau(top[cal], wrong[cal], a)
        for fallback in (1, 2):
            out[(a, fallback)] = np.where(top >= tau, 0, fallback)
    return out
