"""Regressions of the nbsp after a superscript ordinal suffix."""

import pytest

from french_typo.adapters.anki.formatter import format_anki_html
from french_typo.core.rules.nbsps import add_ordinal_suffix_nbsp


@pytest.mark.parametrize(
    "text",
    [
        "le 4<sup>e</sup> , puis",
        "le 1<sup>er</sup> ; puis",
        "le 2<sup>d</sup> .",
        "le 4<sup>e</sup> »",
    ],
)
def test_no_nbsp_after_a_suffix_before_punctuation(text):
    assert add_ordinal_suffix_nbsp(text) == text


@pytest.mark.parametrize(
    "text, expected",
    [
        ("le 1<sup>er</sup> janvier", "le 1<sup>er</sup>&nbsp;janvier"),
        ("le 4<sup>e</sup> {{c1::siècle}}", "le 4<sup>e</sup>&nbsp;{{c1::siècle}}"),
        ("le 4<sup>e</sup> <b>siècle</b>", "le 4<sup>e</sup>&nbsp;<b>siècle</b>"),
        ("n<sup>o</sup> 5", "n<sup>o</sup>&nbsp;5"),
    ],
)
def test_nbsp_after_a_suffix_before_the_bound_word(text, expected):
    assert add_ordinal_suffix_nbsp(text) == expected


def test_anki_suffix_before_comma():
    assert format_anki_html("le 4e , puis") == "le 4<sup>e</sup> , puis"
