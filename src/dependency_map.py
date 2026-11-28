"""
Dependency map of the Stereometrica sample.

Explicit links come from data/derived/hero_links_explicit.csv (resolved by hand
from P-CROSSREF, "Ἄλλως", corrections and carried results; edit that file).
Implicit links are computed: each problem's coded steps (hero_arith_check.csv)
are searched for shared routines, and each use of a routine is linked to its
previous use. Appeals to authority come from P-AUTH.

Usage: python src/dependency_map.py
  (run check_atlas_export.py and check_hero_arith.py on the latest export first)
Writes data/derived/hero_dependencies.csv and notes/fig_dependency_map.png
"""
import re
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / 'data/derived'

# routine name, test on the chapter's operator string / step texts / full text
ROUTINES = [
    ('circle area (d² × 11 ÷ 14)', lambda o, s, t: re.search(r'×11 → ×1/14|×11/14', o)),
    ('sphere rule (× 11 ÷ 21)', lambda o, s, t: re.search(r'×11 → (÷21|×1/21)|×11/21', o)),
    ('hemisphere ÷ 42, quarter ÷ 84', lambda o, s, t: re.search(r'×11 → (÷42|×1/42|×1/84)', o)),
    ('mean of two (add, halve)', lambda o, s, t: any(re.search(r'σύνθες|συντιθ|μίξας|ὁμοῦ|^\+', a) and re.search(r'∠', b)
                                                     for a, b in zip(s, s[1:]))),
    ('square root (right triangle)', lambda o, s, t: '√' in o or re.search(r'πλευρὰ τετρ', t)),
    ('one third (cone, pyramid)', lambda o, s, t: re.search(r'×1/3|1/3 of', o)),
    ('one sixth (II.60 error)', lambda o, s, t: any(re.search(r'(τὸ|λάμβανε)\s*(\[[^\]]*\]\s*)?ϛ', a) for a in s)),
    ('method of parts', lambda o, s, t: re.search(r'ths', o)),
]
EXPLICIT_COLORS = {'pointer': '#2a78d6', 'another way': '#eb6834', 'correction': '#eb6834', 'carried result': '#1baf7a'}
INK, MUTED, GRID = '#222222', '#6b6b6b', '#d9d9d6'
WITNESS = {  # sample design (codebook section B)
    **{c: 'CM' for c in ['I.1', 'I.2', 'I.4', 'I.13', 'I.21']},
    **{c: 'CM+S' for c in ['I.12', 'I.15', 'I.25', 'I.30', 'I.42']},
    **{c: 'S' for c in ['I.55', 'I.56', 'I.57', 'I.59', 'I.60', 'I.63', 'I.65']},
}


def key(ch):
    b, n = ch.split('.')[:2]
    return (1 if b == 'I' else 2, int(n))


def xpos(ch):
    b, n = key(ch)
    return n if b == 1 else 72 + n


