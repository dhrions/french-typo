"""Non-breaking spaces (&nbsp;), one function per rule family.

`add_nbsp` chains the families in a fixed order; the order matters (e.g. the
hours rule must run before the units rule, the ordinal rule after the
punctuation rules). Each family is also usable on its own.
"""

import re

# Unit symbols that take a non-breaking space after a number (« 10 cm »).
# Shared with the Anki adapter (unit after a cloze). Longer symbols first so
# that an alternation without a trailing boundary never stops on a prefix.
UNIT_SYMBOLS = r'cm|km|kg|min|°C|m|g|L|h|s'


def remove_all_nbsp(text):
    """Turn every &nbsp; of the text into an ordinary space."""
    return text.replace('&nbsp;', ' ')


def add_quote_nbsp(text):
    """
    Non-breaking space inside French quotes: after « and before » (idempotent:
    an existing &nbsp; is not doubled).

    Single quotes ‹ › (nested quotations) only get one if they are already
    spaced: stuck to the word (‹concept›), they are template markers, not
    quotes (writing-style, 10/12/2026).
    """
    text = re.sub(r'«(?!&nbsp;)\s*', '«&nbsp;', text)
    text = re.sub(r'(?<!&nbsp;)\s*»', '&nbsp;»', text)
    text = re.sub(r'‹\s+', '‹&nbsp;', text)
    text = re.sub(r'\s+›', '&nbsp;›', text)
    return text


def add_double_punctuation_nbsp(text):
    """
    Non-breaking space before the double punctuation marks ? ! : ; when a
    space precedes them. "?!" and "? !" are left untouched.
    """
    # Mask the special cases "?!" and "? !" while the rules run
    text = text.replace('?!', '___QUESTION_EXCLAMATION___')
    text = text.replace('? !', '___QUESTION_ESPACE_EXCLAMATION___')

    text = re.sub(r'\s+\?', '&nbsp;?', text)
    text = re.sub(r'\s+!', '&nbsp;!', text)
    text = re.sub(r'\s+:', '&nbsp;:', text)
    text = re.sub(r'\s+;', '&nbsp;;', text)

    text = text.replace('___QUESTION_EXCLAMATION___', '?!')
    text = text.replace('___QUESTION_ESPACE_EXCLAMATION___', '? !')
    return text


def _replace_math_sign(match, *, sign, source):
    # An AsciiDoc heading marker (« = Title », « == Subtitle »...) is not a
    # math sign: everything before it on the current line is other '='. A
    # fixed-width lookbehind cannot express 1 to 6 heading levels, hence this
    # callback that inspects the line prefix at match time.
    prefix = source[:match.start()]
    line_start = prefix.rfind('\n') + 1
    before_on_line = prefix[line_start:]
    if sign == '=' and re.fullmatch(r'=*', before_on_line):
        return match.group(0)
    return f'{sign}&nbsp;'


def add_math_sign_nbsp(text):
    """
    Non-breaking space after an isolated ± or = (« x = 3 »), except after an
    AsciiDoc heading marker.
    """
    for sign in ['±', '=']:
        pattern = re.compile(rf'{re.escape(sign)}\s+')
        text = pattern.sub(
            lambda m, sign=sign, source=text: _replace_math_sign(m, sign=sign, source=source),
            text,
        )
    return text


def add_numbered_reference_nbsp(text):
    """
    Non-breaking space between a reference keyword and its number
    (« article 3 », « coef. 2 », « partie 1 ») and after § (« § 2 »).
    """
    keywords = r'article|coef\.|partie'
    text = re.sub(rf'\b({keywords})\s+(\d+)', r'\1&nbsp;\2', text, flags=re.IGNORECASE)
    text = re.sub(r'§\s*(\d+)', r'§&nbsp;\1', text)
    return text


# Hours: « h » followed by its minutes (« 2h30 ») or ending the word (« 2 h »,
# « 14 h. »), never the first letter of a word (« 3 hommes », « 1 000 habitants »).
_HOURS_PATTERN = re.compile(r'(\d+)\s*(h(?:\d+|(?!\w)))')

# Units of measure. The symbol must end the word: a letter after it makes
# another word (« 5 minutes », « 3 mois », « 10 Go »), except a ² or ³ exponent
# (« 5 m² »); an apostrophe makes it an elided article or pronoun
# (« en 1789 l'Assemblée », « 2 s'opposent »). Case-sensitive: « M. » is
# Monsieur, not a metre (« en 2020 M. Dupont »); unit normalisation has already
# lowercased KM/KG. A unit followed by a hyphen and a digit belongs to an
# identifier (« 61 L‑16 », the rule L‑16), not to a measure.
_UNIT_PATTERN = re.compile(
    rf"(\d)\s*((?:{UNIT_SYMBOLS}|l)[²³]?)(?![\w'’]|[‑-]\d)"
)


