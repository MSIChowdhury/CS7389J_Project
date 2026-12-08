"""Answer, ask or abstain when the costs are unknown: evaluate every method of the report on cached reader outputs (CPU).

  python main.py main         Experiment 1: 9 methods and the 3-outcome calibrator on the 12 evaluation pairs (Table 2)
  python main.py sensitivity  Experiment 2: reader reruns, joint refits, cost-range widths, calibration-set size
  python main.py new-data     Experiment 3: guessed costs against ours on 47 pairs of further readers and datasets
  python main.py elicit       Experiment 4: a simulated deployer who states cost-tradeoff ranges
"""
import argparse
import csv
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import math

from aaa import calibrators as cal
from aaa import elicit
from aaa.data import FAMILIES, GROUPS, NAMES, NEW_DATA, READER_NAMES, SEED_RERUNS, load_pair, refit
from aaa.evaluate import Pair, conformal_worstcase
from aaa.posterior import outcome_view
from aaa.rules import bin_belief, chow, conformal_candidates, robust

METHODS = {  # column key: name in the report's main table
    'guessed': 'Guessed costs', 'robust': 'Robust rule', 'box_guessed': 'Box + guessed', 'box_robust': 'Box + robust',
    'out3_robust': '3-outcome + robust', 'ts_robust': 'Temperature + robust', 'vs_robust': 'Vector scaling + robust',
    'dir_robust': 'Dirichlet + robust', 'kiyani': 'Distribution-robust', 'conformal': 'Conformal abstention'}


def evaluate_pair(job):
    """W of every method on 1 pair, and the interval for the gain of box + robust over guessed costs."""
    group, family, dataset = job
    s = load_pair(family, dataset)
    P, q, o, c, srch, test = Pair(s), s['q'], s['o'], s['cal'], s['search'], s['test']
    has_menu = 'defer' not in s['costs']
    qb = cal.box(q, o, c, P.corners)
    q3, _ = outcome_view(cal.three_outcome(s['pool'], s['odds'], s['y'], np.flatnonzero(c)), s['y'], has_menu)
    X = np.log(np.clip(s['pool'], 1e-6, None))
    full = {'ts': cal.temperature(X[c], s['y'][c]), 'vs': cal.vector(X[c], s['y'][c]), 'dir': cal.dirichlet(X[c], s['y'][c])[0]}
    acts = {'guessed': chow(q[test], s['costs']), 'robust': robust(q, srch, test, s['costs']),
            'box_guessed': chow(qb[test], s['costs']), 'box_robust': robust(qb, srch, test, s['costs']),
            'out3_robust': robust(q3, srch, test, s['costs'])}
    for k, f in full.items():
        acts[f'{k}_robust'] = robust(outcome_view(f(X), s['y'], has_menu)[0], srch, test, s['costs'])
    acts['kiyani'] = chow(bin_belief(q, o, np.flatnonzero(c))[test], s['costs'])
    out = {k: P.wm(a) for k, a in acts.items()}
    w, m, _ = conformal_worstcase(P, conformal_candidates(s['pool'], s['y'], c))
    out['conformal'] = (w, m)
    gap = P.gap_bootstrap(acts['guessed'], acts['box_robust'])
    posterior = {'guessed': q, 'robust': q, 'box_guessed': qb, 'box_robust': qb}
    detail = {k: dict(predicted=P.predicted_worst(acts[k], posterior[k]), worst_regret=P.worst_regret(acts[k]),
                      default_cost=P.default_cost(acts[k])) for k in posterior}
    print(f'{group:5s} {family:8s} {dataset:9s} ' + ' '.join(f'{k} {v[0]:.3f}' for k, v in out.items()), flush=True)
    return group, family, dataset, out, gap, detail


