"""
Slide figure: which parts of the script each unit fills, Stereometrica vs Metrica.

Units are the P-PROBLEM spans of the gold sample. A quotation belongs to the
unit whose span (in the same Atlas.ti paragraph) contains it. For each part of
the script, the figure shows the share of units in each text that have it.

Usage: python src/fig_slots_compare.py
Writes notes/slides/fig_slots_compare.png and data/derived/hero_slots_by_unit.csv
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
SLOTS = [('P-QUESTION', 'question'), ('P-PROCEDURE', 'procedure marker'), ('P-OPERATION', 'computation'),
         ('P-RESULT', 'result'), ('P-CONSTRUCTION', 'construction'), ('P-PROOF', 'proof'),
         ('P-RULE', 'general rule'), ('P-CROSSREF', 'pointer to another unit'), ('P-AUTH', 'appeal to an authority'),
         ('P-COMMENT', 'comment on methods')]
TEXTS = [('stereometrica_for_atlas.txt', 'Stereometrica', '#7d7c78'), ('metrica_for_atlas.txt', 'Metrica', '#2a78d6')]
INK, MUTED, GRID = '#222222', '#6b6b6b', '#e4e3df'


def units_for(df, paras):
    """Units may run over several Atlas.ti paragraphs: search in the whole text."""
    keys = sorted(paras)
    full, off = '', {}
    for k in keys:
        off[k] = len(full)
        full += paras[k] + '\n'
    probs = df[df.Codes.str.contains('P-PROBLEM', na=False)]
    spans = []
    for _, p in probs.iterrows():
        t = str(p['Text Content'])
        a = full.find(t[:80], off.get(p['Start position'], 0))
        if a >= 0:
            spans.append((a, a + len(t), p.Number, p['Start position']))
    spans.sort()
    codes = {sp[2]: set() for sp in spans}
    for _, q in df.iterrows():
        if pd.isna(q.Codes) or 'P-PROBLEM' in q.Codes:
            continue
        t = str(q['Text Content'])
        i = full.find(t, off.get(q['Start position'], 0))
        while i >= 0:
            hit = [sp for sp in spans if sp[0] <= i < sp[1]]
            if hit:
                for c in q.Codes.split(', '):
                    codes[hit[-1][2]].add(c.strip())
                break
            i = full.find(t, i + 1)
    rows = [{'para': pa, 'unit': n, 'start': a, **{c: (c in codes[n]) for c, _ in SLOTS}} for a, b, n, pa in spans]
    return pd.DataFrame(rows)


def paragraphs(fname):
    lines = (ROOT / 'data/derived' / fname).read_text(encoding='utf8').split('\n')
    return {i + 1: l for i, l in enumerate(lines)}


def main():
    x = pd.read_excel(ROOT / 'data/derived/Modular Texts analysis - Quotation Manager.xlsx')
    out = []
    for fname, label, _ in TEXTS:
        u = units_for(x[x.Source == fname], paragraphs(fname))
        u['text'] = label
        out.append(u)
    u = pd.concat(out)
    u.to_csv(ROOT / 'data/derived/hero_slots_by_unit.csv', index=False)
    n = u.groupby('text').size()
    share = u.groupby('text')[[c for c, _ in SLOTS]].mean()
    fig, ax = plt.subplots(figsize=(13.33, 5.4), dpi=200)
    k = len(SLOTS)
    for i, (c, lab) in enumerate(SLOTS):
        y = k - 1 - i
        a, b = share.loc['Stereometrica', c], share.loc['Metrica', c]
        ax.plot([0, 1], [y, y], color=GRID, lw=1, zorder=0)
        ax.plot([a, b], [y, y], color='#b8b7b2', lw=2.5, zorder=1)
        for v, (_, nm, col) in zip((a, b), TEXTS):
            ax.scatter([v], [y], s=110, color=col, zorder=3, edgecolor='white', linewidth=1.5)
        ax.text(-0.02, y, lab, ha='right', va='center', fontsize=12, color=INK)
        ax.text(1.02, y, f'{a:.0%}  vs  {b:.0%}', ha='left', va='center', fontsize=10.5, color=MUTED)
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.7, k - 0.3)
    ax.set_xticks([0, .25, .5, .75, 1])
    ax.set_xticklabels(['0', '25%', '50%', '75%', 'all units'], color=MUTED)
    ax.tick_params(axis='y', left=False, labelleft=False)
    for s in ['top', 'right', 'left']:
        ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color('#b8b7b2')
    for _, nm, col in TEXTS:
        ax.scatter([], [], s=90, color=col, label=f'{nm} ({n[nm]} units)')
    ax.legend(loc='lower left', bbox_to_anchor=(0, 1.0), ncol=2, frameon=False, fontsize=11)
    fig.suptitle('Both collections compute; the Metrica adds construction and proof, and cites and comments far more often',
                 x=0.01, ha='left', fontsize=14, fontweight='bold', color=INK)
    fig.text(0.01, 0.885, 'Share of coded units (gold sample) in which each part of the script appears; Stereometrica I.21.3 (Patricius) not yet recoded as a comment',
             fontsize=10.5, color=MUTED)
    fig.subplots_adjust(left=0.22, right=0.86, top=0.78, bottom=0.08)
    p = ROOT / 'notes/slides/fig_slots_compare.png'
    fig.savefig(p, facecolor='white')
    print(p)
    print(n.to_string())
    print(share.round(2).to_string())


if __name__ == '__main__':
    main()