def add_unit_nbsp(text):
    """
    Non-breaking space between a number and its unit: hours (« 2 h »,
    « 2 h30 ») then units of measure (« 10 cm », « 20 km »).
    """
    text = _HOURS_PATTERN.sub(r'\1&nbsp;\2', text)
    return _UNIT_PATTERN.sub(r'\1&nbsp;\2', text)


def add_percent_currency_nbsp(text):
    """
    Non-breaking space between a number and %, € or $ (« 10 % », « 50 € »,
    « 60 M€ »).

    A '%' followed by two hex digits (%5D, %C3...) is a URL-encoded byte,
    never a French percentage, whatever precedes the digit (an isolated %XX in
    a query parameter, or chained %XX%YY for an encoded accented letter).
    """
    text = re.sub(r'(\d)\s*(%)(?![0-9A-Fa-f]{2})', r'\1&nbsp;\2', text)
    # A multiplier may precede the currency (« 60 M€ », « 2 k€ », « 1 Md€ »).
    text = re.sub(r'(\d)\s*((?:k|M|Md)?(?:€|\$))', r'\1&nbsp;\2', text)
    return text


def add_ordinal_suffix_nbsp(text):
    """
    Non-breaking space after the HTML ordinal suffixes (n<sup>o</sup>,
    <sup>er</sup>, <sup>e</sup>, <sup>d</sup>), including when an Anki cloze
    ({{...}}) follows.
    """
    # n<sup>o</sup> followed by a digit or an Anki cloze
    text = re.sub(r'(n<sup>o)&nbsp;<\/sup>(\{\{.*?\}\})', r'\1</sup>&nbsp;\2', text)
    text = re.sub(r'(n<sup>o<\/sup>)(\{\{.*?\}\})', r'\1&nbsp;\2', text)
    text = re.sub(r'(n<sup>o<\/sup>)(\s*)(\d+)', r'\1&nbsp;\3', text)

    # Any HTML ordinal suffix followed by a space, then by the word it binds
    # to: a word, a number, a cloze or an opening tag (« 4<sup>e</sup> <b>siècle</b> »),
    # never a punctuation mark (« le 4<sup>e</sup> , » keeps its space).
    text = re.sub(
        r'(<sup>er<\/sup>|<sup>o<\/sup>|<sup>e<\/sup>|<sup>d<\/sup>)\s+(?=\w|\{\{|<[A-Za-z])',
        r'\1&nbsp;',
        text,
    )

    return text


# Usual abbreviations that must stay with the following word (titles,
# Saint/Sainte, company names). Forms with a final dot (`M.`, `MM.`) and
# without (`Mme`, `Dr`...) follow French usage: the dot remains only when the
# abbreviation does not end with the last letter of the full word.
_ABBREVIATIONS = r'M{1,2}\.|Mmes?|Mlles?|Dr|Pr|Ste?|Cie|Éts'
# The following word may be hidden in an Anki cloze (« M. {{c1::Dupont}} »).
_ABBREVIATION_PATTERN = re.compile(rf'\b({_ABBREVIATIONS})\s+(?=\w|\{{\{{)')


def add_abbreviation_nbsp(text):
    """
    Non-breaking space between a usual abbreviation and the following word
    (« M. Dupont », « Dr Martin », « St Étienne »), so the abbreviation never
    ends a line alone.

    Idempotent: an abbreviation already followed by `&nbsp;` is no longer
    followed by a space, so it does not match again.
    """
    return _ABBREVIATION_PATTERN.sub(r'\1&nbsp;', text)


# Rule families in application order. The names are public: they are the
# stems of the `<name>_enabled` switches of `format_text`.
NBSP_FAMILIES = (
    ("quotes", add_quote_nbsp),
    ("double_punctuation", add_double_punctuation_nbsp),
    ("math_signs", add_math_sign_nbsp),
    ("numbered_references", add_numbered_reference_nbsp),
    ("units", add_unit_nbsp),
    ("percent_currency", add_percent_currency_nbsp),
    ("ordinal_nbsp", add_ordinal_suffix_nbsp),
    ("abbreviations", add_abbreviation_nbsp),
)


def add_nbsp(
    text,
    *,
    quotes=True,
    double_punctuation=True,
    math_signs=True,
    numbered_references=True,
    units=True,
    percent_currency=True,
    ordinal_nbsp=True,
    abbreviations=True,
):
    """
    Add non-breaking spaces following French typography, family by family,
    in the fixed order of `NBSP_FAMILIES`. Each keyword switches one family
    off when False; all are on by default.
    """
    enabled = {
        "quotes": quotes,
        "double_punctuation": double_punctuation,
        "math_signs": math_signs,
        "numbered_references": numbered_references,
        "units": units,
        "percent_currency": percent_currency,
        "ordinal_nbsp": ordinal_nbsp,
        "abbreviations": abbreviations,
    }
    for name, rule in NBSP_FAMILIES:
        if enabled[name]:
            text = rule(text)
    return text
