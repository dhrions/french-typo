"""Regressions of the nbsp rules around Anki clozes ({{c1::...}})."""

import pytest

from french_typo.adapters.anki.formatter import format_anki_html
from french_typo.adapters.anki.rules import add_nbsp_with_anki_tags, clean_nbsp_after_cloze


@pytest.mark.parametrize(
    "text",
    [
        "{{c1::5}}min",
        "{{c1::rapide}}ment",
        "{{c1::chat}}s",
        "{{c1::5}}km",
    ],
)
def test_no_space_inserted_after_a_cloze(text):
    assert add_nbsp_with_anki_tags(text) == text
    assert format_anki_html(text) == text


@pytest.mark.parametrize(
    "text",
    [
        "{{c1::Paul}} s'est levé",
        "{{c1::5}} mois",
        "{{c1::3}} minutes",
        "{{c1::2}} hommes",
        "{{c1::le}} gras",
    ],
)
def test_no_nbsp_after_a_cloze_before_a_word(text):
    assert add_nbsp_with_anki_tags(text) == text


@pytest.mark.parametrize(
    "text, expected",
    [
        ("{{c1::5}} km", "{{c1::5}}&nbsp;km"),
        ("{{c1::5}} min.", "{{c1::5}}&nbsp;min."),
        ("{{c1::90}} km/h", "{{c1::90}}&nbsp;km/h"),
        ("{{c1::20}} °C", "{{c1::20}}&nbsp;°C"),
    ],
)
def test_existing_space_before_a_unit_after_a_cloze_becomes_nbsp(text, expected):
    assert add_nbsp_with_anki_tags(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("{{c1::5}} km", "{{c1::5}}&nbsp;km"),
        ("à {{c1::90}} km/h.", "à {{c1::90}}&nbsp;km/h."),
        ("{{c1::2}} h et {{c2::30}} min", "{{c1::2}}&nbsp;h et {{c2::30}}&nbsp;min"),
    ],
)
def test_unit_nbsp_after_a_cloze_survives_the_cleanup(text, expected):
    assert format_anki_html(text) == expected


def test_unit_nbsp_after_a_cloze_follows_the_units_switch():
    assert format_anki_html("{{c1::5}} km", units_enabled=False) == "{{c1::5}} km"


def test_cleanup_still_removes_nbsp_before_a_word():
    assert clean_nbsp_after_cloze("{{c1::5}}&nbsp;kilomètres") == "{{c1::5}} kilomètres"
    assert clean_nbsp_after_cloze("{{c1::5}}&nbsp;km") == "{{c1::5}}&nbsp;km"
    assert clean_nbsp_after_cloze("{{c1::5}}&nbsp;km", units=False) == "{{c1::5}} km"


@pytest.mark.parametrize(
    "text, expected",
    [
        ("M. {{c1::Dupont}}", "M.&nbsp;{{c1::Dupont}}"),
        ("le Dr {{c1::Martin}} et Mme {{c2::Curie}}", "le Dr&nbsp;{{c1::Martin}} et Mme&nbsp;{{c2::Curie}}"),
    ],
)
def test_abbreviation_before_a_cloze(text, expected):
    assert format_anki_html(text) == expected


def test_abbreviation_before_a_cloze_follows_its_switch():
    assert format_anki_html("M. {{c1::Dupont}}", abbreviations_enabled=False) == "M. {{c1::Dupont}}"


def test_abbreviation_before_a_single_brace_is_untouched():
    assert format_anki_html("M. {x}") == "M. {x}"
