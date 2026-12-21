"""Report dates written in letters (« le 27 novembre 2026 »), never rewrite them.

Rule: a date read in a sentence is written DD/MM/YYYY (« le 27/11/2026 »). The formatter
rewrites an ISO date (`french_typo.core.rules.dates`), whose reading is certain; a date in
letters is only reported, because its conversion is not: « le 3 décembre » has no year, and
« le 14 juillet » may name an event rather than a date.

Reported: a day (« 3 », « 03 », « 1er », « 1^er^ », « premier ») followed by a month name,
with or without a year. Left out: a month without a day (« en décembre 2026 »), inline code,
URLs and macro targets, a date inside a quotation (quoted text, or an example shown in
quotes: « 1^er^ janvier »), the date in the title of a legal text (« l'arrêté du 31 août
2021 ») and the entries of a bibliography (`prose_lines`).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from french_typo.adapters.asciidoc.prose_lines import inside_quotation, prose_lines
from french_typo.adapters.asciidoc.protected import mask_protected

RULE_ID = "date-in-letters"

_SPACE = r"[ \t  ]+"
_MONTHS = (
    "janvier", "février", "fevrier", "mars", "avril", "mai", "juin", "juillet", "août",
    "aout", "septembre", "octobre", "novembre", "décembre", "decembre",
)
_DATE_IN_LETTERS = re.compile(
    r"(?<![\w.,/^])"
    r"(?:1er|1\^er\^|premier|3[01]|[12]\d|0?[1-9])"
    rf"{_SPACE}(?:{'|'.join(_MONTHS)})"
    rf"(?:{_SPACE}\d{{4}}(?!\d))?"
    r"(?![\w-])",
    re.IGNORECASE,
)

# The title of a legal text carries its date in letters by convention (« l'arrêté du 31 août
# 2021 », « le décret n° 2021-123 du 3 mars 2021 »): it is a name, not a date being read.
_LEGAL_TEXT_BEFORE = re.compile(
    r"\b(?:lois?|arrêtés?|arrêts?|décrets?|ordonnances?|circulaires?|directives?|règlements?"
    r"|délibérations?)"
    r"(?:\s+n\S{0,8}\s*[\w./-]+)?\s+du\s+$",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class DateInLetters:
    path: Path
    line: int
    date: str

    def render(self) -> str:
        date = re.sub(r"[  ]", " ", self.date)
        return (
            f"{self.path}:{self.line}\n"
            f"  ! {RULE_ID} : « {date} » écrite en toutes lettres, à écrire JJ/MM/AAAA "
            "(sauf citation ou nom d'événement)"
        )


def find_dates_in_letters(line: str) -> list[str]:
    """Dates written in letters in one prose line."""
    masked, _ = mask_protected(line)
    return [
        m.group(0)
        for m in _DATE_IN_LETTERS.finditer(masked)
        if not inside_quotation(masked, m, bare_counts=True)
        and not _LEGAL_TEXT_BEFORE.search(masked[: m.start()])
    ]


def check_dates_in_letters(path: Path) -> list[DateInLetters]:
    """Report the dates written in letters, skipping non-prose lines."""
    return [
        DateInLetters(path, number, date)
        for number, line in prose_lines(path.read_text(encoding="utf-8"))
        for date in find_dates_in_letters(line)
    ]
