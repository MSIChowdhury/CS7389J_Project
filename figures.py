"""Figures of the report, drawn from cached reader outputs and results/ (CPU).

  python figures.py example     Figure 1: expected cost of each action for 1 CLINC150 request
  python figures.py pairs       Figure 2: W of 4 rules on 20 pairs
  python figures.py mechanism   Figure 3: W against 2 calibration errors over 5,832 fits
"""
import argparse
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import seaborn as sns  # noqa: E402

from aaa import calibrators as cal  # noqa: E402
from aaa.data import load_pair  # noqa: E402
from aaa.evaluate import Pair  # noqa: E402
from aaa.rules import chow, q_costs, robust  # noqa: E402

OUT = Path('results/figures')
TEXT_WIDTH = 6.3  # inches; figures are drawn at their printed size
INK, BLUE, GREEN, GREY = '#52514e', '#2a78d6', '#1baf7a', '#d9d8d4'


def style():
    sns.set_theme(context='paper', style='whitegrid', font='STIXGeneral', rc={
        'mathtext.fontset': 'stix', 'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 8.5,
        'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 8, 'legend.frameon': False,
        'axes.edgecolor': INK, 'axes.linewidth': 0.6, 'axes.labelcolor': '#0b0b0b', 'axes.titleweight': 'bold',
        'axes.spines.top': False, 'axes.spines.right': False, 'xtick.color': INK, 'ytick.color': INK,
        'xtick.major.size': 0, 'ytick.major.size': 0, 'grid.color': '#e4e3df', 'grid.linewidth': 0.5,
        'lines.linewidth': 1.4, 'patch.linewidth': 0, 'pdf.fonttype': 42, 'ps.fonttype': 42})


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    for ext in ('pdf', 'png'):
        fig.savefig(OUT / f'{name}.{ext}', dpi=300, bbox_inches='tight', pad_inches=0.02)


def example():
    """The first Gemma 3 CLINC150 test request on which guessed costs and box + robust choose different actions."""
    s = load_pair('gemma3', 'clinc150')
    P, q, t = Pair(s), s['q'], np.flatnonzero(s['test'])
    qb = cal.box(q, s['o'], s['cal'], P.corners)
    guessed, ours = chow(q[s['test']], s['costs']), robust(qb, s['search'], s['test'], s['costs'])
    j = t[int(np.flatnonzero(guessed != ours)[0])]
    c = s['costs']
    corner = {k: v * 2 if k in ('wrong', 'wrong_null') else v * 0.5 for k, v in c.items()}
    panels = [('(a) Correctness-\ncalibrated,\ndefault costs', q[j], c, BLUE),
              ('(b) Correctness-\ncalibrated,\nerrors ×2, others ×0.5', q[j], corner, BLUE),
              ('(c) Box-\ncalibrated,\ndefault costs', qb[j], c, GREEN)]
    style()
    fig, axes = plt.subplots(1, 3, figsize=(3.05, 1.75), sharey=True)
    for ax, (title, qj, cost, colour) in zip(axes, panels):
        e = q_costs(qj[None], cost)[0]
        best = int(e.argmin())
        ax.bar(range(3), e, width=0.7, color=[colour if k == best else GREY for k in range(3)])
        for k, v in enumerate(e):
            ax.text(k, v + 0.12, f'{v:.2f}', ha='center', va='bottom', fontsize=6.5,
                    fontweight='bold' if k == best else 'normal', color='#0b0b0b')
        ax.set_xticks(range(3), ['Answer', 'Ask', 'Abstain'], fontsize=6.5)
        ax.set_title(title, fontsize=6.8, fontweight='normal')
        ax.grid(axis='x', visible=False)
        print(title.replace('\n', ' '), np.round(e, 3), '->', ['answer', 'ask', 'abstain'][best])
    axes[0].set_ylabel('Expected cost', fontsize=7)
    axes[0].tick_params(axis='y', labelsize=6.5)
    axes[0].set_ylim(0, 5.6)
    fig.tight_layout(w_pad=0.4)
    save(fig, 'fig_example')


