"""The roman_numerals nbsp family: a noun and its number in roman numerals."""

import pytest

from french_typo.core.formatter import format_text
from french_typo.core.rules.nbsps import add_roman_numeral_nbsp


@pytest.mark.parametrize(
    "text, expected",
    [
        ("le roi Louis XIV régna", "le roi Louis&nbsp;XIV régna"),
        ("Louis XIV régna", "Louis&nbsp;XIV régna"),
        ("Jean-Paul II", "Jean-Paul&nbsp;II"),
        ("le roi Charles X", "le roi Charles&nbsp;X"),
        ("François Ier", "François&nbsp;Ier"),
        ("Napoléon I<sup>er</sup>", "Napoléon&nbsp;I<sup>er</sup>"),
        ("au chapitre III", "au chapitre&nbsp;III"),
        ("Chapitre IV", "Chapitre&nbsp;IV"),
        ("Partie I", "Partie&nbsp;I"),
        ("phase II, type I", "phase&nbsp;II, type&nbsp;I"),
        ("acte V, scène II", "acte&nbsp;V, scène&nbsp;II"),
        ("livre III.", "livre&nbsp;III."),
        ("Louis {{c1::XIV}}", "Louis&nbsp;{{c1::XIV}}"),
        ("le pape Pie XII", "le pape Pie&nbsp;XII"),
    ],
)
def test_noun_and_its_numeral(text, expected):
    assert add_roman_numeral_nbsp(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "Then I said",
        "and John I left",
        "Soit X un ensemble",
        "Charles X régna",
        "Avec V",
        "vitamine C",
        "type C",
        "Le CD",
        "un CV",
        "le DC",
        "un MIX",
        "écran LCD",
        "un CDI",
        "Taille L",
        "Groupe IVb",
        "Plan V2",
        "Windows XP",
        "Au XVIII<sup>e</sup> siècle",
        "Dans X (dir.)",
        "La V<sup>e</sup> République",
        "Prenons X.",
        "Fin. Prenons X",
        "== Prenons X",
        "* Prenons V",
        "MM. Dupont",
        "en XIV",
    ],
)
def test_false_positives(text):
    assert add_roman_numeral_nbsp(text) == text


def test_switch():
    assert format_text("Louis XIV", add_nbsp_enabled=True) == "Louis&nbsp;XIV"
    assert format_text("Louis XIV", add_nbsp_enabled=True, roman_numerals_enabled=False) == "Louis XIV"
    assert format_text("Louis XIV") == "Louis XIV"


def test_lone_numeral_after_a_quote_starting_a_sentence():
    assert format_text("« Prenons X »", add_nbsp_enabled=True) == "«&nbsp;Prenons X&nbsp;»"
