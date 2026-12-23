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

# Durations in full (« 7 jours », « 3 à 5 ans ») and units of information (« 32 bits »,
# « 10 Go »): whole words only, so that « 3 heureux » stays apart. Only an ordinary space
# is turned.
_WORD_UNIT_PATTERN = re.compile(
    r"(\d) +((?:heure|minute|seconde|jour|an|bit|octet)s?|[kKMGT]o)(?![\w'’-])"
)


def add_unit_nbsp(text):
    """
    Non-breaking space between a number and its unit: hours (« 2 h »,
    « 2 h30 »), units of measure (« 10 cm », « 20 km »), then durations
    in full (« 7 jours ») and units of information (« 10 Go »).
    """
    text = _HOURS_PATTERN.sub(r'\1&nbsp;\2', text)
    text = _UNIT_PATTERN.sub(r'\1&nbsp;\2', text)
    return _WORD_UNIT_PATTERN.sub(r'\1&nbsp;\2', text)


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


# A number written in groups of 3 digits (« 1 000 000 »). The first group has
# 1 to 3 digits and starts the number, every following group has exactly 3,
# so that what is not one number stays apart: 2 years (« 2026 2027 », « en
# 2026 100 personnes »), a list of small numbers (« 1 2 3 »), a phone number
# in pairs (« 01 23 45 67 89 »), an ISBN or an identifier (« A320 000 »,
# whose first group does not start the number). A number right after
# another number and a space does not start one either (« 0800 123 456 »).
# The decimals of « 3,141 592 » are grouped the same way, from the comma.
_DIGIT_GROUPS_PATTERN = re.compile(r'(?<!\w)(?<!\d )\d{1,3}(?: \d{3})+(?!\d)')


def add_digit_group_nbsp(text):
    """
    Non-breaking space between the groups of 3 digits of a number
    (« 1 000 000 » → « 1&nbsp;000&nbsp;000 »), so a number is never cut at
    the end of a line. Only ordinary spaces are turned: an author's nbsp or
    narrow nbsp already does the job.
    """
    return _DIGIT_GROUPS_PATTERN.sub(lambda m: m.group(0).replace(' ', '&nbsp;'), text)
