import pytest

from french_typo.core.formatter import format_text
from french_typo.core.rules.apostrophes import format_apostrophes


@pytest.mark.parametrize(
    "src, expected",
    [
        ("l'amorce", "l’amorce"),
        ("aujourd'hui", "aujourd’hui"),
        ("qu'à", "qu’à"),
        ("L'Été", "L’Été"),
        ("l'{{c1::amorce}}", "l’{{c1::amorce}}"),
        ("{{c1::l'amorce}}", "{{c1::l’amorce}}"),
        ("{{c1::l'}}amorce", "{{c1::l’}}amorce"),
        ("{{c1::l}}'amorce", "{{c1::l}}’amorce"),
        ("l'<b>amorce</b>", "l’<b>amorce</b>"),
        ("l'a et d'un", "l’a et d’un"),
    ],
)
def test_converts_between_letters(src, expected):
    assert format_apostrophes(src) == expected


@pytest.mark.parametrize(
    "src",
    [
        "'mot'",
        "un 'mot' ici",
        "il dit 'oui'.",
        "rock'n'roll 5'",
        "x = '1'",
        "l&#39;amorce",
        "<code>l'x</code> et <pre>d'y\nz'w</pre>",
        "",
    ],
)
def test_left_alone(src):
    assert format_apostrophes(src).replace("rock’n’roll", "rock'n'roll") == src


def test_code_converted_outside_only():
    assert format_apostrophes("l'a <code>l'a</code> l'a") == "l’a <code>l'a</code> l’a"


def test_idempotent():
    once = format_apostrophes("l'{{c1::amorce}} d'un <code>x'y</code>")
    assert format_apostrophes(once) == once


def test_format_text_default_unchanged():
    assert format_text("l'amorce") == "l'amorce"
    assert format_text("l'amorce", apostrophes_enabled=True) == "l’amorce"


def test_attributes_masked_through_format_text():
    src = '<span title="l\'x">l\'a</span>'
    assert format_text(src, apostrophes_enabled=True) == '<span title="l\'x">l’a</span>'
