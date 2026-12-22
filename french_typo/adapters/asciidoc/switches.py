"""Rule names accepted by `--disable`, mapped to the `format_text` switches.

Each name is a short, stable kebab-case identifier; the value is the keyword of
`format_text` that turns that rule family off when False, with a one-line
description of the rule (French, shown in the documentation). `attributes` is the exception:
the AsciiDoc formatter handles it itself, and leaves the attribute entries as written.
"""

DISABLE_NAMES = {
    "times": ("format_times_enabled", "heures écrites « 13 h 20 »"),
    "dates": ("format_dates_enabled", "dates ISO de la prose écrites JJ/MM/AAAA"),
    "quotes": ("quotes_enabled", "espaces insécables dans les guillemets « »"),
    "double-punctuation": ("double_punctuation_enabled", "espace insécable avant « : ; ? ! »"),
    "math-signs": ("math_signs_enabled", "espaces insécables autour de + − × ÷ ="),
    "numbered-references": ("numbered_references_enabled", "espace insécable après « article », « partie », « coef. » et « § »"),
    "digit-groups": ("digit_groups_enabled", "espaces insécables entre les tranches de chiffres (1 000 000)"),
    "roman-numerals": ("roman_numerals_enabled", "espace insécable avant un chiffre romain (Louis XIV)"),
    "units": ("units_enabled", "espace insécable entre un nombre et son unité"),
    "percent-currency": ("percent_currency_enabled", "espace insécable avant % et les devises"),
    "ordinal-nbsp": ("ordinal_nbsp_enabled", "espace insécable après un ordinal (1er, 2e)"),
    "abbreviations": ("abbreviations_enabled", "espace insécable après une abréviation"),
    "superscripts": ("format_sup_numbers_enabled", "ordinaux et n° en exposant (1^er^)"),
    "useless-spaces": ("useless_spaces_enabled", "espaces superflues supprimées"),
    "unit-normalization": ("unit_normalization_enabled", "unités normalisées (10 KM devient 10 km)"),
    "attributes": ("attributes_enabled", "toutes les règles dans la valeur des attributs (:description:)"),
}


def disabled_switches(names):
    """Turn the names given to `--disable` into `format_text` keyword arguments."""
    return {DISABLE_NAMES[name][0]: False for name in names}
