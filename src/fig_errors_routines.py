"""
Slide figure: the method errors of the Stereometrica sample sit on shared routines.

Rows are routines (uses from hero_dependencies.csv, plus the ⅙ rule of II.60);
x is the chapter, Book II after Book I. Method errors (hero_errors.csv, kind =
method) are marked on the routine they use; corrections inside the collection
are drawn as arrows back to the faulty uses.

Usage: python src/fig_errors_routines.py  (after dependency_map.py)
Writes notes/slides/fig_errors_routines.png
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
INK, MUTED, GRID = '#222222', '#6b6b6b', '#e4e3df'
USE, ERR, FIX = '#7d7c78', '#e34948', '#1baf7a'


def xpos(ch):
    b, n = ch.split('.')[:2]
    return int(n) if b == 'I' else 72 + int(n)


ROWS = [  # label, routine name in hero_dependencies.csv (or explicit uses)
    ('mean of two (add, halve)', 'mean of two (add, halve)'),
    ('sphere rule (× 11 ÷ 21)', 'sphere rule (× 11 ÷ 21)'),
    ('circle area (d² × 11 ÷ 14)', 'circle area (d² × 11 ÷ 14)'),
    ('⅙ or ⅓ of area × height (II.60)', ['II.60']),
    ('method of parts', 'method of parts'),
]
ERRORS = {  # row label -> (chapter, short label)
    'mean of two (add, halve)': [('I.15', ''), ('I.21', 'I.15, I.21.1: frustum and column on the mean diameter'),
                                 ('II.17', 'II.17 mean of end areas')],
    'sphere rule (× 11 ÷ 21)': [('I.2', 'I.2.2 "always" rule read off d = 7')],
    '⅙ or ⅓ of area × height (II.60)': [('II.60', 'II.60.1–2, .5 halve twice')],
}


def main():
    d = pd.read_csv(ROOT / 'data/derived/hero_dependencies.csv')
    imp = d[d.kind == 'implicit']
    fig, ax = plt.subplots(figsize=(13.33, 5.6), dpi=200)
    n = len(ROWS)
    for i, (label, src) in enumerate(ROWS):
        y = n - 1 - i
        uses = src if isinstance(src, list) else sorted(set(imp[imp.type == src].source) | set(imp[imp.type == src].target), key=xpos)
        xs = [xpos(c) for c in uses]
        ax.plot([min(xs) - 1, max(xs) + 1], [y, y], color=GRID, lw=6, solid_capstyle='round', zorder=1)
        ax.scatter(xs, [y] * len(xs), s=70, color=USE, zorder=3, edgecolor='white', linewidth=1.5)
        ax.text(-3, y, label, ha='right', va='center', fontsize=11, color=INK)
        for j, (c, txt) in enumerate(ERRORS.get(label, [])):
            x = xpos(c)
            ax.scatter([x], [y], s=150, marker='D', color=ERR, zorder=4, edgecolor='white', linewidth=1.5)
            ax.text(x, y + 0.32, txt, ha='center', va='center', fontsize=9.5, color=INK)
    # corrections
    ym = n - 1
    for tgt in ['I.15']:
        a = FancyArrowPatch((xpos('I.21') + 0.6, ym - 0.12), (xpos(tgt) + 0.6, ym - 0.12), connectionstyle='arc3,rad=-0.45',
                            arrowstyle='-|>', mutation_scale=14, color=FIX, lw=1.6, zorder=2)
        ax.add_patch(a)
    ax.text(24, ym - 0.45, 'I.21.3 Patricius: "the ancients did not combine the two diameters"', ha='left', va='center', fontsize=9.5, color=FIX)
    y6 = n - 4
    ax.annotate('II.60.6 states the correct ⅓ rule', xy=(xpos('II.60') + 0.8, y6), xytext=(xpos('II.60') - 30, y6 - 0.45),
                fontsize=9.5, color=FIX, arrowprops=dict(arrowstyle='-|>', color=FIX, lw=1.6))
    ys = n - 2
    ax.annotate('I.4.1 gives the general rule', xy=(xpos('I.2') + 0.8, ys - 0.08), xytext=(14, ys - 0.5),
                fontsize=9.5, color=FIX, arrowprops=dict(arrowstyle='-|>', color=FIX, lw=1.6))
    ax.text(xpos('II.18') + 3, n - 5, 'II.14–18: no errors', va='center', fontsize=9.5, color=MUTED)
    ax.axvline(70, color=GRID, lw=1)
    ax.text(35, -0.85, 'Book I', ha='center', color=MUTED, fontsize=10.5)
    ax.text(72 + 35, -0.85, 'Book II', ha='center', color=MUTED, fontsize=10.5)
    ax.set_xlim(-2, 72 + 64)
    ax.set_ylim(-1.1, n - 0.4)
    ax.axis('off')
    ax.scatter([], [], s=70, color=USE, label='use of the routine')
    ax.scatter([], [], s=110, marker='D', color=ERR, label='method error')
    ax.plot([], [], color=FIX, lw=1.6, label='correction in the collection')
    ax.legend(loc='upper left', bbox_to_anchor=(0.0, 1.06), ncol=3, frameon=False, fontsize=10)
    fig.suptitle('The method errors sit on shared routines, and the collection corrects some of them',
                 x=0.01, ha='left', fontsize=14, fontweight='bold', color=INK)
    fig.tight_layout(rect=(0.17, 0, 1, 0.95))
    out = ROOT / 'notes/slides/fig_errors_routines.png'
    fig.savefig(out, facecolor='white')
    print(out)


if __name__ == '__main__':
    main()
