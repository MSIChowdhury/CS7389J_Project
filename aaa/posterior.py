"""Reader posterior (report Section 4.4) and the outcome view of Definition 1."""
import numpy as np
from scipy.special import expit, logit
from sklearn.linear_model import LogisticRegression

CLIP = 20  # log-odds clip for the posterior features
SMOOTHING = 0.01  # probability mass spread over all outcomes of the pool


def opinion_pool(tries, k, alpha=SMOOTHING):
    """Each try (label, confidence) puts its confidence on its label and the rest evenly on the other k - 1 outcomes;
    the pool is their mean, smoothed by `alpha`."""
    p = np.zeros((len(tries), k))
    for row, item in enumerate(tries):
        for label, c in item:
            c = 1.0 if c == 0 else c  # naming a label at confidence 0 is self-contradictory
            d = np.full(k, (1 - c) / (k - 1))
            d[label] = c
            p[row] += d / len(item)
    return (1 - alpha) * p + alpha / k


def p_true_log_odds(log_true, log_false, clip=CLIP):
    """log P(True) - log P(False) from the next-token logprobs. NaN = outside the top 20 tokens (negligible mass)."""
    lt, lf = np.asarray(log_true, float), np.asarray(log_false, float)
    odds = np.clip(lt - lf, -clip, clip)
    odds = np.where(np.isnan(lt) & np.isnan(lf), 0.0, odds)
    odds = np.where(np.isnan(lt) & ~np.isnan(lf), -clip, odds)
    return np.where(~np.isnan(lt) & np.isnan(lf), clip, odds)


def spread(pool, answers, c):
    """Probability c on the answer, the rest over the other labels in the pool's proportions."""
    rows = np.arange(len(pool))
    c = np.clip(c, 1e-6, 1 - 1e-6)
    rest = pool.copy()
    rest[rows, answers] = 0
    p = rest * ((1 - c) / rest.sum(axis=1))[:, None]
    p[rows, answers] = c
    return p


def correctness_posterior(pool, odds, y, fit_rows):
    """Logistic regression on the log-odds of the pooled answer and of P(True), fit on `fit_rows`."""
    a = pool.argmax(axis=1)
    x = np.column_stack((np.clip(logit(pool[np.arange(len(a)), a]), -CLIP, CLIP), odds))
    fit = LogisticRegression(C=1e6).fit(x[fit_rows], (a == y)[fit_rows])
    c = np.clip(expit(x @ fit.coef_[0] + fit.intercept_[0]), 1e-6, 1 - 1e-6)
    return spread(pool, a, c)


def menu(p, size=2):
    """The 2 most likely labels other than the null label (the last column); stable ties match argmax."""
    return np.argsort(-p[:, :-1], axis=1, kind='stable')[:, :size]


def outcome_view(p, y, has_menu):
    """q = (P m1 correct, P no label applies, P m2 correct, P something else) and the realized outcome o.
    Without a menu (expert datasets) the third outcome folds into the fourth."""
    if not np.allclose(p.sum(axis=1), 1) or (p < 0).any():
        raise ValueError('invalid probability distribution')
    rows, m = np.arange(len(p)), menu(p)
    q = np.column_stack((p[rows, m[:, 0]], p[:, -1], p[rows, m[:, 1]] if has_menu else np.zeros(len(p))))
    q = np.column_stack((q, np.clip(1 - q.sum(axis=1), 0, None)))
    y = np.asarray(y)
    o = np.where(y == m[:, 0], 0, np.where(y == p.shape[1] - 1, 1, np.where(has_menu & (y == m[:, 1]), 2, 3)))
    return q, o


def onehot(o):
    return np.eye(4)[o]
