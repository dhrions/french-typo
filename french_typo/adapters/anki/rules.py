import re

from french_typo.core.rules.nbsps import UNIT_SYMBOLS, add_ordinal_suffix_nbsp

_HTML_TAG_PUNCT_NO_SPACE_PATTERN = re.compile(r"(</[^>]+>)([:;!?])")
_NBSP_AFTER_TAG_PATTERN = re.compile(r"(</(?!sup\b)[^>]+>)&nbsp;(?![:;!?])")
_NBSP_AFTER_CLOZE_PATTERN = re.compile(r"(\}\})&nbsp;(?![:;!?%€$»])")
# A unit after a cloze ({{c1::5}} km): the space must already be there (never
# insert one: `{{c1::rapide}}ment` is a word, `{{c1::5}}min` the author's
# choice), and the unit must end where a measure ends — before a space, a
# punctuation mark, a slash (km/h), a tag or an entity — so that
# `{{c1::Paul}} s'est` or `{{c1::5}} mois` never match.
_UNIT_END = r"(?=\s|$|[.,;:!?<)/&])"
_CLOZE_UNIT_PATTERN = re.compile(rf"(\}}\}})[ \t]+({UNIT_SYMBOLS}){_UNIT_END}")
# With the units family on, the nbsp that _CLOZE_UNIT_PATTERN puts between a
# cloze and its unit is legitimate and must survive the cleanup.
_NBSP_AFTER_CLOZE_KEEP_UNIT_PATTERN = re.compile(
    rf"(\}}\}})&nbsp;(?![:;!?%€$»]|(?:{UNIT_SYMBOLS}){_UNIT_END})"
)


def add_nbsp_with_anki_tags(
    text: str,
    *,
    double_punctuation: bool = True,
    percent_currency: bool = True,
    units: bool = True,
    ordinal_nbsp: bool = True,
) -> str:
    """
    Add non-breaking spaces specific to Anki (HTML + cloze {{ }}).

    Each keyword switches off the matching core rule family
    (see `french_typo.core.rules.nbsps.NBSP_FAMILIES`).
    """

    # }} followed by a double punctuation mark, a symbol or a unit
    if double_punctuation:
        text = re.sub(r'(}})\s*([:;!?])', r'\1&nbsp;\2', text)
    if percent_currency:
        text = re.sub(r'(}})\s*([%€$])', r'\1&nbsp;\2', text)
    if units:
        text = _CLOZE_UNIT_PATTERN.sub(r'\1&nbsp;\2', text)

    # n<sup>o</sup> and HTML ordinal suffixes followed by a digit or a cloze
    if ordinal_nbsp:
        text = add_ordinal_suffix_nbsp(text)

    return text


def nbsp_before_punctuation_after_tag(text: str) -> str:
    """
    Ajoute un espace insécable avant une ponctuation double collée à une balise
    HTML fermante sans espace (ex : `</b>:` -> `</b>&nbsp;:`).

    Le cas avec espace (`</b> :`) est déjà couvert par add_nbsp() côté core ;
    seul le cas sans espace est spécifique au HTML.
    """
    return _HTML_TAG_PUNCT_NO_SPACE_PATTERN.sub(r"\1&nbsp;\2", text)


def clean_nbsp_after_html_tags(text: str) -> str:
    """
    Supprime les espaces insécables mal placés après les balises HTML fermantes.

    Exceptions : ne touche pas aux nbsp après </sup> (placés intentionnellement
    par les suffixes ordinaux) ni aux nbsp suivis de ponctuation.
    """
    return _NBSP_AFTER_TAG_PATTERN.sub(r"\1 ", text)


def clean_nbsp_after_cloze(text: str, *, units: bool = True) -> str:
    """
    Turn back into an ordinary space a misplaced nbsp after a cloze `}}`.

    A nbsp after }} is kept only before a double punctuation mark, %, €, $,
    a closing quote, or — when the units family is on — a unit symbol
    (« {{c1::5}}&nbsp;km »).
    """
    pattern = _NBSP_AFTER_CLOZE_KEEP_UNIT_PATTERN if units else _NBSP_AFTER_CLOZE_PATTERN
    return pattern.sub(r"\1 ", text)


def remove_multiple_nbsps(text: str) -> str:
    """Réduit plusieurs &nbsp; consécutifs à un seul."""
    return re.sub(r'(&nbsp;)+', '&nbsp;', text)


def format_anki_specific_rules(
    text: str,
    *,
    double_punctuation: bool = True,
    percent_currency: bool = True,
    units: bool = True,
    ordinal_nbsp: bool = True,
) -> str:
    """
    Apply every Anki-specific rule.

    The keywords switch off the Anki side of the matching core rule families;
    the cleanups always run.
    """
    text = add_nbsp_with_anki_tags(
        text,
        double_punctuation=double_punctuation,
        percent_currency=percent_currency,
        units=units,
        ordinal_nbsp=ordinal_nbsp,
    )
    if double_punctuation:
        text = nbsp_before_punctuation_after_tag(text)
    text = remove_multiple_nbsps(text)
    text = clean_nbsp_after_html_tags(text)
    text = clean_nbsp_after_cloze(text, units=units)
    return text
