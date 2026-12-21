"""Non-breaking spaces that bind a word to its neighbour: a reference keyword
and its number, an ordinal suffix and the following word, an abbreviation and
the following word."""

import re


def add_numbered_reference_nbsp(text):
    """
    Non-breaking space between a reference keyword and its number
    (« article 3 », « coef. 2 », « partie 1 ») and after § (« § 2 »).
    """
    keywords = r'article|coef\.|partie'
    text = re.sub(rf'\b({keywords})\s+(\d+)', r'\1&nbsp;\2', text, flags=re.IGNORECASE)
    text = re.sub(r'§\s*(\d+)', r'§&nbsp;\1', text)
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


# A roman numeral of 1 to 89 written with I, V, X, L only. C, D and M are left
# out: after a noun they are far more often letters or acronyms (« type C »,
# « CD », « DC », « CV », « MIX », « CDI ») than numbers, and no king, pope,
# century, chapter or act needs them.
_ROMAN_NUMERAL = r'(?=[IVXL])(?:XL|L?X{0,3})(?:IX|IV|V?I{0,3})'
# Common nouns that call for a number (Chapitre III, acte II, phase I), as in
# the add-on; any case, so that « Partie I » is read as a noun, not a name.
_ROMAN_NOUNS = (
    r'chapitre|tome|livre|acte|scène|partie|volume|article|titre|section|chant'
    r'|phase|type|classe|catégorie|niveau|grade|degré|échelon|étape|annexe'
    r'|figure|tableau|planche|concile|pape|roi|empereur'
)
_ROMAN_PATTERN = re.compile(
    rf'\b(?:(?P<noun>(?i:{_ROMAN_NOUNS}))|(?P<name>[A-ZÀ-Ý][a-zà-ÿ]+))'
    rf'\s+(?P<cloze>\{{\{{c\d+::)?(?P<numeral>{_ROMAN_NUMERAL})'
    # an ordinal suffix may follow (François Ier, XX<sup>e</sup>), then no
    # letter nor digit: « Louis XIV » but not « Groupe IVb » nor « Plan V2 »
    r'(?P<suffix><sup>(?:er|re|e)</sup>|er|re|e)?(?!\w)'
)
# Capitalised function words: never a name, though they start sentences
# (« Au XVIII<sup>e</sup> siècle », « Dans X (dir.) », « La V<sup>e</sup> République »).
_FUNCTION_WORDS = frozenset(
    'Au Aux Le La Les Du Des De En Dans Sur Sous Par Pour Avec Sans Soit Si Et Ou '
    'Un Une Ce Cet Cette Ces Son Sa Ses Vers Chez Entre Selon Depuis Dès Après '
    'Avant Contre Malgré The In On At Of And Or'.split()
)
# What may precede a sentence's first word on its line: nothing, or an
# AsciiDoc heading or list marker, a table cell, a quote, a parenthesis.
_LINE_START_MARKUP = re.compile(r'(?:[\s=*.#|>«"(\[-]|&nbsp;)*')
_SENTENCE_END = re.compile(r'[.!?…:]\s*$')


def _starts_a_sentence(text, position):
    line = text[text.rfind('\n', 0, position) + 1:position]
    return bool(_LINE_START_MARKUP.fullmatch(line) or _SENTENCE_END.search(line))


def _replace_roman(match, *, source):
    numeral = match['numeral']
    if numeral == 'L' or match['name'] in _FUNCTION_WORDS:
        # « taille L » is a size, « Au XVIII<sup>e</sup> » binds nothing
        return match.group(0)
    if match['name'] and len(numeral) == 1 and not match['suffix']:
        # An ordinal suffix makes a lone letter a numeral (« François Ier »).
        # Without one, a lone I after a name is the English pronoun
        # (« Then I »), and a lone V or X after a sentence's first word is a
        # letter or a variable (« Soit X »), while « Charles X » inside a
        # sentence is a king.
        if numeral == 'I' or _starts_a_sentence(source, match.start()):
            return match.group(0)
    word = match['noun'] or match['name']
    return f"{word}&nbsp;{match['cloze'] or ''}{numeral}{match['suffix'] or ''}"


def add_roman_numeral_nbsp(text):
    """
    Non-breaking space between a noun and its number in roman numerals
    (« Louis XIV », « chapitre III », « phase II », « Louis {{c1::XIV}} »).

    The noun is either a capitalised name or a common noun that calls for a
    number (`_ROMAN_NOUNS`). A century (« XX<sup>e</sup> siècle ») is bound by
    the ordinal family, not by this one.
    """
    return _ROMAN_PATTERN.sub(lambda m: _replace_roman(m, source=text), text)
