"""Apply the core rules to one line of AsciiDoc prose."""

from __future__ import annotations

import re
from typing import Mapping, Optional

from french_typo.core.formatter import format_text
from french_typo.adapters.asciidoc.protected import mask_protected, restore_protected

# The core engine writes superscripts as HTML, which Asciidoctor displays verbatim:
# AsciiDoc has its own syntax (`1^er^`).
HTML_SUP = re.compile(r'<sup>(.*?)</sup>')
LEADING_SPACES = re.compile(r'^[ \t]*')
# The core engine spells a non-breaking space '&nbsp;' (its lookarounds rely on it);
# AsciiDoc source carries the character itself, readable and rendered as is.
NBSP = "\u00a0"
NBSP_ENTITY = "&nbsp;"


def format_prose(
    line: str,
    *,
    add_nbsp: bool,
    superscripts: bool = True,
    times_and_dates: bool = True,
    switches: Optional[Mapping[str, bool]] = None,
) -> str:
    """Apply the core rules to a line, leaving formulas, URLs, macro targets and code alone.

    The leading indentation is kept: it carries the continuation of a list item, or a
    literal paragraph. `switches` are `format_text` keywords (`quotes_enabled=False`...);
    a rule this function already turns off for the line stays off. `times_and_dates=False`
    leaves times and dates as written (an attribute value carries them as data).
    """
    switches = dict(switches or {})
    # Pop before combining: a short-circuited `and` would leave the key in `switches` and
    # pass it twice to `format_text` (`--disable times` crashed on an attribute entry).
    superscripts = switches.pop("format_sup_numbers_enabled", True) and superscripts
    times = switches.pop("format_times_enabled", True) and times_and_dates
    dates = switches.pop("format_dates_enabled", True) and times_and_dates
    indent = LEADING_SPACES.match(line).group(0)
    masked, spans = mask_protected(line[len(indent):])
    # The conversion happens after masking, so inline code such as `&nbsp;` is never touched.
    masked = masked.replace(NBSP, NBSP_ENTITY)
    formatted = format_text(
        masked,
        add_nbsp_enabled=add_nbsp,
        format_sup_numbers_enabled=superscripts,
        keep_existing_nbsp=True,
        format_times_enabled=times,
        format_dates_enabled=dates,
        **switches,
    )
    formatted = HTML_SUP.sub(r'^\1^', formatted)
    formatted = formatted.replace(NBSP_ENTITY, NBSP)
    return indent + restore_protected(formatted, spans)