def core(job):
    """W and M of the 4 rules of Figure 2 on 1 pair: guessed costs, the robust rule, the distribution-robust rule and
    ours (box calibration with the robust rule)."""
    group, family, dataset = job
    s = load_pair(family, dataset)
    P, q, srch, test = Pair(s), s['q'], s['search'], s['test']
    qb = cal.box(q, s['o'], s['cal'], P.corners)
    acts = {'guessed': chow(q[test], s['costs']), 'robust': robust(q, srch, test, s['costs']),
            'kiyani': chow(bin_belief(q, s['o'], np.flatnonzero(s['cal']))[test], s['costs']),
            'box_robust': robust(qb, srch, test, s['costs'])}
    return group, family, dataset, {k: P.wm(a) for k, a in acts.items()}


def write(rows, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['group', 'reader', 'dataset', 'method', 'W', 'M'])
        w.writerows(rows)


def print_table(results):
    keys = list(METHODS)
    print('\n| Dataset | Reader | ' + ' | '.join(METHODS.values()) + ' | Gain interval |')
    print('|' + '---|' * (len(keys) + 3))
    for _, family, dataset, out, gap, _ in results:
        lo, hi = np.quantile(gap, [.025, .975])
        print(f'| {NAMES[dataset]} | {FAMILIES[family]} | ' + ' | '.join(f'{out[k][0]:.2f}' for k in keys) + f' | [{lo:.2f}, {hi:.2f}] |')
    mean = {k: np.mean([r[3][k][0] for r in results]) for k in keys}
    wins = {k: sum(r[3][k][0] < r[3]['guessed'][0] for r in results) for k in keys}
    print(f'| Mean of {len(results)} | | ' + ' | '.join(f'{mean[k]:.2f}' for k in keys) + ' | |')
    print('| Lower W than guessed | | -- | ' + ' | '.join(f'{wins[k]} of {len(results)}' for k in keys[1:]) + ' | |')


def print_text_numbers(results):
    """The Experiment 1 numbers quoted in Section 5 of the report."""
    n = len(results)
    mean = lambda k, f: np.mean([r[5][k][f] for r in results])
    w = lambda r, k: r[3][k][0]
    pooled = np.mean([r[4] for r in results], axis=0)
    lo, hi = np.quantile(pooled, [.025, .975])
    excl = sum(np.quantile(r[4], .025) > 0 or np.quantile(r[4], .975) < 0 for r in results)
    print(f'\nGuessed costs: W from {min(w(r, "guessed") for r in results):.2f} to {max(w(r, "guessed") for r in results):.2f}; '
          f'mean cost at the default costs {mean("guessed", "default_cost"):.2f}; worst regret {mean("guessed", "worst_regret"):.2f}')
    for k in ('robust', 'box_guessed', 'box_robust'):
        print(f'{METHODS[k]}: predicted W {mean(k, "predicted"):.2f}, observed {np.mean([w(r, k) for r in results]):.2f}; '
              f'worst regret {mean(k, "worst_regret"):.2f}')
    print(f'Gain of box + robust over guessed costs: mean {np.mean([w(r, "guessed") - w(r, "box_robust") for r in results]):.2f}, 95% interval {lo:.2f} to {hi:.2f}; '
          f'the interval of a single pair excludes 0 in {excl} of {n}')
    for k in ('kiyani', 'conformal', 'vs_robust', 'ts_robust', 'dir_robust'):
        print(f'Box + robust lower W than {METHODS[k]} in {sum(w(r, "box_robust") < w(r, k) for r in results)} of {n}')


def experiment_main(pool):
    results = pool.map(evaluate_pair, [(g, f, d) for g in ('held', 'fresh') for f, d in GROUPS[g]])
    write([(g, f, d, k, w, m) for g, f, d, out, *_ in results for k, (w, m) in out.items()], Path('results/main.csv'))
    print_table(results)
    print_text_numbers(results)


