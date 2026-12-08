"""Unit checks of the method on synthetic data (CPU, no reader outputs needed)."""
import numpy as np
from scipy.special import softmax

from aaa import calibrators as cal
from aaa.data import EXPERT_COSTS, MENU_COSTS
from aaa.evaluate import corner_group_error
from aaa.posterior import onehot, opinion_pool, outcome_view, p_true_log_odds
from aaa.rules import _scaled, _worst_ratio, chow, corners, q_costs, robust_costs


def test_realized_costs_match_table_1():
    """On a one-hot outcome, q_costs is the realized cost of answer, ask and abstain (menu dataset)."""
    c = MENU_COSTS
    real = q_costs(onehot(np.arange(4)), c)  # rows: m1 correct, no label applies, m2 correct, something else
    assert real.tolist() == [[0, c['ask'] + c['ask_unneeded'], c['missed']],
                             [c['wrong_null'], c['ask'] + c['ask_null'], 0],
                             [c['wrong'], c['ask'], c['missed']],
                             [c['wrong'], c['ask'] + c['missed'], c['missed']]]


def test_cost_range_has_64_and_32_corners():
    assert len(corners(MENU_COSTS)) == 64 and len(corners(EXPERT_COSTS)) == 32


def test_outcome_view():
    p = np.array([[0.6, 0.3, 0.05, 0.05], [0.1, 0.2, 0.0, 0.7]])  # last label is the null label
    q, o = outcome_view(p, np.array([1, 3]), has_menu=True)
    assert np.allclose(q, [[0.6, 0.05, 0.3, 0.05], [0.2, 0.7, 0.1, 0.0]]) and o.tolist() == [2, 1]
    q, _ = outcome_view(p, np.array([1, 3]), has_menu=False)
    assert np.allclose(q[0], [0.6, 0.05, 0.0, 0.35])


def test_pool_and_p_true():
    pool = opinion_pool([[(0, 0.9), (1, 0.5)]], 3, alpha=0.0)
    assert np.allclose(pool, [[0.45 + 0.125, 0.025 + 0.25, 0.025 + 0.125]]) and np.isclose(pool.sum(), 1)
    assert p_true_log_odds([np.nan, np.nan, -1.0, -2.0], [np.nan, -1.0, np.nan, -1.0]).tolist() == [0.0, -20.0, 20.0, -1.0]


def synthetic(n=3000, seed=0):
    """Outcome vectors drawn from a Dirichlet; the realized outcome follows a sharpened version of q (miscalibration)."""
    rng = np.random.default_rng(seed)
    q = rng.dirichlet([2, 1, 1, 1], n)
    true = q ** 2 / (q ** 2).sum(axis=1, keepdims=True)
    o = np.array([rng.choice(4, p=t) for t in true])
    return q, o


def test_robust_rule_predicts_no_worse_than_the_defaults():
    """The defaults are a candidate of the robust search, so its predicted worst ratio cannot be higher."""
    q, _ = synthetic(400)
    cs = corners(MENU_COSTS)
    s = _scaled(q, cs)
    assert _worst_ratio(s, chow(q, robust_costs(q, cs, MENU_COSTS, draws=200))) <= _worst_ratio(s, chow(q, MENU_COSTS))


def test_box_calibration_lowers_the_corner_group_error():
    q, o = synthetic()
    cs = corners(MENU_COSTS)
    fit, test = np.arange(1500), np.arange(1500, 3000)
    qb = cal.box(q, o, fit, cs)
    assert corner_group_error(qb[test], o[test], cs) < corner_group_error(q[test], o[test], cs) - 0.05


def test_temperature_recovers_a_reader_overconfident_by_2():
    rng = np.random.default_rng(0)
    z = rng.normal(0, 1.5, (4000, 4))
    p = softmax(z, axis=1)
    y = np.array([rng.choice(4, p=row) for row in p])
    assert np.abs(cal.temperature(2 * z, y)(2 * z) - p).max() < 0.05
    before = cal.nll(2 * z, y)
    assert cal.nll(np.log(cal.vector(2 * z, y)(2 * z)), y) < before - 0.05
    dr, lam = cal.dirichlet(2 * z, y)
    assert cal.nll(np.log(dr(2 * z)), y) < before - 0.05 and lam in cal.DIRICHLET_LAMBDAS
