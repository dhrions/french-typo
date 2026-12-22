"""One switch per rule family in `format_text`: each one, off, removes exactly its
family's effect; all on by default."""

import inspect

import pytest

from french_typo.core.formatter import format_text
from french_typo.core.rules import NBSP_FAMILIES, add_nbsp

TEXT = "M. Dupont dit « oui » : x = 3, article 3, 10 cm, 50 %, le 1er jour, 1 000 habitants, Louis XIV."
ALL_ON = (
    "M.&nbsp;Dupont dit «&nbsp;oui&nbsp;»&nbsp;: x =&nbsp;3, article&nbsp;3, "
    "10&nbsp;cm, 50&nbsp;%, le 1<sup>er</sup>&nbsp;jour, 1&nbsp;000 habitants, Louis&nbsp;XIV."
)

# switch → (fragment with the family's effect, same fragment without it)
NBSP_CASES = {
    "quotes_enabled": ("«&nbsp;oui&nbsp;»", "« oui »"),
    "double_punctuation_enabled": ("»&nbsp;:", "» :"),
    "math_signs_enabled": ("=&nbsp;3", "= 3"),
    "numbered_references_enabled": ("article&nbsp;3", "article 3"),
    "units_enabled": ("10&nbsp;cm", "10 cm"),
    "percent_currency_enabled": ("50&nbsp;%", "50 %"),
    "ordinal_nbsp_enabled": ("</sup>&nbsp;jour", "</sup> jour"),
    "abbreviations_enabled": ("M.&nbsp;Dupont", "M. Dupont"),
    "digit_groups_enabled": ("1&nbsp;000", "1 000"),
    "roman_numerals_enabled": ("Louis&nbsp;XIV", "Louis XIV"),
}


def test_all_defaults_match_current_behaviour():
    assert format_text(TEXT, add_nbsp_enabled=True) == ALL_ON


def test_every_nbsp_family_has_a_switch():
    params = inspect.signature(format_text).parameters
    for name, _ in NBSP_FAMILIES:
        assert params[f"{name}_enabled"].default is True
    assert set(NBSP_CASES) == {f"{name}_enabled" for name, _ in NBSP_FAMILIES}


def test_existing_arguments_unchanged():
    params = list(inspect.signature(format_text).parameters)
    assert params[:5] == [
        "text",
        "add_nbsp_enabled",
        "format_sup_numbers_enabled",
        "keep_existing_nbsp",
        "format_times_enabled",
    ]


@pytest.mark.parametrize("switch", NBSP_CASES)
def test_nbsp_switch_off_removes_only_its_family(switch):
    with_effect, without_effect = NBSP_CASES[switch]
    assert ALL_ON.count(with_effect) == 1
    result = format_text(TEXT, add_nbsp_enabled=True, **{switch: False})
    assert result == ALL_ON.replace(with_effect, without_effect)


@pytest.mark.parametrize("switch", NBSP_CASES)
def test_nbsp_switches_do_nothing_without_add_nbsp(switch):
    assert format_text(TEXT, **{switch: False}) == format_text(TEXT)


def test_all_nbsp_switches_off_adds_no_nbsp():
    off = {switch: False for switch in NBSP_CASES}
    assert "&nbsp;" not in format_text(TEXT, add_nbsp_enabled=True, **off)


def test_hours_belong_to_units():
    assert format_text("à 2h30", add_nbsp_enabled=True) == "à 2&nbsp;h30"
    assert format_text("à 2h30", add_nbsp_enabled=True, units_enabled=False) == "à 2h30"


def test_currency_belongs_to_percent_currency():
    text = "50 € et 10 $"
    assert format_text(text, add_nbsp_enabled=True) == "50&nbsp;€ et 10&nbsp;$"
    assert format_text(text, add_nbsp_enabled=True, percent_currency_enabled=False) == text


def test_section_sign_belongs_to_numbered_references():
    assert format_text("§ 2", add_nbsp_enabled=True) == "§&nbsp;2"
    assert format_text("§ 2", add_nbsp_enabled=True, numbered_references_enabled=False) == "§ 2"


def test_spaced_single_quotes_belong_to_quotes():
    text = "‹ salut ›"
    assert format_text(text, add_nbsp_enabled=True) == "‹&nbsp;salut&nbsp;›"
    assert format_text(text, add_nbsp_enabled=True, quotes_enabled=False) == text


def test_useless_spaces_switch():
    text = "Trop  d'espaces ici . 10 KM"
    assert format_text(text) == "Trop d'espaces ici. 10 km"
    assert format_text(text, useless_spaces_enabled=False) == "Trop  d'espaces ici . 10 km"


def test_unit_normalization_switch():
    text = "10 KM et 3 KG/m3"
    assert format_text(text) == "10 km et 3 kg/m³"
    assert format_text(text, unit_normalization_enabled=False) == text


def test_unit_normalization_is_independent_of_units_nbsp():
    result = format_text("10 KM", add_nbsp_enabled=True, units_enabled=False)
    assert result == "10 km"


def test_add_nbsp_defaults_apply_every_family():
    assert add_nbsp("« oui » : M. X") == "«&nbsp;oui&nbsp;»&nbsp;: M.&nbsp;X"
    assert add_nbsp("« oui » : M. X", quotes=False) == "« oui »&nbsp;: M.&nbsp;X"
