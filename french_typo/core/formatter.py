from .html_attributes import mask_attributes, restore_attributes
from .rules import (
    remove_all_nbsp,
    remove_useless_spaces,
    normalize_units,
    format_sup_numbers,
    add_nbsp,
    clean_nbsp_after_comma,
    clean_leading_nbsp,
    format_times,
    format_dates,
    format_apostrophes,
)


def format_text(
    text: str,
    *,
    add_nbsp_enabled: bool = False,
    format_sup_numbers_enabled: bool = True,
    keep_existing_nbsp: bool = False,
    format_times_enabled: bool = False,
    useless_spaces_enabled: bool = True,
    unit_normalization_enabled: bool = True,
    quotes_enabled: bool = True,
    double_punctuation_enabled: bool = True,
    math_signs_enabled: bool = True,
    numbered_references_enabled: bool = True,
    units_enabled: bool = True,
    percent_currency_enabled: bool = True,
    ordinal_nbsp_enabled: bool = True,
    abbreviations_enabled: bool = True,
    digit_groups_enabled: bool = True,
    roman_numerals_enabled: bool = True,
    format_dates_enabled: bool = False,
    apostrophes_enabled: bool = False,
) -> str:
    """
    Apply French typography rules.

    Parameters:
    - add_nbsp_enabled: add non-breaking spaces (&nbsp;). Master switch of the
      nbsp families below, which act only when it is True.
    - format_sup_numbers_enabled: put ordinals and n° in superscript (1er, 2e,
      n°...). On by default so existing callers keep their behaviour; a
      consumer exposing the choice (e.g. a preferences panel) passes False.
    - keep_existing_nbsp: keep the &nbsp; already present instead of turning
      them into ordinary spaces. The author of an AsciiDoc page put them on
      purpose (« 1 000 000 », « Louis XIV ») and no rule can recreate them;
      Anki HTML carries stray ones and keeps the cleanup.
    - format_times_enabled: write times as « 13 h 20 » (see `rules.times`). Off by default: only the AsciiDoc adapter turns it on,
      on prose, after masking the code where timestamps copied from a log live.
    - format_dates_enabled: write ISO dates as « 27/11/2026 » (see `rules.dates`). Off by
      default, for the same reason as format_times_enabled.
    - apostrophes_enabled: turn a straight apostrophe between two letters into
      « ’ » (see `rules.apostrophes`). Off by default: Asciidoctor does it at
      rendering, so only the Anki adapter, whose HTML is displayed as is, turns
      it on.

    Rule switches, all on by default (current behaviour); each one, set to
    False, removes exactly its family's effect:
    - useless_spaces_enabled: collapse repeated spaces, trim them at line
      start and end, drop the space before a full stop (`rules.useless_spaces`).
    - unit_normalization_enabled: normalise unit spellings (KM, Kms → km;
      KG/m3 → kg/m³) (`rules.units`). Independent of add_nbsp_enabled.

    nbsp families (only with add_nbsp_enabled; see `rules.nbsps.NBSP_FAMILIES`):
    - quotes_enabled: inside « » and spaced ‹ ›.
    - double_punctuation_enabled: before ? ! : ; (not in "?!" nor "? !").
    - math_signs_enabled: after an isolated ± or = (not after an AsciiDoc
      heading marker).
    - numbered_references_enabled: « article 3 », « coef. 2 », « partie 1 », « § 2 ».
    - units_enabled: between a number and its unit, hours included
      (« 10 cm », « 2 h »).
    - percent_currency_enabled: before %, € and $ (« 10 % », « 50 € »).
    - ordinal_nbsp_enabled: after a superscript ordinal suffix
      (1<sup>er</sup>&nbsp;janvier, n<sup>o</sup>&nbsp;5). Independent of
      format_sup_numbers_enabled, which creates the superscripts.
    - abbreviations_enabled: after usual abbreviations (« M. Dupont », « Dr Martin »).
    - digit_groups_enabled: between the groups of 3 digits of a number
      (« 1 000 000 »); years, small-number lists and phone numbers in pairs
      stay apart.
    - roman_numerals_enabled: between a noun and its roman numeral
      (« Louis XIV », « chapitre III »).

    The cleanups that follow the nbsp rules (no nbsp after a comma nor at the
    start of a line) always run with add_nbsp_enabled: they are safeguards,
    not choices.

    HTML tag attributes (`src`, `href`, `style`…) are never modified: they are
    not text (see `html_attributes`).
    """

    text, attributes = mask_attributes(text)

    if not keep_existing_nbsp:
        text = remove_all_nbsp(text)
    if useless_spaces_enabled:
        text = remove_useless_spaces(text, keep_nbsp=keep_existing_nbsp)
    if unit_normalization_enabled:
        text = normalize_units(text)
    if format_sup_numbers_enabled:
        text = format_sup_numbers(text)
    if format_dates_enabled:
        # Before times: a datetime (`2026-12-11 13:20`) is recognised while still ISO.
        text = format_dates(text)
    if format_times_enabled:
        text = format_times(text, nbsp=add_nbsp_enabled)
    if apostrophes_enabled:
        text = format_apostrophes(text)

    if add_nbsp_enabled:
        text = add_nbsp(
            text,
            quotes=quotes_enabled,
            double_punctuation=double_punctuation_enabled,
            math_signs=math_signs_enabled,
            numbered_references=numbered_references_enabled,
            units=units_enabled,
            percent_currency=percent_currency_enabled,
            ordinal_nbsp=ordinal_nbsp_enabled,
            abbreviations=abbreviations_enabled,
            digit_groups=digit_groups_enabled,
            roman_numerals=roman_numerals_enabled,
        )
        text = clean_nbsp_after_comma(text)
        text = clean_leading_nbsp(text)

    return restore_attributes(text, attributes)
