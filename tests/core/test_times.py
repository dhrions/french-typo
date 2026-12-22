"""Times of day written « 13 h 20 » (core rule)."""

import pytest

from french_typo.adapters.anki.formatter import format_anki_html
from french_typo.core.formatter import format_text
from french_typo.core.rules.times import format_times

N = "&nbsp;"


@pytest.mark.parametrize(
    "text, expected",
    [
        ("à 13:20.", "à 13 h 20."),
        ("à 08:00, puis", "à 8 h, puis"),
        ("00:30", "0 h 30"),
        ("12:21:46 UTC", "12 h 21 min 46 s UTC"),
        ("13h20", "13 h 20"),
        ("13H20", "13 h 20"),
        ("8h00", "8 h"),
        ("13h00", "13 h"),
        ("13 h 00", "13 h"),
        ("08h", "8 h"),
        ("13h", "13 h"),
        ("48h", "48 h"),
        ("2h45min", "2 h 45 min"),
        ("2h00min", "2 h 00 min"),
        ("12h21min46s", "12 h 21 min 46 s"),
        ("8h-12h", "8 h-12 h"),
        ("07:40-07:42", "7 h 40-7 h 42"),
        ("06:51–07:10", "6 h 51–7 h 10"),
        ("13:20 et 14:05", "13 h 20 et 14 h 05"),
        ("(13:20)", "(13 h 20)"),
        ("|13:20", "|13 h 20"),
        ("Vers 17:43 : la box", "Vers 17 h 43 : la box"),
        ("le 26/11 à 17:34", "le 26/11 à 17 h 34"),
        ("ouvert (13:20, 14:05)", "ouvert (13 h 20, 14 h 05)"),
        ("Panne. (Vers 17:43, 18:10)", "Panne. (Vers 17 h 43, 18 h 10)"),
    ],
)
def test_rewritten(text, expected):
    assert format_times(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        # Not times: ratios, scores, ports, addresses, versions, decimals.
        "16:9", "4:3", "2:1", "format 16:10", "écran 16:10", "ratio 16:9",
        "localhost:8080", "port :443", "10.0.0.1:22", "fe80::12:34", "aa:bb:12:34",
        "1.2:3", "13:20,5", "1,13:20", "dit Jean 3:16",
        # References to a passage: the bracket does not hide the capitalised word, and what
        # follows the first reference is one too (a position in a recording, a verse).
        "la raison (Dup 08:30)", "la raison (Dup 08:30, 09:26)", "dit Jean 13:16, 14:12 et 15:10",
        # Data: ISO datetimes and datetimes.
        "2026-12-11T13:20", "2026-12-11 13:20:00", "2026-12-11 13:20",
        # Invalid values.
        "25:00", "13:60", "12:30:61", "25h30", "13h75",
        # Ambiguous: a race duration as much as a time; ranges and alternatives.
        "1:30:00", "08:46/08:58", "13:20-14:30:00", "13:20-x",
        # UTC offsets.
        "UTC+02:00", "UTC-08:00", "UTC−08:00", "±01:00",
        # Already correct, or not the « h » notation.
        "13 h 20", "13 h", "8 h", "12 h 21 min 46 s", "5 heures", "1H 2026", "UTC-8h",
        "24h/24", "3h3", "100h", "1.5h", "130 km/h", "10 kWh", "H264", "x86h",
        # AsciiDoc definition list.
        "Term:: texte",
    ],
)
def test_left_alone(text):
    assert format_times(text) == text
    assert format_times(text, nbsp=True).replace(N, " ") == text


def test_nbsp_around_every_unit():
    assert format_times("à 13:20.", nbsp=True) == f"à 13{N}h{N}20."
    assert format_times("12:21:46", nbsp=True) == f"12{N}h{N}21{N}min{N}46{N}s"
    assert format_times("13 h 20", nbsp=True) == f"13{N}h{N}20"
    assert format_times("2h45min", nbsp=True) == f"2{N}h{N}45{N}min"


def test_existing_nbsp_kept_without_nbsp_option():
    assert format_times(f"13{N}h{N}20") == f"13{N}h{N}20"
    assert format_times("13 h 00") == "13 h"


@pytest.mark.parametrize("text", ["à 13:20", "08:00", "12:21:46", "13h20", "2h00min", "8h-12h"])
@pytest.mark.parametrize("nbsp", [False, True])
def test_idempotent(text, nbsp):
    once = format_times(text, nbsp=nbsp)
    assert format_times(once, nbsp=nbsp) == once


def test_core_with_nbsp_rules_keeps_one_nbsp_per_space():
    result = format_text("à 13h20 et 12:21:46", add_nbsp_enabled=True, format_times_enabled=True)
    assert result == f"à 13{N}h{N}20 et 12{N}h{N}21{N}min{N}46{N}s"


def test_off_by_default_in_core():
    assert format_text("à 13:20") == "à 13:20"


def test_anki_is_excluded():
    # Anki HTML is out of scope: its own notes conventions, and cloze syntax (`{{c1::13:20}}`)
    # where a rewrite would silently change the answer of a card.
    assert format_anki_html("à 13:20") == "à 13:20"
    assert format_anki_html("{{c1::08:00}}") == "{{c1::08:00}}"
