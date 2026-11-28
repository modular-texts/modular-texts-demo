"""
Check an Atlas.ti Quotation Manager export (xlsx) against the Dioscorides, Galen
and Stereometrica texts.

For each quotation: find its chapter (Atlas.ti gives only the paragraph number),
recover its character offset inside the chapter by matching the text, and flag
  - quotations with no code
  - duplicate quotations (same text, same chapter)
  - the same words coded with different codes in different places
  - codes not in the codebook
  - quotations whose text cannot be found (ambiguous or edited)
Writes data/derived/atlas_quotations.csv (one row per quotation, in text order)
and prints a report.

Usage: python src/check_atlas_export.py path/to/Quotation_Manager.xlsx
"""
import re
import sys
import unicodedata
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TEXTS = ROOT / 'data/derived/dioscorides_atlas'
CODEBOOK = {
    'D-ENTRY', 'D-NAME', 'D-DESC', 'D-HAB', 'D-GEO', 'D-PART', 'D-DYNAMIS', 'D-PREP',
    'D-CREATE', 'D-MODE', 'D-COMPOUND', 'D-QUANT', 'D-USE', 'D-SIDE', 'D-ASSAY',
    'D-FALSE', 'D-GRADE',
    'R-RECIPE', 'R-TITLE', 'R-CLASS', 'R-AUTH', 'R-COMMENT', 'R-TIME', 'R-INGREDIENT', 'R-QUANT', 'R-PREP',
    'R-MODE', 'R-TARGET', 'R-CLAIM', 'R-VARIANT', 'R-RATIO', 'R-DESC', 'R-GEO', 'R-DYNAMIS',
    'P-PROBLEM', 'P-OBJECT', 'P-GIVEN', 'P-QUESTION', 'P-PROCEDURE', 'P-OPERATION',
    'P-CONSTANT', 'P-RESULT', 'P-AUTH', 'P-MEASURE', 'P-GLOSS', 'P-RATIO', 'P-CROSSREF', 'P-RULE',
    'P-CONSTRUCTION', 'P-PROOF', 'P-COMMENT',
}


def norm(s):
    s = unicodedata.normalize('NFC', str(s))
    s = re.sub(r'\s\d+\s', ' ', ' ' + s + ' ')        # Wellmann's section numbers
    s = re.sub(r'⟦[^⟧]*⟧', ' ', s)                     # Kühn / Heiberg pages, witness sigla
    s = s.replace('᾽', '’').replace('ʼ', '’').replace('᾿', '’')
    return re.sub(r'\s+', ' ', s).strip()


def load_paragraphs(fname):
    if fname.startswith(('galen', 'stereom')):
        lines = (ROOT / 'data/derived' / fname).read_text(encoding='utf-8').split('\n')
        para = {}
        for i, l in enumerate(lines, 1):
            m = re.match(r'\[([IV]*\.?[\d.]+)\]\s?(.*)', l)
            if m:
                para[i] = (m.group(1), m.group(2))
        return para
    lines = (TEXTS / fname).read_text(encoding='utf-8').split('\n')
    para = {}
    for i in range(1, len(lines)):
        if lines[i - 1].startswith('['):
            para[i + 1] = (lines[i - 1].strip('[]'), lines[i])
    return para


# Hero: P-PROCEDURE vs P-OPERATION. Procedure markers are formulaic; an operation
# carries a number, a preposition of calculation, ταῦτα or a multiplying adverb.
PROC_MARKER = re.compile(r'^(ποίει|ποιῶ|ποίησον|μετρήσομεν|μετρήσωμεν|εὑρήσομεν|ποιήσομεν)\s+ο[ὕὔ]τως|ἐμβαδὸν ποιήσας|^ο[ὕὔ]τως', re.I)
OP_SIGNS = re.compile(r'(^|\s)(ἐπὶ|ἐφ|παρὰ|ταῦτα|τούτων|ὧν|ἀπὸ τῶν|σύνθες|μίξας|ἀφαίρει|ἀφαιρῶ|ἆρον|κράτει|λαβὲ|λαβεῖν|λαμβάνω|ἔλαβον)'
                      r'|άκις(\s|$)|δίς|κύβ|ἐφ᾿ ἑαυτ|ἐφʼ ἑαυτ|ἐφ’ ἑαυτ|[´΄ʹ]')


