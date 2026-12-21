"""Regressions of the nbsp rules around Anki clozes ({{c1::...}})."""

import pytest

from french_typo.adapters.anki.formatter import format_anki_html
from french_typo.adapters.anki.rules import add_nbsp_with_anki_tags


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
