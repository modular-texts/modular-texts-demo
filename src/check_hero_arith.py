"""
First arithmetic check for the Stereometrica coding.

For each P-OPERATION quotation, find the result the text gives right after it
(γίνονται / γίνεται / ἔστι / λοιπόν + numeral), recompute the step from the
previous result, and compare. Corrections in stereometrica_corrections.csv are
applied first.

Usage: python src/check_hero_arith.py path/to/Quotation_Manager.xlsx
"""
import csv, re, sys
from fractions import Fraction as F
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from greek_numerals import extract_numbers, parse_integer
from check_atlas_export import norm

ROOT = Path(__file__).resolve().parents[1]
DOC = 'stereometrica_for_atlas.txt'
# a value stated outside any coded step, e.g. an area taken from an earlier passage
STATED = re.compile(r'ἐμβαδ\w*\s+(?:\S+\s+){0,8}?ποδῶν\s+([^·.;]+)|ἀριθμῷ\s+([^·.;]+)')
RES = re.compile(r'(?:γίνονται|γίνεται|ἔστι δὲ|λοιπὸν|λοιπά|ἔσται ἡ \w+ ποδῶν|εἰσὶ δὲ)\s+(?:πόδες\s+)?([^·.;]+)')

def corrections():
    with open(ROOT / 'data/derived/stereometrica_corrections.csv', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def value(s):
    s = s.replace('÷', ' ').replace('κὲ', 'κε')
    nums = extract_numbers(s)
    # myriads: "α ,ε" = 1 myriad + 5000 = 15,000; "η ,δ" = 84,000
    # also "β σϙε" = 20,295 and "α ,θ Ϡν" = 19,950: a units numeral followed by whole numbers
    if len(nums) >= 2 and nums[0][1] < 10 and nums[0][1].denominator == 1 \
            and re.match(r'^\s*' + re.escape(nums[0][0]) + r'\s+' + re.escape(nums[1][0]), s):
        rest = []
        for tok, v in nums[1:]:
            if v.denominator != 1 or re.search(r'[´΄ʹ]', tok): break
            rest.append(tok)
        if rest:
            low = extract_numbers(''.join(rest))
            if low and low[0][1] < 10000:
                return nums[0][1] * 10000 + low[0][1]
    return nums[0][1] if nums else None

DIMWORDS = r'(διαμετρ|διάμετρ|ὕψ|ὔψ|μῆκ|πλάτ|βάθ|βαθμ|περίμετρ)'


def dimkey(w):
    return w[:4].replace('ὔψ', 'ὕψ')


def operator(op, dims={}):
    """Return (name, function of the running value) for an operation span."""
    p = op
    if re.search(r'ἀφαιρ|ὑφαιρ|ὕφειλε|ὕφελε|ἄφελε|ἀφελ', p):
        m = re.search(r'ἀπὸ τῶν\s+(.+?)(?:\s+τὴν|\s+τὰ|$)', p)
        base = value(m.group(1)) if m else None
        rest = p.replace(m.group(0), ' ') if m else p
        sub = value(re.sub(r'ἀφαιρ\S*|ὑφαιρ\S*|ὕφ\S*|ἄφελε|τὴν|τὰ|ἐξ ὧν|τούτων|\[.*\]', ' ', rest))
        if sub is not None and re.search(r'\[.*ἑαυτ.*\]', p):
            sub = sub * sub      # 'take away the 5 times themselves'
        if base is not None and sub is not None: return '−', lambda x: base - sub
        if base is not None: return '−', lambda x: base - x
        if sub is not None: return '−', lambda x: x - sub
    m = re.search(r'προστίθ\S*.*?τοῖς\s+(\S+)', p)
    if m and value(m.group(1)) is not None:
        n = value(m.group(1)); return f'+{n}', lambda x: x + n
    num = lambda: value(re.split(r'ἐπὶ|παρὰ', p)[-1])
    # Book II: mixed numbers turned into parts ("the 6¼ into 4ths" = 25)
    m = re.search(r'(?:τὰ|τοὺς)\s+(.+?)\s+εἰς\s+(\S+)$', p)
    if m and not re.search(r'μ[εέ]ρ', p) and value(m.group(1)) is not None and value(m.group(2)) is not None:
        a, n = value(m.group(1)), value(m.group(2)); return f'→{n}ths', lambda x: a * n
    if re.search(r'(μέρη|μόρια)\s+δι.\s*ἀλλήλων', p): return 'denominators', None   # filled in by main()
    if re.search(r'δι.\s*ἀλλήλων', p): return '× each other', None
    m = re.search(r'πολυπλασ\S*\s+(?:νῦν\s+)?(?:τὰ|τοὺς)\s+(\S+)\s+ἐπὶ\s+(?:τὰ|τοὺς)\s+(\S+)', p)
    if m and value(m.group(1)) is not None and value(m.group(2)) is not None:
        a, b = value(m.group(1)), value(m.group(2)); return f'{a}×{b}', lambda x: a * b
    m = re.search(r'μ[εέ]ρ\S*\s+εἰς\s+(?:τὸν\s+|τὰ\s+)?(\S+)', p)
    if m and value(m.group(1)) is not None:
        n = value(m.group(1)); return f'÷{n}', lambda x: x / n
    m = re.search(r'προστιθ\S*\s+τὸ\s+(βάθ|ὕψ|μῆκ|πλάτ)', p)
    if m and m.group(1) in dims:
        n = dims[m.group(1)]; return f'+{m.group(1)}', lambda x: x + n
    m = re.search(r'(?:λάμβανε|λαβὲ|λήψῃ|λαμβάνω)\s+(?:τὸ\s+)?(\S+[´΄ʹ])', p)
    if m and value(m.group(1)) is not None:
        fr = value(m.group(1)); return f'×{fr}', lambda x: x * fr
    for w, k in (('ἑπτάκις', 7), ('τρισσάκις', 3), ('τρίς', 3), ('πεντάκις', 5), ('ἑξάκις', 6), ('ὀκτάκις', 8), ('ἐννάκις', 9)):
        if w in p: return f'×{k}', lambda x, k=k: x * k
    if 'πλευρὰ τετράγων' in p: return '√', lambda x: x ** 0.5
    if 'δακτύλους' in p: return '×4 (fingers)', lambda x: x * 4
    pair = re.search(r'(?:τουτέστι|πλάτη|πάχη|διαμέτρους)\s+(τὰ\s+.+?καὶ\s+τὰ\s+\S+|.+?καὶ\s+\S+)$', p)
    if pair and re.search(r'σύνθες|συντιθ|μίξας|ὁμοῦ|ὁμοίως', p):
        ns = [v for _, v in extract_numbers(pair.group(1))]
        if len(ns) >= 2: return '+', lambda x, ns=ns: sum(ns)
    if 'ἐφ᾿ ἑαυτ' in p or 'ἐφ’ ἑαυτ' in p:
        own = value(re.sub(r'ἐφ’ ἑαυτ\S*|ἐφ᾿ ἑαυτ\S*', ' ', p))
        if own is not None: return 'square', lambda x, own=own: own * own
        return 'square', lambda x: x * x
    if 'κυβ' in p: return 'cube', lambda x: x ** 3
    if re.search(r'ἐνδεκάκις κα[΄´ʹ\']', p): return '×11/21', lambda x: x * 11 / 21
    if re.search(r'(ἐνδεκάκις|ἑνδεκάκις|δεκάκις καὶ ἅπαξ).*τὸ ιδ', p): return '×11/14 (two steps)', lambda x: x * 11 / 14
    if re.search(r'σύνθες|συντιθ|μίξας|ὁμοῦ', p):
        ns = [v for _, v in extract_numbers(p)]
        if len(ns) >= 2: return '+', lambda x, ns=ns: sum(ns)
    if 'δεκάκις καὶ ἅπαξ' in p or 'ἑνδεκάκις' in p or 'ἐνδεκάκις' in p: return '×11', lambda x: x * 11
    if re.search(r'\bδίς|\bθὶς', p): return '×2', lambda x: x * 2
    if 'τετράκις' in p: return '×4', lambda x: x * 4
    if 'παρὰ' in p and num(): n = num(); return f'÷{n}', lambda x: x / n
    if 'ἐπὶ' in p and num(): n = num(); return f'×{n}', lambda x: x * n
    dm = [dimkey(w) for w in re.findall(DIMWORDS, p)]
    if len(dm) >= 2 and all(d in dims for d in dm[:2]) and not re.search(r'ταῦτα|τούτων|τούτους', p):
        a, b = dims[dm[0]], dims[dm[1]]; return '×dims', lambda x: a * b
    if dm and dm[-1] in dims and re.search(r'ἐπὶ', p):
        n = dims[dm[-1]]; return f'×{dm[-1]}', lambda x: x * n
    m2 = re.search(r'ἀπὸ τῶν\s+(\S+).*?τὸ\s+(\S+[´΄ʹ])', p)
    if m2 and value(m2.group(1)) is not None and value(m2.group(2)) is not None:
        n, fr = value(m2.group(1)), value(m2.group(2)); return f'{fr} of {n}', lambda x: n * fr
    m = re.search(r'(?:τὸ|ὧν)\s+(.+?)(?:\s+τῶν\s+.*)?$', p)
    if m and value(m.group(1)) is not None:
        fr = value(m.group(1)); return f'×{fr}', lambda x: x * fr
    return None, None

def main(xlsx):
    lines = (ROOT / 'data/derived' / DOC).read_text(encoding='utf-8').split('\n')
    corr = corrections()
    q = pd.read_excel(xlsx); q = q[q.Source == DOC]
    q = q[q.Codes.fillna('').str.contains('P-OPERATION')]
    out = []
    for para, g in q.groupby('Start position'):
        line = lines[int(para) - 1]
        sec = re.match(r'\[([^\]]+)\]', line).group(1)
        for c in corr:
            if c['section'] == sec: line = line.replace(c['printed'], c['read'])
        text = norm(re.sub(r'^\[[^\]]+\]\s*', '', line))
        chap = sec.rsplit('.', 1)[0]
        ctx = ' '.join(norm(l) for l in lines if l.startswith(f'[{chap}.'))
        dims = {}
        for m in re.finditer(r'(διαμέτρ|διάμετρ|ὕψ|μῆκ|πλάτ|βάθ|βαθμ|περιμέτρ|περίμετρ)\w*\s+(?:\S+\s+){0,4}?(?:ποδῶν|ἀριθμῷ)\s+(\S+)', ctx):
            v = value(m.group(2))
            if v is not None: dims.setdefault(m.group(1)[:4].replace('διαμ', 'διαμ'), v)
        dims = {k.replace('διαμ', 'διάμ') if k.startswith('διαμ') else k: v for k, v in dims.items()} | dims
        for a, b in (('διαμ', 'διάμ'), ('διάμ', 'διαμ'), ('ὔψ', 'ὕψ')):
            for k in [k for k in dims if k.startswith(a)]:
                dims.setdefault(k.replace(a, b), dims[k])
        parts = []    # factors of the Book II conversions into parts
        steps = []; taken = []
        g = g.assign(_n=g.Number.str.split(':').str[1].astype(int)).sort_values('_n')
        for _, r in g.iterrows():
            t = str(r['Text Content'])
            for c in corr:
                if c['section'] == sec: t = t.replace(c['printed'], c['read'])
            t = norm(t); p = -1
            for mm in re.finditer(re.escape(t), text):
                if not any(mm.start() < b and mm.end() > a for a, b in taken):
                    p = mm.start(); break
            if p < 0: p = text.find(t)
            if p >= 0: taken.append((p, p + len(t)))
            steps.append((p, t))
        steps.sort()
        prev = None; last_end = 0
        nested = set()
        for i, (p, t) in enumerate(steps[:-1]):
            q, u = steps[i + 1]
            if re.search(r'ἀφαιρ|ὑφαιρ|ὕφειλε|ὕφελε|ἄφελε', t) and p <= q < p + len(t):
                nested.add(q)
                steps[i] = (p, t + ' [' + u + ']')
        if not RES.search(text):
            for p, t in steps:
                out.append((sec, t, operator(t)[0] or '?', '', '', 'no numbers in this section (a rule)'))
            continue
        for p, t in steps:
            if p in nested:
                out.append((sec, t, 'nested', '', '', 'inside the step before')); continue
            # a value stated between the previous step's result and this step replaces the chain
            gap = text[last_end:p]
            first = RES.search(gap)
            later = [m for m in STATED.finditer(gap) if not first or m.start() > first.start()]
            if later and value(later[-1].group(1) or later[-1].group(2)) is not None:
                prev = value(later[-1].group(1) or later[-1].group(2))
                if later[-1].group(1):
                    out.append((sec, norm(later[-1].group(0))[:50], 'stated', '', f'{float(prev):.6g}', 'delegated: value given without its operation'))
            last_end = p + len(t)
            if p < 0:
                out.append((sec, t, '', '', '', 'span crosses a section break' if re.search(r'\[[IV]+\.', t) else 'span not found')); continue
            name, fn = operator(t, dims)
            if name and name.startswith('→'):
                parts.append(float(name[1:-3]))
            if name == 'denominators' and parts:
                prod = 1
                for f_ in parts: prod *= f_
                fn = lambda x, prod=prod: prod; name = 'denominators'
            # a value stated just before this step (e.g. the diameter read from the table)
            ms = [m for m in RES.finditer(text[:p]) if p - m.end() < 25 and m.group(0).startswith('ἔσται')]
            if ms and prev is None:
                prev = value(ms[-1].group(1))
            dim = re.search(r'(διαμετρ|διαμέτρ|διάμετρ|ὕψ|μῆκ|πλάτ|βάθ|περίμετρ)', t)
            if prev is None and fn and dim and dim.group(1)[:4] in dims:
                prev = dims[dim.group(1)[:4]]; calc = fn(prev)
            elif prev is None and fn and re.search(r'τῶν\s+\S', t) and value(t.split('τῶν', 1)[1]) is not None:
                prev = value(t.split('τῶν', 1)[1]); calc = fn(prev)
            elif fn and (name == '+' or name == 'denominators' or name.startswith('→') or re.match(r'[\d.]+×', name or '') or (name == 'square' and fn(0) != 0)):
                calc = fn(0)
            elif fn and name in ('×dims',) or (fn and name == '−' and 'ἀπὸ τῶν' in t and prev is None):
                calc = fn(prev or 0)
            elif prev is None and fn and name in ('square', 'cube'):
                prev = value(re.sub(r'ἐφ’ ἑαυτ\S*|κυβ\S*|δεήσει|λαβεῖν', '', t))
                calc = fn(prev) if prev is not None else None
            elif fn and prev is not None and dim and name.startswith('×') and name[1:].isdigit() is False and dim.group(1)[:4] in dims:
                calc = prev * dims[dim.group(1)[:4]]
            else:
                calc = fn(prev) if (fn and prev is not None) else None
            m = RES.search(text, p + len(t))
            if name == '−':
                m = re.search(r'λοιπ\S*\s+([^·.;]+)', text[p + len(t):p + len(t) + 80]) or m
                stated = value(m.group(1)) if m else None
            else:
                # the result belongs to this step only if no other step starts before it
                nxt = [q for q, _ in steps if q > p]
                stated = (value(m.group(1)) if m and m.start() - (p + len(t)) < 25
                          and not (nxt and nxt[0] < m.start()) else None)
            if stated is None:
                check = 'carried (no result stated)' if calc is not None else 'cannot compute: operand not a number'
                out.append((sec, t, name or '?', '' if calc is None else f'{float(calc):.6g}', '', check))
                prev = calc; continue
            ok = 'cannot compute' if calc is None else ('ok' if abs(float(calc) - float(stated)) < 0.005 * max(1, float(stated)) else 'MISMATCH')
            out.append((sec, t, name or '?', '' if calc is None else f'{float(calc):.6g}', f'{float(stated):.6g}', ok))
            prev = stated
    df = pd.DataFrame(out, columns=['section', 'operation', 'operator', 'computed', 'stated', 'check'])
    pd.set_option('display.width', 200, 'display.max_colwidth', 50)
    print(df.to_string(index=False))
    df.to_csv(ROOT / 'data/derived/hero_arith_check.csv', index=False, encoding='utf-8-sig')

if __name__ == '__main__':
    main(sys.argv[1])
