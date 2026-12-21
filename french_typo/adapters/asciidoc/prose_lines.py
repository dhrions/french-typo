"""Find the prose lines of an AsciiDoc page, for the checks that only report.

Shared by the warnings of `--check` (English terms, dates in letters): they read the lines a
reader reads as prose and skip the same non-prose parts as the formatter, plus the entries of
a bibliography, which follow their bibliographic style.
"""

from __future__ import annotations

import re
from collections.abc import Iterator

from french_typo.adapters.asciidoc.formatter import (
    ATTRIBUTE_ENTRY,
    BLOCK_ATTRIBUTES,
    IGNORED_PREFIXES,
    VERBATIM_DELIMITERS,
)

# Headings whose list items are bibliographic entries.
_HEADING = re.compile(r"^(=+)\s+(.*)$")
_SOURCES_TITLE = re.compile(r"sources?|références?|bibliograph", re.IGNORECASE)
_LIST_ITEM = re.compile(r"^\s*(?:[*.-]+|\d+\.)\s+")
# `Name, X. (2019).` / `Name, X., & Other, Y. (2019a)`: an author-date bibliographic entry.
_BIBLIO_ENTRY = re.compile(r"[^\W\d_][\w'’-]+,\s+(?:[A-Z]\.[\s-]*)+.*\(\d{4}[a-z]?\)")

# Quotation spans on one line. A quotation spanning several lines is a known limitation:
# its inner lines are checked as prose.
QUOTATION = re.compile(r'«[^»]*»|“[^”]*”|"[^"]*"')
_QUOTE_FRAME = "   «»“”\""


def prose_lines(text: str) -> Iterator[tuple[int, str]]:
    """Yield (line number, line) for each prose line of `text`, bibliographies excluded."""
    open_delimiter = None
    sources_level = None  # heading level of the open "Sources" section, if any
    for number, line in enumerate(text.split("\n"), start=1):
        stripped = line.strip()
        if stripped in VERBATIM_DELIMITERS and open_delimiter in (None, stripped):
            open_delimiter = None if open_delimiter else stripped
            continue
        if (
            open_delimiter
            or not stripped
            or line.lstrip().startswith(IGNORED_PREFIXES)
            or BLOCK_ATTRIBUTES.match(stripped)
            or ATTRIBUTE_ENTRY.match(line)
        ):
            continue
        heading = _HEADING.match(line)
        if heading:
            level = len(heading.group(1))
            if sources_level is not None and level <= sources_level:
                sources_level = None
            if _SOURCES_TITLE.search(heading.group(2)):
                sources_level = level
        if sources_level is not None and _LIST_ITEM.match(line):
            continue
        if _BIBLIO_ENTRY.search(line):
            continue
        yield number, line


def inside_quotation(text: str, match: re.Match[str], *, bare_counts: bool = False) -> bool:
    """True when `match` sits in a quotation of `text` that holds more than the match itself.

    A quotation or the title of a source keeps its own wording; quotes enclosing exactly the
    match only mark it, and the rule still governs it, unless `bare_counts` is True (a date
    quoted alone is an example being shown, not a date being read).
    """
    for quote in QUOTATION.finditer(text):
        start, end = quote.span()
        if start <= match.start() and match.end() <= end:
            if bare_counts:
                return True
            if text[start:end].strip(_QUOTE_FRAME) != match.group(0).strip(_QUOTE_FRAME):
                return True
    return False
