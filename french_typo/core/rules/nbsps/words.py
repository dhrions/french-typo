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