def experiment_new_data(pool):
    results = pool.map(core, [(g, f, d) for g, pairs in NEW_DATA.items() for f, d in pairs])
    write([(g, f, d, k, w, m) for g, f, d, out in results for k, (w, m) in out.items()], Path('results/new_data.csv'))
    print('\n| Check | Pairs | Lower W than guessed | Mean W guessed | Mean W ours |\n|---|---|---|---|---|')
    for g in NEW_DATA:
        sel = [out for gg, _, _, out in results if gg == g]
        wins = sum(o['box_robust'][0] < o['guessed'][0] for o in sel)
        print(f"| {g} | {len(sel)} | {wins} of {len(sel)} | {np.mean([o['guessed'][0] for o in sel]):.2f} | "
              f"{np.mean([o['box_robust'][0] for o in sel]):.2f} |")
    print('\nPer pair (W guessed, W ours):')
    for g, f, d, out in results:
        print(f"  {g:32s} {READER_NAMES[f]:20s} {d:18s} {out['guessed'][0]:.3f} {out['box_robust'][0]:.3f}")


FACTORS = (1.25, 1.5, 2, 3, 4)
SIZES = (50, 100, 200, 'half', 'all')


def joint_refits(job, replicates=100):
    """Each replicate draws 1 reader run of the pair, resamples its calibration and search splits and its test items, refits
    both calibration stages and rechooses the rule. Returns W(guessed) and W(ours) per replicate."""
    group, family, dataset = job
    runs = [dataset] + [d for f, d in SEED_RERUNS if f == family and d.split('_')[0] == dataset]
    states = [load_pair(family, d) for d in runs]
    base = [Pair(x) for x in states]
    rng, out = np.random.default_rng(42), []
    for _ in range(replicates):
        j = int(rng.integers(len(states)))
        x, P0 = states[j], base[j]
        ci = rng.choice(np.flatnonzero(x['cal']), int(x['cal'].sum()))
        si = rng.choice(np.flatnonzero(x['search']), int(x['search'].sum()))
        x2 = refit(x, ci, si)
        P2, test = Pair(x2), x['test']
        qb = cal.box(x2['q'], x2['o'], ci, P2.corners)
        n = int(test.sum())
        w = rng.multinomial(n, np.full(n, 1 / n)) / n
        rows = np.arange(n)
        ref = np.stack([r[rows, chow(P0.s['q'][test], c)] for r, c in zip(P0.real, P0.settings)]) @ w
        out.append([float((np.stack([r[rows, a] for r in P0.real]) @ w / ref).max())
                    for a in (chow(x2['q'][test], x['costs']), robust(qb, si, test, x['costs']))])
    return group, family, dataset, np.array(out)


def calibration_size(job):
    """W(guessed) and W(ours) with the calibration split cut to 50, 100 or 200 items or half (20 draws each)."""
    group, family, dataset = job
    s = load_pair(family, dataset)
    P0, test, cal_rows = Pair(s), s['test'], np.flatnonzero(s['cal'])
    rng, out = np.random.default_rng(42), []
    for size in SIZES:
        n = len(cal_rows) if size == 'all' else len(cal_rows) // 2 if size == 'half' else size
        if n > len(cal_rows):
            continue
        for _ in range(1 if size == 'all' else 20):
            ci = np.sort(rng.choice(cal_rows, n, replace=False))
            x2 = refit(s, ci)
            qb = cal.box(x2['q'], x2['o'], ci, Pair(x2).corners)
            out.append((size, P0.wm(chow(x2['q'][test], s['costs']))[0], P0.wm(robust(qb, s['search'], test, s['costs']))[0]))
    return group, family, dataset, out


def range_factor(job):
    """W(guessed) and W(ours) when every cost is known only within [default / f, default x f]."""
    group, family, dataset = job
    s, out = load_pair(family, dataset), {}
    for f in FACTORS:
        P = Pair(s, factor=f)
        qb = cal.box(s['q'], s['o'], s['cal'], P.corners)
        out[f] = (P.wm(chow(s['q'][s['test']], s['costs']))[0], P.wm(robust(qb, s['search'], s['test'], s['costs'], f))[0])
    return group, family, dataset, out


