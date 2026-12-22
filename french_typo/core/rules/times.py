"""Write a time of day read in a sentence as « 13 h 20 ».

Rewritten forms:

* clock notation ``13:20`` → ``13 h 20``, ``08:00`` → ``8 h``, ``00:30`` → ``0 h 30``,
  ``12:21:46`` → ``12 h 21 min 46 s``;
* the « h » notation without its spaces: ``13h20``, ``13H20`` → ``13 h 20``, ``8h00``,
  ``08h`` → ``8 h``, ``13h`` → ``13 h``, ``2h45min`` → ``2 h 45 min``,
  ``12h21min46s`` → ``12 h 21 min 46 s``.

This rule rewrites text in place, so it only acts when the reading is unambiguous. Left alone
on purpose:

* a clock time glued to a letter, digit, dot, comma, colon, slash, sign or hyphen: host:port,
  IPv6, MAC addresses, versions, decimals, ISO datetimes (``2026-12-11T13:20``), UTC offsets
  (``UTC+02:00``), alternatives (``08:46/08:58``); a hyphen joining 2 clock times is the
  exception (``07:40-07:42`` → ``7 h 40-7 h 42``), like an en dash (``06:51–07:10``);
* a clock time right after a digit and a space (``2026-12-11 13:20:00``, a datetime: data);
* invalid values (``25:00``, ``13:60``) and one-digit minutes (``16:9``, ``4:3``, ``2:1``);
* ``H:MM:00`` (``1:30:00``): as likely a race duration as a time, and its rewritten form
  differs (« 1 h 30 min » or « 1 h 30 »), so it is not guessed;
* a clock time after a word that announces a ratio or a score (« format 16:10 »), or after a
  capitalised word inside a sentence (« Jean 3:16 », a verse; « Vers 17:43 » at the start of
  a sentence is still rewritten), even behind an opening bracket (« la raison (Dup 08:30) »,
  a position in a recording), as well as the clock times listed after it (« Dup 08:30, 09:26 »);
* an uppercase « H » unless written ``13H20``: ``1H`` may be a half-year.

Inline code and blocks are masked by the AsciiDoc adapter before core rules run: a timestamp
copied from a log lives there and is data.

Separators: with ``nbsp`` every space of the time is a non-breaking ``&nbsp;``. Without it, a
space the author already made non-breaking stays so and any other becomes an ordinary space:
like the other rules, only ``--nbsp`` inserts non-breaking spaces, and nothing downgrades one.
"""

from __future__ import annotations

import re

NBSP_ENTITY = "&nbsp;"
# An ordinary, non-breaking or narrow non-breaking space, or the engine's entity.
_SPACE = r"(?:[ \t\u00a0\u202f]|&nbsp;)"

# A hyphen may only join 2 clock times (« 07:40-07:42 »): elsewhere it glues the digits to
# an identifier or a UTC offset (« UTC-08:00 »), like a plus or minus sign.
_CLOCK = re.compile(
    r"(?:(?<![\w.,:/+\-−±])|(?<=\d:\d\d-))(?<!\d )(?<!\d&nbsp;)"
    r"(\d{1,2}):(\d{2})(?::(\d{2}))?"
    r"(?![\w:/]|[.,]\d|-(?!\d{1,2}:\d\d(?![\w:/]|[.,]\d)))"
)

# The « h » notation is never in doubt, so a hyphen may precede it (« 8h-12h »), but not
# right after a letter other than that « h » (« UTC-8h »).
_H_NOTATION = re.compile(
    rf"""
    (?<![\w.,:/])(?<![^\W\dh_]-)
    (?P<hour>\d{{1,2}})
    (?:
        (?P<sep1>{_SPACE}?)h
        (?:
            (?P<sep2>{_SPACE}?)(?P<minute>\d{{2}})
            (?:
                (?P<sep3>{_SPACE}?)min
                (?:(?P<sep4>{_SPACE}?)(?P<second>\d{{1,2}})(?P<sep5>{_SPACE}?)s)?
            )?
        )?
      | H(?P<minute_upper>\d{{2}})
    )
    (?![\w/])
    """,
    re.VERBOSE,
)

