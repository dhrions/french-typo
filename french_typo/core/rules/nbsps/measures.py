"""Non-breaking spaces between a number and what measures it: unit of
measure or hour, percent or currency."""

import re

# Unit symbols that take a non-breaking space after a number (« 10 cm »).
# Shared with the Anki adapter (unit after a cloze). Longer symbols first so
# that an alternation without a trailing boundary never stops on a prefix.
UNIT_SYMBOLS = r'cm|km|kg|min|°C|m|g|L|h|s'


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