def experiment_sensitivity(pool):
    evaluation = [(g, f, d) for g in ('held', 'fresh') for f, d in GROUPS[g]]
    reruns = pool.map(core, [('rerun', f, d) for f, d in SEED_RERUNS])
    wins = sum(out['box_robust'][0] < out['guessed'][0] for *_, out in reruns)
    print(f'Reader reruns: ours below guessed costs in {wins} of {len(reruns)}')
    refits = pool.map(joint_refits, evaluation)
    share = np.mean([(o[:, 1] < o[:, 0]).mean() for *_, o in refits])
    clusters = {}
    for _, _, d, o in refits:
        clusters.setdefault(d, []).append(float(np.mean(o[:, 0] - o[:, 1])))
    clusters = list(clusters.values())
    rng = np.random.default_rng(42)
    boot = [np.mean([v for c in rng.integers(0, len(clusters), len(clusters)) for v in clusters[c]]) for _ in range(1000)]
    lo, hi = np.quantile(boot, [.025, .975])
    print(f'Joint refits: ours below guessed costs in {100 * share:.0f}% of refits; mean gain '
          f'{np.mean([v for c in clusters for v in c]):.2f} ({lo:.2f} to {hi:.2f}, bootstrap over the 4 datasets)')
    factors = pool.map(range_factor, evaluation)
    for f in FACTORS:
        g, b = [x[3][f][0] for x in factors], [x[3][f][1] for x in factors]
        print(f'Range factor {f}: ours below guessed in {sum(y < x for x, y in zip(g, b))} of 12; mean W {np.mean(g):.2f} vs {np.mean(b):.2f}')
    sizes = pool.map(calibration_size, evaluation)
    for size in SIZES:
        sel = [[(g, b) for s_, g, b in out if s_ == size] for *_, out in sizes]
        sel = [np.array(x) for x in sel if x]
        share = np.mean([(x[:, 1] < x[:, 0]).mean() for x in sel])
        pair_wins = sum(x[:, 1].mean() < x[:, 0].mean() for x in sel)
        print(f'Calibration items {size}: ours below guessed in {100 * share:.0f}% of refits, {pair_wins} of {len(sel)} pairs '
              f'on average; mean W {np.mean([x[:, 0].mean() for x in sel]):.2f} vs {np.mean([x[:, 1].mean() for x in sel]):.2f}')


def elicit_pair(job):
    """W of the robust rule over the fixed cost range, over the deployer's stated ranges, and of Chow's rule at their
    centre, with 1 simulated deployer per cost setting of the evaluation."""
    group, family, dataset = job
    s = load_pair(family, dataset)
    P, t = Pair(s), s['test']
    qb = cal.box(s['q'], s['o'], s['cal'], P.corners)
    F = elicit.Fitter(qb, s['search'], t, s['costs'])
    fixed = F.fit(P.corners)
    stated, centre = [], []
    for i, x in enumerate(P.settings):
        lo, hi = elicit.threshold_ranges(x, s['costs'], i)
        stated.append(F.fit(elicit.box_corners(lo, hi)))
        centre.append(chow(qb[t], {k: math.sqrt(lo[k] * hi[k]) for k in lo}))
    w = lambda acts: float(max(P.cost(acts[i], i) / P.ref[i] for i in range(len(P.settings))))
    return family, dataset, dict(fixed=P.wm(fixed)[0], stated=w(stated), centre=w(centre))


def experiment_elicit(pool):
    res = pool.map(elicit_pair, [(g, f, d) for g in ('held', 'fresh') for f, d in GROUPS[g]])
    for k, name in (('fixed', 'Fixed cost range'), ('stated', 'Stated ranges, robust rule refit'), ('centre', 'Chow at the range centre')):
        vals = [r[k] for *_, r in res]
        print(f'{name}: mean W {np.mean(vals):.2f}; below the fixed range in {sum(r[k] < r["fixed"] for *_, r in res)} of 12')


EXPERIMENTS = {'main': experiment_main, 'sensitivity': experiment_sensitivity, 'new-data': experiment_new_data,
               'elicit': experiment_elicit}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('experiment', nargs='?', default='main', choices=EXPERIMENTS)
    ap.add_argument('--workers', type=int, default=8)
    args = ap.parse_args()
    with Pool(args.workers) as pool:
        EXPERIMENTS[args.experiment](pool)


if __name__ == '__main__':
    main()
