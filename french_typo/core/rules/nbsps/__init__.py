"""Non-breaking spaces (&nbsp;), one function per rule family.

`add_nbsp` chains the families in a fixed order; the order matters (e.g. the
hours rule must run before the units rule, the ordinal rule after the
punctuation rules). Each family is also usable on its own. The families live
in thematic modules (`punctuation`, `measures`, `words`); this module only
declares their order.
"""

from .measures import (
    UNIT_SYMBOLS,
    add_digit_group_nbsp,
    add_percent_currency_nbsp,
    add_unit_nbsp,
)
from .punctuation import add_double_punctuation_nbsp, add_math_sign_nbsp, add_quote_nbsp
from .words import add_abbreviation_nbsp, add_numbered_reference_nbsp, add_ordinal_suffix_nbsp


def remove_all_nbsp(text):
    """Turn every &nbsp; of the text into an ordinary space."""
    return text.replace('&nbsp;', ' ')


# Rule families in application order. The names are public: they are the
# stems of the `<name>_enabled` switches of `format_text`.
NBSP_FAMILIES = (
    ("quotes", add_quote_nbsp),
    ("double_punctuation", add_double_punctuation_nbsp),
    ("math_signs", add_math_sign_nbsp),
    ("numbered_references", add_numbered_reference_nbsp),
    ("digit_groups", add_digit_group_nbsp),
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
    digit_groups=True,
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
        "digit_groups": digit_groups,
        "units": units,
        "percent_currency": percent_currency,
        "ordinal_nbsp": ordinal_nbsp,
        "abbreviations": abbreviations,
    }
    for name, rule in NBSP_FAMILIES:
        if enabled[name]:
            text = rule(text)
    return text
