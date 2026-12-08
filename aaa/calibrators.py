"""Outcome calibrators (report Section 4.5): box calibration, the 3-outcome calibrator, and the full-distribution
baselines (temperature, vector and Dirichlet scaling)."""
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.special import log_softmax, logit, softmax
from sklearn.linear_model import LogisticRegression

from aaa.posterior import CLIP, menu, onehot
from aaa.rules import chow

# ---------- box calibration ----------

SMOOTH = 0.01


def _patch(q, mask, shift):
    q = q.copy()
    q[mask] *= np.exp(shift)
    q[mask] /= q[mask].sum(axis=1, keepdims=True)
    return q


def fit_box(q, o, cs, min_size=50, eta=0.5, rounds=200, tol=0.01):
    """Each round takes the group of at least `min_size` inputs that Chow's rule sends to 1 action at 1 corner whose
    predicted outcome frequencies are furthest from the observed ones (weighted by its share), and multiplies each
    outcome probability by (observed / predicted) ** eta. Returns the ordered patches (corner, action, log shift)."""
    z, patches = onehot(o), []
    for _ in range(rounds):
        best = None
        for vi, v in enumerate(cs):
            acts = chow(q, v)
            for a in range(3):
                mask = acts == a
                if mask.sum() >= min_size:
                    gap = mask.mean() * np.abs(z[mask].mean(axis=0) - q[mask].mean(axis=0)).sum()
                    if best is None or gap > best[0]:
                        best = (gap, vi, a, mask)
        if best is None or best[0] < tol:
            break
        _, vi, a, mask = best
        shift = eta * np.log((z[mask].mean(axis=0) + SMOOTH) / (q[mask].mean(axis=0) + SMOOTH))
        q = _patch(q, mask, shift)
        patches.append((vi, a, shift))
    return patches


def apply_box(q, patches, cs):
    for vi, a, shift in patches:
        q = _patch(q, chow(q, cs[vi]) == a, shift)
    return q


def box(q, o, cal, cs, min_size=50, eta=0.5):
    """Box-calibrated outcome vector of every row, fit on the `cal` rows."""
    return apply_box(q, fit_box(q[cal], o[cal], cs, min_size, eta), cs)


# ---------- 3-outcome calibrator ----------

def _features(pool, answers, odds):
    rows, eps = np.arange(len(pool)), 1e-12
    return np.column_stack((np.clip(logit(np.clip(pool[rows, answers], eps, 1 - eps)), -CLIP, CLIP),
                            np.clip(odds, -CLIP, CLIP),
                            np.clip(logit(np.clip(pool[:, -1], eps, 1 - eps)), -CLIP, CLIP)))


def three_outcome(pool, odds, y, fit_rows):
    """Multinomial logistic regression of 'answer right / no label applies while the answer is a content label /
    anything else' on the pooled probabilities of the answer and of the null label and on P(True). Returns a label
    distribution: P0 on the answer, P1 on the null label, P2 over the other labels in the pool's proportions."""
    n, k = pool.shape
    null, rows, a = k - 1, np.arange(n), pool.argmax(axis=1)
    f = _features(pool, a, odds)
    target = np.where(a == y, 0, np.where((y == null) & (a != null), 1, 2))
    model = LogisticRegression(C=1e6, max_iter=5000).fit(f[fit_rows], target[fit_rows])
    probs = np.zeros((n, 3))
    probs[:, model.classes_] = model.predict_proba(f)
    p0, p1, p2 = probs.T
    is_null = a == null
    other = pool.copy()
    other[rows, a] = 0
    other[:, null] = 0
    eligible = np.ones_like(pool)
    eligible[rows, a] = 0
    eligible[:, null] = 0
    mass = other.sum(axis=1, keepdims=True)
    share = np.where(mass > 0, other / np.where(mass > 0, mass, 1), eligible / eligible.sum(axis=1, keepdims=True))
    p = share * p2[:, None]
    p[rows, a] += p0 + np.where(is_null, p1, 0)
    p[:, null] += np.where(is_null, 0, p1)
    return p


