"""`format_anki_html` forwards the rule switches to `format_text`, and the
Anki-specific rules (clozes, closing tags) follow them."""

import inspect

import pytest

from french_typo.adapters.anki.formatter import format_anki_html
from french_typo.adapters.anki.rules import format_anki_specific_rules
from french_typo.core.formatter import format_text

# switch → (input, output with the switch on, output with the switch off)
CASES = {
    "apostrophes_enabled": (
        "l'{{c1::amorce}}",
        "l’{{c1::amorce}}",
        "l'{{c1::amorce}}",
    ),
    "double_punctuation_enabled": (
        "Capitale ? {{c1::Paris}} ! <b>Note</b>: x {{c2::y}};",
        "Capitale&nbsp;? {{c1::Paris}}&nbsp;! <b>Note</b>&nbsp;: x {{c2::y}}&nbsp;;",
        "Capitale ? {{c1::Paris}} ! <b>Note</b>: x {{c2::y}};",
    ),
    "percent_currency_enabled": (
        "{{c1::10}}% et {{c2::20}} € et 30 $",
        "{{c1::10}}&nbsp;% et {{c2::20}}&nbsp;€ et 30&nbsp;$",
        "{{c1::10}}% et {{c2::20}} € et 30 $",
    ),
    "units_enabled": (
        "{{c1::5}} min et 10 km",
        "{{c1::5}}&nbsp;min et 10&nbsp;km",
        "{{c1::5}} min et 10 km",
    ),
    "ordinal_nbsp_enabled": (
        "n°{{c1::3}}, le 1er jour, n° 5",
        "n<sup>o</sup>&nbsp;{{c1::3}}, le 1<sup>er</sup>&nbsp;jour, n<sup>o</sup>&nbsp;5",
        "n<sup>o</sup>{{c1::3}}, le 1<sup>er</sup> jour, n<sup>o</sup> 5",
    ),
    "quotes_enabled": (
        "« {{c1::oui}} »",
        "«&nbsp;{{c1::oui}}&nbsp;»",
        "« {{c1::oui}} »",
    ),
    "abbreviations_enabled": (
        "M. Dupont, {{c1::Dr Martin}}",
        "M.&nbsp;Dupont, {{c1::Dr&nbsp;Martin}}",
        "M. Dupont, {{c1::Dr Martin}}",
    ),
    "digit_groups_enabled": (
        "{{c1::1 000 000}} habitants, en 2026 2027",
        "{{c1::1&nbsp;000&nbsp;000}} habitants, en 2026 2027",
        "{{c1::1 000 000}} habitants, en 2026 2027",
    ),
    "roman_numerals_enabled": (
        "Louis {{c1::XIV}}, chapitre III",
        "Louis&nbsp;{{c1::XIV}}, chapitre&nbsp;III",
        "Louis {{c1::XIV}}, chapitre III",
    ),
    "math_signs_enabled": ("x = {{c1::3}}", "x =&nbsp;{{c1::3}}", "x = {{c1::3}}"),
    "numbered_references_enabled": (
        "{{c1::article 3}}, § 2",
        "{{c1::article&nbsp;3}}, §&nbsp;2",
        "{{c1::article 3}}, § 2",
    ),
    "format_sup_numbers_enabled": ("le 1er jour", "le 1<sup>er</sup>&nbsp;jour", "le 1er jour"),
    "useless_spaces_enabled": ("un  {{c1::mot}}", "un {{c1::mot}}", "un  {{c1::mot}}"),
    "unit_normalization_enabled": ("{{c1::10}} KM", "{{c1::10}}&nbsp;km", "{{c1::10}} KM"),
}


@pytest.mark.parametrize("switch", CASES)
def test_switch_on_by_default(switch):
    text, on, _ = CASES[switch]
    assert format_anki_html(text) == on


@pytest.mark.parametrize("switch", CASES)
def test_switch_off(switch):
    text, _, off = CASES[switch]
    assert format_anki_html(text, **{switch: False}) == off


def test_forwards_every_rule_switch_of_format_text():
    core = inspect.signature(format_text).parameters
    anki = inspect.signature(format_anki_html).parameters
    switches = {name for name in core if name.endswith("_enabled")}
    switches -= {"add_nbsp_enabled", "format_times_enabled", "format_dates_enabled"}
    assert switches <= set(anki)
    assert all(anki[name].default is True for name in switches)
    assert set(CASES) == switches


def test_one_switch_off_leaves_the_other_families():
    text = "« {{c1::oui}} » : {{c2::10}}% le 1er"
    assert format_anki_html(text, quotes_enabled=False) == (
        "« {{c1::oui}} »&nbsp;: {{c2::10}}&nbsp;% le 1<sup>er</sup>"
    )


def test_anki_specific_rules_respect_switches_after_cloze():
    text = "{{c1::a}}: {{c2::1}}% {{c3::2}} h n<sup>o</sup>{{c4::5}}"
    assert format_anki_specific_rules(text) == (
        "{{c1::a}}&nbsp;: {{c2::1}}&nbsp;% {{c3::2}}&nbsp;h n<sup>o</sup>&nbsp;{{c4::5}}"
    )
    assert format_anki_specific_rules(
        text, double_punctuation=False, percent_currency=False, units=False, ordinal_nbsp=False
    ) == text