def proc_op_mixups(df):
    out = []
    h = df[df.source.str.startswith('stereom')]
    for _, r in h.iterrows():
        t = norm(r.text); codes = r.codes.split(';')
        if 'P-PROCEDURE' in codes and OP_SIGNS.search(t) and not PROC_MARKER.search(t):
            out.append((r.chapter, r.number, 'P-PROCEDURE looks like an operation', t))
        if 'P-OPERATION' in codes and PROC_MARKER.search(t) and not OP_SIGNS.search(PROC_MARKER.sub('', t)):
            out.append((r.chapter, r.number, 'P-OPERATION looks like a procedure marker', t))
    return out


# Hero: P-RESULT starts at the final γίνονται (codebook draft 12). Flag spans that
# begin after an uncoded "γίνονται + number" lying just before them, and problems
# with no P-RESULT. Classify each result as formal (closing statement) or bare.
RES_VERB = re.compile(r'(γίνονται|γίνεται)\s+(?:πόδες\s+|ποδῶν\s+)?\S+[^·.;]*?[·.;]?\s*$')
FORMAL = re.compile(r'τοσ[οαού]|ἔσται|ἔστω|ἐστ[ὶι]|χωρ|ἕξεις|λοιπ|γενήσονται')


def result_checks(df):
    h = df[df.source.str.startswith('stereom')]
    paras = {ch: norm(t) for ch, t in load_paragraphs(h.source.iloc[0]).values()} if len(h) else {}
    early, forms = [], []
    for _, r in h[h.codes.str.contains('P-RESULT')].iterrows():
        t = norm(r.text); c = paras.get(r.chapter, '')
        o = int(r.offset) if r.offset == r.offset and r.offset is not None else c.find(t)
        if not re.match(r'γί[νγ]', t) and o > 0 and RES_VERB.search(c[max(0, o - 45):o]):
            early.append((r.chapter, r.number, RES_VERB.search(c[max(0, o - 45):o]).group(0).strip(), t))
        body = re.sub(r'^(γίνονται|γίνεται)\s+', '', t)
        forms.append((r.chapter, 'formal' if FORMAL.search(body) else 'bare', t))
    probs = h.chapter.str.rsplit('.', n=1).str[0]
    has = lambda code: set(probs[h.codes.str.contains(code)])
    missing = sorted(has('P-PROBLEM') - has('P-RESULT'))
    return early, forms, missing