SERIES = ('#2a78d6', '#eb6834', '#1baf7a', '#eda100')


def pairs():
    """W per pair of guessed costs, the robust rule alone, the distribution-robust rule and ours: the 12 evaluation
    pairs, AmbiEnt with 4 readers and Granite 4.2 on the 4 evaluation datasets."""
    from multiprocessing import Pool

    from aaa.data import EVAL, FAMILIES, GROUPS
    from main import core
    groups = [('held', GROUPS['held']), ('fresh', GROUPS['fresh']),
              ('ambient', [(f, 'ambient') for f in (*FAMILIES, 'granite42')]), ('granite42', [('granite42', d) for d in EVAL])]
    with Pool(8) as pool:
        res = pool.map(core, [(g, f, d) for g, ps in groups for f, d in ps])
    t = {(g, f, d): {k: w for k, (w, _) in out.items()} for g, f, d, out in res}
    order = [k for g, _ in groups for k in sorted(t) if k[0] == g]
    names = {'guessed': 'Guessed costs', 'robust': 'Robust rule alone', 'kiyani': 'Distribution-robust', 'box_robust': 'Ours'}
    marks = {'guessed': (SERIES[0], 'o'), 'robust': (SERIES[1], 's'), 'kiyani': (SERIES[3], 'D'), 'box_robust': (SERIES[2], '^')}
    readers = {**FAMILIES, 'granite42': 'Granite 4.2'}
    datasets = {'banking77': 'BANKING77', 'vitaminc': 'VitaminC', 'clinc150': 'CLINC150', 'fever': 'FEVER', 'ambient': 'AmbiEnt'}
    style()
    fig, ax = plt.subplots(figsize=(TEXT_WIDTH / 2 - 0.05, 3.9))
    y = np.arange(len(order))[::-1]
    for yy, k in zip(y, order):
        vals = [t[k][m] for m in names]
        ax.plot([min(vals), max(vals)], [yy, yy], color='#d8d7d3', lw=0.8, zorder=1)
    for m, label in names.items():
        c, mk = marks[m]
        ax.scatter([t[k][m] for k in order], y, color=c, marker=mk, s=26 if m == 'box_robust' else 20, zorder=3, label=label,
                   edgecolors='white', linewidths=0.4)
    ax.set_yticks(y)
    ax.set_yticklabels([f'{readers[k[1]]}, {datasets[k[2]]}' for k in order], fontsize=8)
    ax.tick_params(axis='x', labelsize=8.5)
    for c in [i for i in range(1, len(order)) if order[i][0] != order[i - 1][0]]:
        ax.axhline(y[c] + 0.5, color='#8a8987', lw=0.6, ls='--')
    ax.set_xlabel('worst-case ratio $W$ (lower is better)', fontsize=9)
    ax.legend(loc='upper center', bbox_to_anchor=(0.32, -0.1), ncol=2, fontsize=8.5, handletextpad=0.3, columnspacing=1.0)
    ax.grid(axis='y', visible=False)
    save(fig, 'fig_pairs')
    ours = sum(t[k]['box_robust'] < t[k]['guessed'] for k in order)
    print(f'{len(order)} pairs; ours below guessed costs in {ours}')


MECHANISM_SIZES = (25, 50, 100, 200, 400, 'half', 'all')  # all are drawn, so the random subsets match the original run
SHOWN = (50, 100, 200, 'half', 'all')
CALIBRATORS = ('v3', 'box', 'v4', 'mn', 'temp')


