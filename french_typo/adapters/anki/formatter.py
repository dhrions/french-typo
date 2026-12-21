from french_typo.core.formatter import format_text
from french_typo.adapters.anki.rules import format_anki_specific_rules


def format_anki_html(
    text: str,
    *,
    format_sup_numbers_enabled: bool = True,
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
    apostrophes_enabled: bool = True,
) -> str:
    """
    Format Anki HTML content (clozes + Anki-specific rules).

    Non-breaking spaces are always on. The rule switches, all on by default,
    are those of `format_text` (see its docstring) and are forwarded to it;
    the Anki-specific rules that belong to a family (nbsp after a cloze or a
    closing tag before : ; ! ?, after a cloze before % € $ or a unit, after an
    ordinal suffix) follow the same switch. `apostrophes_enabled` is specific
    to this adapter: it writes « ’ » for a straight apostrophe between two
    letters, since Anki displays the HTML as is.
    """
    text = format_text(
        text,
        add_nbsp_enabled=True,
        format_sup_numbers_enabled=format_sup_numbers_enabled,
        useless_spaces_enabled=useless_spaces_enabled,
        unit_normalization_enabled=unit_normalization_enabled,
        quotes_enabled=quotes_enabled,
        double_punctuation_enabled=double_punctuation_enabled,
        math_signs_enabled=math_signs_enabled,
        numbered_references_enabled=numbered_references_enabled,
        units_enabled=units_enabled,
        percent_currency_enabled=percent_currency_enabled,
        ordinal_nbsp_enabled=ordinal_nbsp_enabled,
        abbreviations_enabled=abbreviations_enabled,
        digit_groups_enabled=digit_groups_enabled,
        roman_numerals_enabled=roman_numerals_enabled,
        apostrophes_enabled=apostrophes_enabled,
    )
    text = format_anki_specific_rules(
        text,
        double_punctuation=double_punctuation_enabled,
        percent_currency=percent_currency_enabled,
        units=units_enabled,
        ordinal_nbsp=ordinal_nbsp_enabled,
    )
    return text