def main(path):
    q = pd.read_excel(path)
    q['Codes'] = q['Codes'].fillna('')
    rows = []
    cache = {}
    for _, r in q.iterrows():
        src = r['Source']
        codes = [c.strip() for c in re.split(r'[,\n]', r['Codes']) if c.strip()]
        rec = dict(number=r['Number'], source=src, codes=';'.join(codes),
                   text=str(r['Text Content']), para=r['Start position'],
                   chapter='', offset=None, note='')
        if src.startswith(('dioscorides_book', 'galen_b2', 'stereom')):
            if src not in cache:
                cache[src] = load_paragraphs(src)
            ch, chtext = cache[src].get(int(r['Start position']), ('?', ''))
            rec['chapter'] = ch
            t, c = norm(rec['text']), norm(chtext)
            hits = [m.start() for m in re.finditer(re.escape(t), c)] if t else []
            rec['hits'] = hits; rec['nlen'] = len(t)
            if len(hits) == 1:
                rec['offset'] = hits[0]
            elif len(hits) > 1:
                rec['note'] = f'text occurs {len(hits)}x in chapter'
            else:
                rec['note'] = 'text not found in chapter'
        else:
            rec['note'] = 'unknown source file'
        rows.append(rec)
    # resolve repeated phrases: give each ambiguous quotation the occurrence not
    # already covered by another quotation with the same code in that chapter
    for r in rows:
        if r.get('hits') and len(r['hits']) > 1:
            taken = [(o['offset'], o['offset'] + o['nlen']) for o in rows
                     if o is not r and o['chapter'] == r['chapter'] and o['source'] == r['source']
                     and o['offset'] is not None and set(o['codes'].split(';')) & set(r['codes'].split(';'))]
            free = [h for h in r['hits'] if not any(a <= h < b for a, b in taken)]
            r['offset'] = (free or r['hits'])[0]
            r['note'] = '' if len(free) == 1 else r['note'] + ' (position uncertain)'
    for r in rows:
        r.pop('hits', None); r.pop('nlen', None)
    df = pd.DataFrame(rows)
    df['len'] = df.text.map(lambda s: len(norm(s)))
    df = df.sort_values(['source', 'chapter', 'offset', 'len'], ascending=[True, True, True, False])
    out = ROOT / 'data/derived/atlas_quotations.csv'
    df.drop(columns='len').to_csv(out, index=False, encoding='utf-8-sig')

    print(f'{len(df)} quotations; written to {out.relative_to(ROOT)}\n')
    print('Chapters coded:', ', '.join(sorted(df.chapter[df.chapter != ''].unique(), key=lambda x: [int(p) if p.isdigit() else {'I': 1, 'II': 2}.get(p, 0) for p in x.split('.')])))
    print('\n-- No code:')
    for _, r in df[df.codes == ''].iterrows():
        print(f'   {r.chapter:6} #{r.number}  {r.text[:70]}')
    print('\n-- Codes not in codebook:')
    allc = df.codes.str.split(';').explode()
    for c in sorted(set(allc) - CODEBOOK - {''}):
        print(f'   {c}: {(allc == c).sum()}x')
    print('\n-- Duplicate quotations (same chapter, same text):')
    d = df[df.chapter != ''].copy(); d['nt'] = d.text.map(norm)
    for (ch, t), g in d.groupby(['chapter', 'nt']):
        if len(g) > 1 and 'occurs' not in ' '.join(g.note):
            print(f'   {ch:6} {t[:60]}  codes: {" | ".join(g.codes)}')
    print('\n-- Same words, different codes in different chapters:')
    for t, g in d.groupby('nt'):
        if g.codes.nunique() > 1 and g.chapter.nunique() > 1:
            print(f'   {t[:50]}: ' + '; '.join(f'{a} {b}' for a, b in zip(g.chapter, g.codes)))
    print('\n-- Not located / ambiguous:')
    for _, r in df[df.note != ''].iterrows():
        print(f'   {r.chapter or r.source:6} #{r.number} {r.note}: {r.text[:60]}')
    print('\n-- Code from another text\'s codebook (P- for Hero, R- for Galen, D- for Dioscorides):')
    pref = {'stereom': 'P-', 'galen': 'R-', 'dioscorides': 'D-'}
    for _, r in df.iterrows():
        want = next((v for k, v in pref.items() if r.source.startswith(k)), None)
        bad = [c for c in r.codes.split(';') if c and want and not c.startswith(want)]
        if bad:
            print(f'   {r.chapter:6} #{r.number} {", ".join(bad)}: {norm(r.text)[:60]}')
    print('\n-- Probably mixed up (Hero: P-PROCEDURE vs P-OPERATION):')
    for ch, n, why, t in proc_op_mixups(df):
        print(f'   {ch:6} #{n} {why}: {t[:60]}')
    print('\n-- P-RESULT should start at the γίνονται just before it:')
    early, forms, missing = result_checks(df)
    for ch, n, g, t in early:
        print(f'   {ch:6} #{n} uncoded "{g[:30]}" before: {t[:50]}')
    print('\n-- Problems with no P-RESULT:', ', '.join(missing) or 'none')
    bare = [f'{ch}' for ch, f, _ in forms if f == 'bare']
    print(f'\n-- Result form: {len(forms) - len(bare)} formal, {len(bare)} bare' + (f' ({", ".join(bare)})' if bare else ''))
    print('\n-- Codes per chapter:')
    t = d.assign(code=d.codes.str.split(';')).explode('code'); t = t[t.code != ''].pivot_table(index='chapter', columns='code', values='number', aggfunc='count', fill_value=0)
    print(t.to_string())


if __name__ == '__main__':
    main(sys.argv[1])