# A word right before the digits that announces a ratio or a score, not a time.
_RATIO_WORD_BEFORE = re.compile(
    r"\b(?:formats?|ratios?|rapports?|proportions?|aspect|écrans?|résolution|scores?|versets?)"
    rf"{_SPACE}+(?:(?:de|en|du|d'|au){_SPACE}*)?$",
    re.IGNORECASE,
)
_LAST_WORD = re.compile(rf"(\S+){_SPACE}+$")
_OPENING_BRACKETS = "(["
# The clock time that comes before, in a list or a range: « 08:30, » in « 08:30, 09:26 ».
_PREVIOUS_CLOCK = re.compile(
    rf"\d{{1,2}}:\d{{2}}(?::\d{{2}})?(?:{_SPACE}*[,;–-]{_SPACE}*|{_SPACE}+(?:et|ou|à){_SPACE}+)$"
)


def _after_proper_noun(prefix: str) -> bool:
    """True when `prefix` ends with a capitalised word that does not start a sentence."""
    match = _LAST_WORD.search(prefix)
    if not match:
        return False
    word = match.group(1).lstrip(_OPENING_BRACKETS)
    if not word or not word[0].isupper():
        return False
    before = prefix[: match.start(1)].rstrip(" \t\u00a0")
    if before.endswith(NBSP_ENTITY):
        before = before[: -len(NBSP_ENTITY)].rstrip()
    return bool(before) and (before[-1].isalnum() or before[-1] == ",")


def _before_clock_list(prefix: str) -> str:
    """`prefix` without the clock times listed right before its end: a list shares the reading
    of its first item."""
    while match := _PREVIOUS_CLOCK.search(prefix):
        prefix = prefix[: match.start()]
    return prefix


def _separator(original: str | None, nbsp: bool) -> str:
    if nbsp:
        return NBSP_ENTITY
    if original and original not in (" ", "\t"):
        return original
    return " "


def _hours_minutes(hour: int, minute: str | None, nbsp: bool, seps=(None, None)) -> str:
    """« 13 h 20 », or « 8 h » when the minutes are zero or absent."""
    text = f"{hour}{_separator(seps[0], nbsp)}h"
    if minute is not None and minute != "00":
        text += f"{_separator(seps[1], nbsp)}{minute}"
    return text


def _with_units(hour: int, minute: str, seps, nbsp: bool, second: str | None = None) -> str:
    """« 12 h 21 min », « 12 h 21 min 46 s »: every part keeps its unit."""
    sep = [_separator(s, nbsp) for s in seps]
    text = f"{hour}{sep[0]}h{sep[1]}{minute}{sep[2]}min"
    if second is not None:
        text += f"{sep[3]}{second}{sep[4]}s"
    return text


def _rewrite_clock(match: re.Match[str], *, nbsp: bool) -> str:
    hour, minute, second = match.group(1), match.group(2), match.group(3)
    original = match.group(0)
    if int(hour) > 23 or int(minute) > 59 or (second is not None and int(second) > 59):
        return original
    if second == "00":
        return original
    prefix = _before_clock_list(match.string[: match.start()])
    if _RATIO_WORD_BEFORE.search(prefix) or _after_proper_noun(prefix):
        return original
    if second is None:
        return _hours_minutes(int(hour), minute, nbsp)
    return _with_units(int(hour), minute, (None,) * 5, nbsp, second)


def _rewrite_h_notation(match: re.Match[str], *, nbsp: bool) -> str:
    hour = match.group("hour")
    minute = match.group("minute") or match.group("minute_upper")
    second = match.group("second")
    if minute is None:
        # « 13h », « 48h »: a time or a duration, both written « 48 h »; a leading zero
        # (« 08h ») only belongs to a time of day, which drops it.
        shown = str(int(hour)) if hour.startswith("0") and len(hour) == 2 else hour
        return f"{shown}{_separator(match.group('sep1'), nbsp)}h"
    if int(hour) > 23 or int(minute) > 59 or (second is not None and int(second) > 59):
        return match.group(0)
    seps = tuple(match.group(f"sep{i}") for i in range(1, 6))
    if match.group("sep3") is not None:
        # The minutes carry « min »: keep it, and the « 00 » it needs (« 2h00min »).
        return _with_units(int(hour), minute, seps, nbsp, second)
    return _hours_minutes(int(hour), minute, nbsp, seps)


def format_times(text: str, *, nbsp: bool = False) -> str:
    """Rewrite the times of day of `text` as « 13 h 20 » (see the module docstring)."""
    text = _CLOCK.sub(lambda m: _rewrite_clock(m, nbsp=nbsp), text)
    return _H_NOTATION.sub(lambda m: _rewrite_h_notation(m, nbsp=nbsp), text)
