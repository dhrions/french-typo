"""Write an ISO date read in a sentence as « 27/11/2026 ».

Rewritten form: ``2026-11-27`` → ``27/11/2026``. Both ends of a range written with words or an
en dash are rewritten (``du 2026-12-01 au 2026-12-05``, ``2026-12-01–2026-12-05``).

A date that is data (file name, configuration value, log timestamp) keeps its tool's format.
This rule rewrites text in place, so it only acts when the reading is unambiguous. Left alone
on purpose:

* a date glued to a letter, digit, ``_``, ``-``, ``/``, ``\\``, ``.``, ``:``, ``+``, ``=``,
  ``#``, ``@`` or ``~``: file names and paths (``incident-2026-12-21.adoc``,
  ``2026-12-21-notes.md``, ``/var/log/2026-12-21/``), ISO datetimes (``2026-12-11T13:20``),
  identifiers (``v2026-01-01``, ``2026-12-11_backup``), a range joined by a hyphen or a slash
  (``2026-12-01-2026-12-05``, ``2026-12-01/2026-12-05``); a full stop or a comma is only
  allowed when no letter or digit follows it (« le 2026-12-21. »);
* an inline anchor (``[[2026-12-21]]``);
* a date followed by a time (``2026-12-11 13:20``, ``2026-12-11 13h20``): a datetime is data,
  and the times rule leaves that time alone too;
* a date inside a quotation (« … », “ … ”, "…"): quoted text, or a tool's output, keeps its
  own spelling;
* ISO weeks and ordinal dates (``2026-W51``, ``2026-355``), year-months (``2026-12``), which
  have no DD/MM/YYYY form;
* invalid dates (``2026-13-01``, ``2026-02-30``), checked with the calendar.

Inline code, blocks, attribute entries, URLs and macro targets are masked by the AsciiDoc
adapter before core rules run.
"""

from __future__ import annotations

import datetime
import re

# An ordinary, non-breaking or narrow non-breaking space, or the engine's entity.
_SPACE = r"(?:[ \t  ]|&nbsp;)"

_ISO_DATE = re.compile(
    r"(?<![\w\-/\\.:+=#@~])(?<!\[\[)"
    r"(\d{4})-(\d{2})-(\d{2})"
    r"(?![\w\-/\\:+=#@~]|[.,]\w)"
    rf"(?!{_SPACE}+\d{{1,2}}(?::\d{{2}}|{_SPACE}?[hH]\d{{2}}|{_SPACE}?h\b))"
)

# Quotation spans: a date inside one is left alone.
_QUOTATION = re.compile(r'«[^»]*»|“[^”]*”|"[^"\n]*"')


def _valid(year: str, month: str, day: str) -> bool:
    try:
        datetime.date(int(year), int(month), int(day))
    except ValueError:
        return False
    return True


def format_dates(text: str) -> str:
    """Rewrite the ISO dates of `text` as « 27/11/2026 » (see the module docstring)."""
    quotations = [m.span() for m in _QUOTATION.finditer(text)]

    def rewrite(match: re.Match[str]) -> str:
        year, month, day = match.groups()
        if not _valid(year, month, day):
            return match.group(0)
        if any(start < match.start() and match.end() < end for start, end in quotations):
            return match.group(0)
        return f"{day}/{month}/{year}"

    return _ISO_DATE.sub(rewrite, text)
