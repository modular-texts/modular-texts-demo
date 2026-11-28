"""
Greek alphabetic numerals: detection and conversion.

Note: in the First1KGreek Hero files the strings 'U+A7FC' and '𝒢' stand for koppa (90).

Heronian texts write integers as bare letter clusters (ρμδ = 144, ,αφ = 1500)
and unit fractions with a mark (γ´ = 1/3, δ´ = 1/4). The half is written ∠´,
which the First1KGreek file renders as the literal string "U+2220".

Detection is heuristic: a token counts as a numeral if, after stripping
diacritics, it consists only of numeral letters in descending place order
(thousands, hundreds, tens, units), each place used at most once.
Unaccented short words that happen to fit (e.g. "ἡ" stripped to "η") are
excluded because real words carry accents or breathings in a polytonic text.
"""
import re
import unicodedata
from fractions import Fraction

UNITS = {'α': 1, 'β': 2, 'γ': 3, 'δ': 4, 'ε': 5, 'ϛ': 6, 'ϝ': 6, 'ς': 6, 'ζ': 7, 'η': 8, 'θ': 9}
TENS = {'ι': 10, 'κ': 20, 'λ': 30, 'μ': 40, 'ν': 50, 'ξ': 60, 'ο': 70, 'π': 80, 'ϙ': 90, 'ϟ': 90}
HUNDREDS = {'ρ': 100, 'σ': 200, 'τ': 300, 'υ': 400, 'φ': 500, 'χ': 600, 'ψ': 700, 'ω': 800, 'ϡ': 900}

FRACTION_MARKS = '´΄ʹ\''
HALF_RE = re.compile(r'(U\+2220|∠)\s*[´΄ʹ\']?')
TWO_THIRDS_RE = re.compile(r'(U\+A7FC|ꟼ)\s*[´΄ʹ\']?')

# characters that are allowed to decorate a numeral token without making it a word
_DECOR = {'̄', '̅', '͂'}  # macron, overline, (perispomeni sometimes OCR'd)
_ACCENTS = {'́', '̀', '̓', '̔', 'ͅ', '̈'}


def _strip(tok):
    d = unicodedata.normalize('NFD', tok)
    has_accent = any(c in _ACCENTS for c in d)
    base = ''.join(c for c in d if not unicodedata.combining(c))
    return base, has_accent


def parse_integer(tok):
    """Return int value of a bare numeral token, or None."""
    tok = tok.strip().lower()
    thousands = 0
    if tok.startswith((',', '͵')):
        # ,α = 1000, ,γρμα = 3141
        base, acc = _strip(tok[1:])
        if acc or not base or base[0] not in UNITS:
            return None
        thousands = UNITS[base[0]] * 1000
        rest = base[1:]
    else:
        base, acc = _strip(tok)
        if acc or not base:
            return None
        rest = base
    val = 0
    order = [HUNDREDS, TENS, UNITS]
    pos = 0
    for ch in rest:
        while pos < 3 and ch not in order[pos]:
            pos += 1
        if pos == 3:
            return None
        val += order[pos][ch]
        pos += 1
    if not rest and not thousands:
        return None
    return thousands + val


TOKEN_RE = re.compile(r"[,͵]?[^\W\d_]+[̀-ͯ]*|U\+2220|U\+A7FC|∠|ꟼ|[´΄ʹ]", re.UNICODE)


def extract_numbers(text):
    """
    Find numeric expressions in running text.
    Returns a list of (surface, Fraction) tuples. Consecutive integer + fraction
    parts are combined (ρμθ ∠´ η´ -> 149 + 1/2 + 1/8).
    """
    t = HALF_RE.sub(' ∠ ', text).replace('⅔', ' ꟼ ')
    # 'U+A7FC' and 𝒢 in the First1KGreek Hero files are koppa (90), not two-thirds
    t = t.replace('U+A7FC', 'ϙ').replace('𝒢', 'ϙ')
    # fraction marks attached to letters: γ´ -> γ ´
    t = re.sub(r'([^\W\d_])([´΄ʹ])', r'\1 \2', t)
    toks = TOKEN_RE.findall(t)
    out = []
    cur_surface, cur_val = [], Fraction(0)

    def flush():
        nonlocal cur_surface, cur_val
        if cur_surface:
            out.append((' '.join(cur_surface), cur_val))
        cur_surface, cur_val = [], Fraction(0)

    i = 0
    while i < len(toks):
        tok = toks[i]
        nxt = toks[i + 1] if i + 1 < len(toks) else ''
        if tok == '∠':
            cur_surface.append('∠´'); cur_val += Fraction(1, 2)
        elif tok == 'ꟼ':
            cur_surface.append('ꟼ'); cur_val += Fraction(2, 3)
        elif tok in FRACTION_MARKS:
            pass  # stray mark
        else:
            v = parse_integer(tok)
            if v is not None and v > 0 and nxt and nxt in FRACTION_MARKS:
                # unit fraction 1/v ; but α´ after a number can be ordinal in other texts
                cur_surface.append(tok + '´'); cur_val += Fraction(1, v)
                i += 1
            elif v is not None and len(_strip(tok.lstrip(',͵'))[0]) <= 4:
                # bare integer starts a new expression unless we are mid-expression
                if cur_surface and cur_val.denominator == 1:
                    flush()
                elif cur_surface:
                    flush()
                cur_surface.append(tok); cur_val += v
            else:
                flush()
        i += 1
    flush()
    return out


if __name__ == '__main__':
    tests = ['ρμδ', ',αφ', ',γρμα', 'ιζ', 'καὶ', 'ῑ']
    for x in tests:
        print(x, parse_integer(x))
    print(extract_numbers('γίνονται πόδες ρμθ U+2220´ η´. ταῦτα δίς· γίνονται πόδες σθ δ´. λοιπὸν Ϡπβ U+2220´ δ´.'))
