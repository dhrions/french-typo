"""Snapshot of format_anki_html on representative Anki HTML.

Captured before add_nbsp was split into rule families: the split must not
change any of these outputs. Expected values change only with a bug fix,
named here:
- ``{{c1::5}}min`` no longer gains a space after the cloze (no space is
  ever inserted after a cloze).
- ``1 000 000 habitants`` no longer gets a nbsp before « habitants »: the
  hours rule took its « h » for an hour.
- ``{{c1::5}} km`` keeps the nbsp the units rule puts after the cloze (the
  cloze cleanup used to remove it).
- ``1 000 000`` gets a nbsp between its groups of digits (new digit_groups
  family).
- ``Louis XIV`` gets a nbsp before its numeral (new roman_numerals family).
"""

import pytest

from french_typo.adapters.anki.formatter import format_anki_html

CASES = [
    ('Quelle est la capitale ? {{c1::Paris}} !', 'Quelle est la capitale&nbsp;? {{c1::Paris}}&nbsp;!'),
    ('<b>Définition</b>: un mot', '<b>Définition</b>&nbsp;: un mot'),
    ('<b>Note</b> : texte', '<b>Note</b>&nbsp;: texte'),
    ('Il a dit « bonjour » et ‹ salut ›.', 'Il a dit «&nbsp;bonjour&nbsp;» et ‹&nbsp;salut&nbsp;›.'),
    ('{{c1::5}} km et {{c2::10}}% puis {{c3::20}} €', '{{c1::5}}&nbsp;km et {{c2::10}}&nbsp;% puis {{c3::20}}&nbsp;€'),
    ('{{c1::5}}min, {{c1::chat}}s', '{{c1::5}}min, {{c1::chat}}s'),
    ('le 1er janvier, le 2e jour, n° 5, n°{{c1::3}}', 'le 1<sup>er</sup>&nbsp;janvier, le 2<sup>e</sup>&nbsp;jour, n<sup>o</sup>&nbsp;5, n<sup>o</sup>&nbsp;{{c1::3}}'),
    ('M. Dupont et Dr Martin à St Étienne', 'M.&nbsp;Dupont et Dr&nbsp;Martin à St&nbsp;Étienne'),
    ('article 3, § 2, coef. 4, partie 1', 'article&nbsp;3, §&nbsp;2, coef.&nbsp;4, partie&nbsp;1'),
    ('x = 3 ± 2', 'x =&nbsp;3 ±&nbsp;2'),
    ('Il est 2h30, à 10 cm, 50 %, 10 $', 'Il est 2&nbsp;h30, à 10&nbsp;cm, 50&nbsp;%, 10&nbsp;$'),
    ('Quoi ?! Vraiment ? !', 'Quoi ?! Vraiment ? !'),
    ('<i>Louis XIV</i> : roi, 1 000 000 habitants', '<i>Louis&nbsp;XIV</i>&nbsp;: roi, 1&nbsp;000&nbsp;000 habitants'),
    ('Lien <a href="https://x.fr/a%C3%A9">ici</a> : voir', 'Lien <a href="https://x.fr/a%C3%A9">ici</a>&nbsp;: voir'),
    ('{{c1::Napoléon}} : empereur ; {{c2::1804}}', '{{c1::Napoléon}}&nbsp;: empereur&nbsp;; {{c2::1804}}'),
    ('  début ; fin   ', 'début&nbsp;; fin'),
]


@pytest.mark.parametrize("text, expected", CASES)
def test_format_anki_html_snapshot(text, expected):
    assert format_anki_html(text) == expected
