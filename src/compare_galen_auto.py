"""
Compare Courtney's hand coding of Galen (Atlas.ti export) with the automatic
tagger's output from the pharmacology-xml project (Claude-detected recipes +
rule-based ingredient tagging, 2026), for the recipes she has coded.

For each hand-coded R-RECIPE:
  - which automatic <recipe> overlaps it (recipe detection)
  - the ingredient set by hand vs by machine (unique stems, group words excluded)
  - recall = share of hand ingredients the machine found
  - precision = share of machine ingredients that are real

Usage: python src/compare_galen_auto.py path/to/Quotation_Manager.xlsx [data/derived/galen_auto_v2.json]
Writes data/derived/galen_hand_vs_auto.csv
"""
import re
import sys
import unicodedata
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DOC = 'galen_b2_12-20_for_atlas.txt'
AUTO = ROOT / 'data/raw/galen_b2_12-20_auto_tagged.xml'
ARTICLES = {'ο', 'η', 'το', 'του', 'της', 'τησ', 'τη', 'τω', 'τον', 'την', 'των', 'τα', 'τασ', 'τουσ', 'τοισ', 'ταισ',
            'αι', 'οι', 'δε', 'και', 'τε', 'μεν', 'γαρ', 'ουν'}
GROUP = ('τηκτ', 'ξηρ', 'λεαν', 'μεταλ', 'λοιπ', 'λελει', 'τριφθ')


def plain(s):
    d = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in d if not unicodedata.combining(c)).lower().replace('ς', 'σ')
    return re.sub(r'[^\w\s]', ' ', s)


def stem(name):
    """First content word of an ingredient name, cut to 4 letters (λιθαργύρου, λιθάργυρον -> λιθα)."""
    words = [w for w in plain(name).split() if w not in ARTICLES and not w.isdigit()]
    if not words:
        return ''
    w = words[0]
    if w.startswith('ι') and len(w) <= 3:      # ἰός, ἰοῦ, ἰόν, ἰῷ (verdigris)
        return 'ιοσ'
    if w.startswith('χαλκιτ'):                  # chalcitis, not copper
        return 'χαλκιτ'
    return w[:4]


def norm(s):
    s = re.sub(r'⟦K\.\d+⟧|\[[\d.]+\]\s?|<[^>]+>', ' ', str(s))
    s = re.sub(r'\s\d+\s', ' ', s)
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', s)).strip()


def main(xlsx, auto_path=AUTO):
    # one long normalized document, so quotations can be placed by global offset
    lines = (ROOT / 'data/derived' / DOC).read_text(encoding='utf-8').split('\n')
    doc, start = '', {}
    for i, l in enumerate(lines, 1):
        start[i] = len(doc)
        if norm(l):
            doc += norm(l) + ' '
    q = pd.read_excel(xlsx)
    q = q[q.Source == DOC].copy()
    q['Codes'] = q['Codes'].fillna('')
    pos = []
    for _, r in q.iterrows():
        t = norm(r['Text Content'])
        p = doc.find(t, start[int(r['Start position'])]) if t else -1
        pos.append((p, p + len(t)) if p >= 0 else (None, None))
    q['a'], q['b'] = zip(*pos)
    q['text'] = q['Text Content'].map(norm)

    # automatic recipes, placed in the same document
    if auto_path.suffix == '.json':
        import json
        raw = [(o['n'], o['text'], o['ings']) for o in json.loads(auto_path.read_text(encoding='utf-8'))]
    else:
        s = auto_path.read_text(encoding='utf-8')
        raw = [(int(n), body, [norm(i) for i in re.findall(r'<ingredient>(.*?)</ingredient>', body, re.S)])
               for n, body in re.findall(r'<recipe n="(\d+)">(.*?)</recipe>', s, re.S)]
    autos = []
    for n, body, ings in raw:
        t = re.sub(r'\s+([.,·])', r'\1', norm(body))
        p = doc.find(' '.join(t.split()[:8]))
        tail = ' '.join(t.split()[-6:])
        e = doc.find(tail, p) if p >= 0 else -1
        autos.append(dict(n=n, a=p, b=e + len(tail) if e >= 0 else p + len(t), ings=[i for i in ings if i]))

    rows = []
    for _, r in q[q.Codes.str.contains('R-RECIPE')].sort_values('a').iterrows():
        if r.a is None:
            continue
        inside = q[(q.a >= r.a) & (q.b <= r.b) & q.Codes.str.contains('R-INGREDIENT')]
        def first(t):
            w = [x for x in plain(t).split() if x not in ARTICLES]
            return w[0] if w else ''
        hand = {stem(t) for t in inside.text if stem(t) and not first(t).startswith(GROUP)}
        hits = [x for x in autos if x['a'] >= 0 and x['a'] < r.b and x['b'] > r.a]
        mach = {stem(i) for x in hits for i in x['ings'] if stem(i)}
        both = hand & mach
        rows.append(dict(
            recipe=r.text[:60], hand_n=len(hand), auto_recipes=','.join(str(x['n']) for x in hits) or 'none',
            auto_n=len(mach), found=len(both),
            recall=round(len(both) / len(hand), 2) if hand else None,
            precision=round(len(both) / len(mach), 2) if mach else None,
            missed=' '.join(sorted(hand - mach)), extra=' '.join(sorted(mach - hand))))
    df = pd.DataFrame(rows)
    df = df[df.hand_n > 0]          # recipes not yet ingredient-coded by hand
    out = ROOT / ('data/derived/galen_hand_vs_auto' + ('_v2' if auto_path.suffix == '.json' else '') + '.csv')
    df.to_csv(out, index=False, encoding='utf-8-sig')
    pd.set_option('display.width', 250, 'display.max_colwidth', 45)
    print(df.to_string(index=False))
    H, F, M = df.hand_n.sum(), df.found.sum(), df.auto_n.sum()
    print(f'\nOverall: hand {H} ingredients, machine {M}, matched {F}: recall {F/H:.2f}, precision {F/M:.2f}')


if __name__ == '__main__':
    # optional second argument: data/derived/galen_auto_v2.json for the improved tagger
    main(sys.argv[1], Path(sys.argv[2]) if len(sys.argv) > 2 else AUTO)