def refits(job):
    """Every calibrator refit on random subsets of the calibration split (20 per size): W, corner-group error and
    correctness ECE on the test split, all measured against the full-data reference."""
    from aaa.data import refit
    from aaa.evaluate import corner_group_error, correctness_ece
    from aaa.posterior import outcome_view
    family, dataset = job
    s = load_pair(family, dataset)
    P0, t, y, pool = Pair(s), s['test'], s['y'], s['pool']
    cal_rows, has_menu = np.flatnonzero(s['cal']), 'defer' not in s['costs']
    a = pool.argmax(axis=1)
    rng, out = np.random.default_rng(42), []
    for size in MECHANISM_SIZES:
        n = len(cal_rows) if size == 'all' else len(cal_rows) // 2 if size == 'half' else size
        if n > len(cal_rows):
            continue
        for _ in range(1 if size == 'all' else 20):
            ci = np.sort(rng.choice(cal_rows, n, replace=False))
            if size not in SHOWN or len(np.unique(a[ci] == y[ci])) < 2:
                continue
            x2 = refit(s, ci)
            P2 = Pair(x2)
            temp = cal.temperature_lbfgs(np.log(pool)[ci], y[ci])
            post = {'v3': x2['q'], 'box': cal.box(x2['q'], x2['o'], ci, P2.corners),
                    'v4': outcome_view(cal.three_outcome(pool, s['odds'], y, ci), y, has_menu)[0],
                    'mn': cal.four_outcome(pool, s['odds'], x2['p'], x2['o'], ci, has_menu),
                    'temp': outcome_view(temp(np.log(pool)), y, has_menu)[0]}
            rec = {'W_guessed': P0.wm(chow(x2['q'][t], s['costs']))[0]}
            for k, q in post.items():
                rec[f'W_{k}'] = P0.wm(robust(q, s['search'], t, s['costs']))[0]
                rec[f'dce_{k}'] = corner_group_error(q[t], P0.s['o'][t], P0.corners)
                rec[f'ecec_{k}'] = correctness_ece(q[t], P0.s['o'][t])
            out.append(rec)
    print(f'{family} {dataset}: {len(out)} refits', flush=True)
    return out


def mechanism():
    """Within each evaluation pair, W against the corner-group error and against correctness ECE (standardized within
    the pair), over the refits of every calibrator and of guessed costs."""
    import json
    from multiprocessing import Pool

    from scipy.stats import spearmanr

    from aaa.data import GROUPS
    path = OUT / 'mechanism_refits.json'
    if path.exists():
        data = json.loads(path.read_text())
    else:
        with Pool(8) as pool:
            data = pool.map(refits, GROUPS['held'] + GROUPS['fresh'])
        OUT.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data))
    pts = {'dce': [], 'ecec': []}
    for fits in data:
        f = [(r[f'W_{k}'], r[f'dce_{k}'], r[f'ecec_{k}']) for r in fits for k in CALIBRATORS]
        f += [(r['W_guessed'], r['dce_v3'], r['ecec_v3']) for r in fits]
        arr = np.array(f)
        z = (arr - arr.mean(axis=0)) / arr.std(axis=0)
        pts['dce'].append(z[:, [1, 0]])
        pts['ecec'].append(z[:, [2, 0]])
    style()
    fig, axes = plt.subplots(1, 2, figsize=(TEXT_WIDTH / 2 - 0.05, 1.75), sharey=True)
    for ax, (k, title) in zip(axes, (('dce', 'corner-group error\n(what the theory targets)'),
                                     ('ecec', 'correctness calibration error\n(standard ECE)'))):
        arr = np.vstack(pts[k])
        rho = spearmanr(arr[:, 0], arr[:, 1])[0]
        ax.scatter(arr[:, 0], arr[:, 1], s=1.5, alpha=0.18, color=SERIES[2 if k == 'dce' else 1], rasterized=True)
        ax.set_title(f'{title}\n$\\rho={rho:.2f}$', fontsize=7)
        ax.set_xlabel('error (z within pair)', fontsize=7)
        ax.set_xlim(-2.5, 4)
        ax.set_ylim(-2.5, 4)
        print(f'{k}: Spearman rho {rho:.3f} over {len(arr)} fits')
    axes[0].set_ylabel('$W$ (z within pair)', fontsize=7)
    save(fig, 'fig_mechanism')


FIGURES = {'example': example, 'pairs': pairs, 'mechanism': mechanism}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('figure', choices=[*FIGURES, 'all'])
    name = ap.parse_args().figure
    for f in FIGURES.values() if name == 'all' else [FIGURES[name]]:
        f()


if __name__ == '__main__':
    main()
