import pytest

from french_typo.adapters.anki.formatter import format_anki_html
from french_typo.core.formatter import format_text
from french_typo.core.rules.dates import format_dates


@pytest.mark.parametrize(
    "text, expected",
    [
        ("le 2026-11-27", "le 27/11/2026"),
        ("Le 2026-12-21.", "Le 21/12/2026."),
        ("le 2026-12-21, puis", "le 21/12/2026, puis"),
        ("(2026-12-21)", "(21/12/2026)"),
        ("2026-12-21 : relecture", "21/12/2026 : relecture"),
        ("le\u00a02026-12-21", "le\u00a021/12/2026"),
        ("le&nbsp;2026-12-21", "le&nbsp;21/12/2026"),
        ("|2026-12-21 |fait", "|21/12/2026 |fait"),
        ("le 2024-02-29", "le 29/02/2024"),
        ("le 2026-01-01 UTC", "le 01/01/2026 UTC"),
    ],
)
def test_prose_dates_rewritten(text, expected):
    assert format_dates(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("du 2026-12-01 au 2026-12-05", "du 01/12/2026 au 05/12/2026"),
        ("2026-12-01–2026-12-05", "01/12/2026–05/12/2026"),
        ("2026-12-01 – 2026-12-05", "01/12/2026 – 05/12/2026"),
    ],
)
def test_ranges_with_words_or_en_dash_rewritten_on_both_ends(text, expected):
    assert format_dates(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        # File names and paths.
        "incident-2026-12-21.adoc",
        "2026-12-21-notes.md",
        "voir 2026-12-21.md",
        "/var/log/2026-12-21/",
        "C:\\logs\\2026-12-21",
        # Glued to a letter, digit, underscore, hyphen, slash, dot, T, colon...
        "2026-12-11T13:20",
        "v2026-01-01",
        "2026-12-11_backup",
        "12026-12-11",
        "2026-12-112",
        "x.2026-12-11",
        "at:2026-12-11",
        "since=2026-12-11",
        "#2026-12-11",
        "@2026-12-11",
        "+2026-12-11",
        "2026-12-11+01:00",
        "2026-12-11.5",
        # Ranges joined by a hyphen or a slash.
        "2026-12-01-2026-12-05",
        "2026-12-01/2026-12-05",
        # ISO weeks, ordinal dates, year-months.
        "semaine 2026-W51",
        "jour 2026-355",
        "en 2026-12",
        "2026-W51-3",
        # Invalid dates.
        "le 2026-13-01",
        "le 2026-02-30",
        "le 2025-02-29",
        "le 2026-00-10",
        "le 2026-12-00",
        # A datetime is data.
        "le 2026-12-11 13:20",
        "le 2026-12-11 13:20:05",
        "le 2026-12-11 9:05",
        "le 2026-12-11 13h20",
        "le 2026-12-11 13 h 20",
        "le 2026-12-11 13h",
        "le 2026-12-11\u00a013:20",
        # Inline anchor.
        "[[2026-12-11]]",
        # Quotations.
        "il affiche « Dernière modification : 2026-12-11 »",
        "« 2026-12-11 »",
        "il affiche “2026-12-11 ok”",
        'il affiche "2026-12-11 ok"',
    ],
)
def test_left_alone(text):
    assert format_dates(text) == text


def test_quotation_elsewhere_on_the_line_does_not_block():
    assert format_dates("« oui », le 2026-12-11") == "« oui », le 11/12/2026"


def test_date_followed_by_a_number_that_is_not_a_time_is_rewritten():
    assert format_dates("le 2026-12-11 3 fois") == "le 11/12/2026 3 fois"


def test_idempotent():
    once = format_dates("le 2026-12-11 et le 2026-12-12")
    assert format_dates(once) == once


def test_off_by_default_in_core():
    assert format_text("le 2026-12-11") == "le 2026-12-11"


def test_core_switch():
    assert format_text("le 2026-12-11", format_dates_enabled=True) == "le 11/12/2026"


def test_core_datetime_left_alone_with_times_on():
    text = "le 2026-12-11 13:20"
    assert format_text(text, format_dates_enabled=True, format_times_enabled=True) == text


def test_core_with_nbsp_rules():
    result = format_text("le 2026-12-11 : 10 kg", add_nbsp_enabled=True, format_dates_enabled=True)
    assert result == "le 11/12/2026&nbsp;: 10&nbsp;kg"


def test_anki_is_excluded():
    # Anki HTML is out of scope, like the times rule: a cloze (`{{c1::2026-12-11}}`) would
    # silently change the answer of a card.
    assert format_anki_html("le 2026-12-11") == "le 2026-12-11"
    assert format_anki_html("{{c1::2026-12-11}}") == "{{c1::2026-12-11}}"
