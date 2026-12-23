"""Regressions of the hours and units nbsp rules: a word that starts with a
unit letter is not a unit."""

import pytest

from french_typo.core.formatter import format_text
from french_typo.core.rules.nbsps import add_unit_nbsp


@pytest.mark.parametrize(
    "text",
    [
        "3 hommes",
        "1 000 habitants",
        "3 ha",
        "3 heureux",
        "2 anses",
        "3 mois",
        "2 semaines",
        "4 Gothiques",
        "2 octets-clés",
        "les 2 Tout",
        "4G",
        "en 1789 l'Assemblée",
        "les 2 s'opposent",
        "en 2026 m’a dit",
        "en 2020 M. Dupont",
        "61 L‑16",
    ],
)
def test_word_after_a_number_is_not_a_unit(text):
    assert add_unit_nbsp(text) == text


@pytest.mark.parametrize(
    "text, expected",
    [
        ("2 h", "2&nbsp;h"),
        ("2h30", "2&nbsp;h30"),
        ("2 h 45 min", "2&nbsp;h 45&nbsp;min"),
        ("à 14 h.", "à 14&nbsp;h."),
        ("de 8 h-12 h", "de 8&nbsp;h-12&nbsp;h"),
        ("10 cm, 3 kg", "10&nbsp;cm, 3&nbsp;kg"),
        ("5 l et 2 L", "5&nbsp;l et 2&nbsp;L"),
        ("5 m² et 2 cm³", "5&nbsp;m² et 2&nbsp;cm³"),
        ("20°C", "20&nbsp;°C"),
        # Durations in full: a closed list, not the first letter of the word.
        ("3 heures", "3&nbsp;heures"),
        ("5 minutes", "5&nbsp;minutes"),
        ("10 secondes", "10&nbsp;secondes"),
        ("depuis 7 jours, puis 1 jour", "depuis 7&nbsp;jours, puis 1&nbsp;jour"),
        ("32 bits, 1 bit", "32&nbsp;bits, 1&nbsp;bit"),
        ("8 octets, 1 octet.", "8&nbsp;octets, 1&nbsp;octet."),
        ("64 ko, 64 Ko, 5 Mo", "64&nbsp;ko, 64&nbsp;Ko, 5&nbsp;Mo"),
        ("10 Go/s et 2 To", "10&nbsp;Go/s et 2&nbsp;To"),
        ("de 3 à 5 ans, 1 an.", "de 3 à 5&nbsp;ans, 1&nbsp;an."),
    ],
)
def test_real_units_keep_their_nbsp(text, expected):
    assert add_unit_nbsp(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("3 hommes à 13 h 20", "3 hommes à 13&nbsp;h&nbsp;20"),
        ("1 000 habitants, 2h30", "1&nbsp;000 habitants, 2&nbsp;h&nbsp;30"),
    ],
)
def test_hours_with_the_times_rule(text, expected):
    assert format_text(text, add_nbsp_enabled=True, format_times_enabled=True) == expected


def test_uppercase_units_normalised_before_the_nbsp():
    assert format_text("10 KM", add_nbsp_enabled=True) == "10&nbsp;km"


@pytest.mark.parametrize(
    "text, expected",
    [
        ("60 M€ et 2 k€", "60&nbsp;M€ et 2&nbsp;k€"),
        ("1 Md€", "1&nbsp;Md€"),
        ("10 €", "10&nbsp;€"),
    ],
)
def test_currency_multiplier_keeps_its_nbsp(text, expected):
    assert format_text(text, add_nbsp_enabled=True) == expected
