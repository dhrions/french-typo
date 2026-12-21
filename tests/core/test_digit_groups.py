"""The digit_groups nbsp family: groups of 3 digits of one number."""

import pytest

from french_typo.core.formatter import format_text
from french_typo.core.rules.nbsps import add_digit_group_nbsp


@pytest.mark.parametrize(
    "text, expected",
    [
        ("1 000", "1&nbsp;000"),
        ("1 000 000 habitants", "1&nbsp;000&nbsp;000 habitants"),
        ("42 317 notes", "42&nbsp;317 notes"),
        ("de 1 000 à 2 000", "de 1&nbsp;000 à 2&nbsp;000"),
        ("π = 3,141 592", "π = 3,141&nbsp;592"),
        ("−1 000 m", "−1&nbsp;000 m"),
        ("(1 000)", "(1&nbsp;000)"),
        ("1&nbsp;000 000", "1&nbsp;000&nbsp;000"),
    ],
)
def test_groups_of_one_number(text, expected):
    assert add_digit_group_nbsp(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "en 2026 2027",
        "en 2026 100 personnes",
        "1 2 3",
        "de 1 à 10",
        "01 23 45 67 89",
        "ISBN 978 2 07 036822 8",
        "0800 123 456",
        "A320 000",
        "1 0000",
        "1 00",
    ],
)
def test_what_is_not_one_number_stays_apart(text):
    assert add_digit_group_nbsp(text) == text


def test_switch():
    assert format_text("1 000", add_nbsp_enabled=True) == "1&nbsp;000"
    assert format_text("1 000", add_nbsp_enabled=True, digit_groups_enabled=False) == "1 000"
    assert format_text("1 000") == "1 000"


def test_with_unit_and_percent():
    assert format_text("1 000 km et 2 500 %", add_nbsp_enabled=True) == (
        "1&nbsp;000&nbsp;km et 2&nbsp;500&nbsp;%"
    )