def four_outcome(pool, odds, p, o, fit_rows, has_menu):
    """Multinomial logistic regression of the 4 outcomes on the pooled log-odds of the 2 menu labels and of the null
    label and on P(True) (the 4-outcome calibrator of Section 4.5). Returns the outcome vector q directly."""
    m, rows = menu(p), np.arange(len(pool))
    lo = lambda x: np.clip(logit(np.clip(x, 1e-12, 1 - 1e-12)), -CLIP, CLIP)  # noqa: E731
    cols = [lo(pool[rows, m[:, 0]]), lo(pool[:, -1])] + ([lo(pool[rows, m[:, 1]])] if has_menu else []) + [np.clip(odds, -CLIP, CLIP)]
    f = np.column_stack(cols)
    fit = LogisticRegression(C=1e6, max_iter=5000).fit(f[fit_rows], o[fit_rows])
    q = np.zeros((len(f), 4))
    q[:, fit.classes_] = fit.predict_proba(f)
    return q


# ---------- full-distribution baselines ----------

DIRICHLET_LAMBDAS = (1e-3, 1e-2, 1e-1, 1.0, 10.0)


def nll(z, y):
    return float(-log_softmax(z, axis=1)[np.arange(len(y)), y].mean())


def temperature(X, y):
    """Guo et al. (2017): 1 temperature on the log pool, fit by log loss."""
    r = minimize_scalar(lambda lt: nll(X / np.exp(lt), y), bounds=(np.log(0.05), np.log(20)), method='bounded')
    return lambda Z: softmax(Z / np.exp(r.x), axis=1)


def temperature_lbfgs(X, y, bounds=(0.05, 20.0)):
    """The temperature fit of the reader pipeline (L-BFGS-B on log tau); the mechanism figure uses it."""
    from scipy.special import logsumexp
    rows = np.arange(len(y))

    def loss(lt):  # this exact form: L-BFGS-B's numerical gradient, and so tau, depend on it
        z = X / np.exp(lt[0])
        return float(np.mean(logsumexp(z, axis=1) - z[rows, y]))
    r = minimize(loss, [0.0], method='L-BFGS-B', bounds=[tuple(np.log(bounds))])
    if not r.success:
        raise RuntimeError(f'temperature fit failed: {r.message}')
    return lambda Z: softmax(Z / np.exp(r.x[0]), axis=1)


def _linear(X, y, full, lam):
    """Log loss + penalty for z = X W^T + b (full, ODIR penalty of Kull et al., 2019) or z = w * X + b (vector)."""
    n, k = X.shape
    Y, off = np.eye(k)[y], 1 - np.eye(k)

    def f(theta):
        if full:
            W, b = theta[:k * k].reshape(k, k), theta[k * k:]
            z = X @ W.T + b
        else:
            w, b = theta[:k], theta[k:]
            z = w * X + b
        G = (softmax(z, axis=1) - Y) / n
        loss = -(log_softmax(z, axis=1) * Y).sum() / n
        if full:
            loss += lam * ((W * off) ** 2).sum() / (k * (k - 1)) + lam * (b ** 2).sum() / k
            return loss, np.r_[(G.T @ X + 2 * lam * W * off / (k * (k - 1))).ravel(), G.sum(0) + 2 * lam * b / k]
        loss += lam * (((w - 1) ** 2).sum() + (b ** 2).sum())
        return loss, np.r_[(G * X).sum(0) + 2 * lam * (w - 1), G.sum(0) + 2 * lam * b]
    theta0 = np.r_[np.eye(k).ravel(), np.zeros(k)] if full else np.r_[np.ones(k), np.zeros(k)]
    th = minimize(f, theta0, jac=True, method='L-BFGS-B', options=dict(maxiter=500)).x
    if full:
        W, b = th[:k * k].reshape(k, k), th[k * k:]
        return lambda Z: softmax(Z @ W.T + b, axis=1)
    return lambda Z: softmax(th[:k] * Z + th[k:], axis=1)


def vector(X, y, lam=0.01):
    """Vector scaling: a scale and an offset per label, penalized towards 1 and 0."""
    return _linear(X, y, False, lam)


def dirichlet(X, y):
    """Dirichlet calibration with its penalty chosen by 5-fold cross-validation; returns (calibrator, lambda)."""
    folds = np.random.default_rng(42).permutation(len(y)) % 5
    cv = [np.mean([nll(np.log(np.clip(_linear(X[folds != f], y[folds != f], True, lam)(X[folds == f]), 1e-300, None)),
                       y[folds == f]) for f in range(5)]) for lam in DIRICHLET_LAMBDAS]
    lam = DIRICHLET_LAMBDAS[int(np.argmin(cv))]
    return _linear(X, y, True, lam), lam