def main():
    q = pd.read_csv(D / 'atlas_quotations.csv').fillna('')
    q = q[q.source.str.startswith('stereom')]
    a = pd.read_csv(D / 'hero_arith_check.csv').fillna('')
    text = {}
    for l in (D / 'stereometrica_for_atlas.txt').read_text(encoding='utf-8').split('\n'):
        m = re.match(r'\[([IV]+\.\d+)\.[^\]]*\]\s?(.*)', l)
        if m: text[m.group(1)] = text.get(m.group(1), '') + ' ' + m.group(2)
    chapters = sorted({c.rsplit('.', 1)[0] for c in q.chapter if c}, key=key)
    a['ch'] = a.section.str.rsplit('.', n=1).str[0]

    # implicit: routines
    uses = []
    for ch in chapters:
        g = a[a.ch == ch]
        o = ' → '.join(g.operator); s = list(g.operation)
        for name, test in ROUTINES:
            if test(o, s, text.get(ch, '')):
                uses.append((name, ch))
    edges = []
    for name, _ in ROUTINES:
        seq = [c for n, c in uses if n == name]
        for p, c in zip(seq, seq[1:]):
            edges.append(dict(source=c, target=p, kind='implicit', type=name, words='', note='previous use of the same routine'))
    ex = pd.read_csv(D / 'hero_links_explicit.csv', encoding='utf-8-sig').fillna('')
    for r in ex.itertuples():
        edges.append(dict(source=r.source.rsplit('.', 1)[0], target=r.target if r.target == 'circles' else r.target.rsplit('.', 1)[0],
                          kind='explicit', type=r.type, words=r.words, note=r.note))
    auth = [(r.chapter.rsplit('.', 1)[0], r.text) for r in q[q.codes.str.contains('P-AUTH')].itertuples()]
    named = {ch for ch, t in auth if re.search('Ἀρχιμήδ|Εὐκλείδ|Πατρικ', t)}
    auth = [(ch, t) for ch, t in auth if ch not in named or re.search('Ἀρχιμήδ|Εὐκλείδ|Πατρικ', t)]
    for ch, t in auth:
        who = 'Archimedes' if 'Ἀρχιμήδ' in t else 'Euclid' if 'Εὐκλείδ' in t else 'Patricius' if 'Πατρικ' in t else 'unnamed'
        edges.append(dict(source=ch, target=who, kind='authority', type='appeal', words=t, note=''))
    E = pd.DataFrame(edges)
    E.to_csv(D / 'hero_dependencies.csv', index=False, encoding='utf-8-sig')

    # ---- figure
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9})
    fig, (top, bot) = plt.subplots(2, 1, figsize=(15, 8.6), gridspec_kw={'height_ratios': [1.15, 1]}, sharex=True)
    fig.patch.set_facecolor('white')
    extra = {'circles': -6, 'I.59': xpos('I.59')}
    X = {c: xpos(c) for c in chapters} | extra
    # top: explicit arcs above a baseline
    for c in chapters:
        top.plot(X[c], 0, 'o', ms=6, color=INK, zorder=3)
    top.plot(X['I.59'], 0, 'o', ms=6, mfc='white', mec=INK, zorder=3)
    top.plot(X['circles'], 0, 's', ms=7, mfc='white', mec=INK, zorder=3)
    top.text(X['circles'], -0.6, 'circles\n(not in the\nStereometrica)', ha='center', va='top', fontsize=8, color=MUTED)
    top.annotate('I.59 (not in sample)', (X['I.59'], 0), xytext=(X['I.59'] - 4, -3.4), ha='right', va='center', fontsize=8, color=MUTED,
                 arrowprops=dict(arrowstyle='-', color=MUTED, lw=0.6))
    maxh = 0
    done = {}
    for r in E[E.kind == 'explicit'].itertuples():
        x1, x2 = X[r.source], X[r.target]
        w = abs(x1 - x2) or 1.2
        h = max(1.2, 1.6 * w ** 0.5); maxh = max(maxh, h / 2)
        k = (min(x1, x2), max(x1, x2)); n = done.get(k, 0); done[k] = n + 1
        h += n * 1.2
        top.add_patch(Arc(((x1 + x2) / 2, 0), w, h, theta1=0, theta2=180, lw=2, color=EXPLICIT_COLORS[r.type], zorder=2))
    top.set_ylim(-4.2, maxh + 4)
    top.axis('off')
    for t, c in [('points back to a method, table or problem', '#2a78d6'), ('another way / correction', '#eb6834'), ('result carried over', '#1baf7a')]:
        top.plot([], [], color=c, lw=2, label=t)
    top.legend(loc='upper left', frameon=False, fontsize=9, title='Explicit links (the text says so)', title_fontsize=9, alignment='left')
    # witness tags under each chapter
    for c in chapters:
        top.text(X[c], -0.6, c, rotation=90, ha='center', va='top', fontsize=8, color=INK)
    # bottom: routine tracks
    names = [n for n, _ in ROUTINES] + ['appeal to authority']
    for i, name in enumerate(names):
        y = len(names) - i
        bot.axhline(y, color=GRID, lw=0.6, zorder=0)
        bot.text(-44, y, name, ha='left', va='center', fontsize=9, color=INK)
        if name == 'appeal to authority':
            for j, (ch, t) in enumerate(sorted(auth, key=lambda z: X[z[0]])):
                who = 'Archim.' if 'Ἀρχιμήδ' in t else 'Euclid' if 'Εὐκλείδ' in t else 'Patric.' if 'Πατρικ' in t else '·'
                bot.plot(X[ch], y, 'D', ms=6, color=INK)
                bot.text(X[ch], y + (0.32 if j % 2 == 0 else -0.5), who, ha='center', fontsize=7, color=MUTED)
            continue
        seq = [c for n, c in uses if n == name]
        if len(seq) > 1:
            bot.plot([X[c] for c in seq], [y] * len(seq), color=INK, lw=1.2, zorder=1)
        for j, c in enumerate(seq):
            bot.plot(X[c], y, 'o', ms=8, mfc='white' if j == 0 else INK, mec=INK, mew=1.5, zorder=2)
    bot.set_ylim(0.3, len(names) + 0.8)
    bot.set_yticks([]); bot.set_xticks([])
    for s in bot.spines.values(): s.set_visible(False)
    bot.text(-44, len(names) + 0.65, 'Implicit links: shared routines (open circle = first use in the sample; line joins later uses)',
             fontsize=9, color=INK, fontweight='bold')
    for c in chapters:
        bot.axvline(X[c], color=GRID, lw=0.4, zorder=0)
    bot.axvline(70, color=MUTED, lw=1, ls=(0, (2, 2)))
    bot.text(36, 0.35, 'Book I', ha='center', color=MUTED); bot.text(72 + 32, 0.35, 'Book II', ha='center', color=MUTED)
    top.set_xlim(-45, 72 + 62)
    fig.suptitle('Stereometrica sample: how problems depend on one another', x=0.02, ha='left', fontsize=13, fontweight='bold')
    fig.text(0.02, 0.935, 'Problems placed by chapter number (Heiberg). Routines found by script from the coded steps; explicit links resolved by hand.',
             fontsize=9, color=MUTED)
    plt.tight_layout(rect=(0, 0, 1, 0.93))
    out = ROOT / 'notes/fig_dependency_map.png'
    fig.savefig(out, dpi=200)
    print(E.groupby(['kind', 'type']).size().to_string())
    print('\nRoutine uses:')
    for name, _ in ROUTINES:
        print(f'  {name}: ' + ', '.join(c for n, c in uses if n == name))


if __name__ == '__main__':
    main()
