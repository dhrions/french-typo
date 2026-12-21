"""Tell which lists of an AsciiDoc page the formatter must leave unpunctuated.

writing-style's rule LIS-21: a list with a fixed template, repeated identically from one
entry to the next, follows its template, not the enumeration rules; its items do without
the ' ;' / '.' of LIS-16. The detection mirrors writing-style's `scripts/check_lists.py`
(`TEMPLATE_SECTION`, `DATED_ENTRY`, `labels()`), so both tools agree on what a template
is. A list is a template when:

* it sits under a "Renvois", "Points ouverts" or "Sources" heading (a "Sources" entry
  follows its bibliographic style: APA puts no period after a DOI);
* it sits under a dated heading, "=== 14/12/2026 : ..." or "== 2026-12-14 · ...", the
  entries of a journal; unlike check_lists.py, in any file, not only journal.adoc and
  decisions.adoc (the `corpus` repo keeps journals elsewhere);
* all its top-level items open on a bold label and the same tuple of labels opens at
  least 2 lists of the page, the fields of a card (unlike check_lists.py, which only spares
  them the lead-in, they are spared the punctuation too).

Both headings conditions hold for any ancestor heading, subsections included, where
check_lists.py looks at the nearest heading and the enclosing "==" section only: a
rewriting tool errs on the side of leaving a line alone.

A navigation file (Antora's `nav.adoc`) is a menu, not an enumeration: none of its lists
is punctuated.

Separately, LIS-16: an item that is a complete sentence ends with '.'; see
`is_sentence_item`.
"""

from __future__ import annotations

import re
from pathlib import Path

NBSP = " "
NAVIGATION_FILE = "nav.adoc"
ITEM = re.compile(r"^(\*+|\.+|-) (.*)$")
HEADING = re.compile(r"^(=+)\s+\S")
DATED_ENTRY = re.compile(r"^==+ (\d\d/\d\d/\d{4} :|\d{4}-\d\d-\d\d ·) ")
TEMPLATE_SECTION = re.compile(r"(?:^|\s)(Renvois|Points ouverts|Sources)\s*$")
BOLD_LABEL = re.compile(r"^\*\*([^*]+)\*\*")
RULE_ID = re.compile(r"^\[\[[a-z]{3}-\d+\]\](\*\*)?[A-Z]{3}‑\d+ · ")
CHECKBOX = re.compile(r"^[☑☐] ")
# check_lists.py skips the content of these blocks; so do the verbatim ones here, the
# formatter never touches them. Example blocks and tables are prose the formatter edits.
VERBATIM_DELIMITERS = ("----", "....", "++++")
LIST_BREAKERS = ("----", "....", "====", "|===", "++++")
# What may open an item before its first word: an anchor, then anything that is not a
# letter or digit (checkbox, status emoji such as ❌, bold, italic, monospace, quotes).
ITEM_OPENING = re.compile(r"^(?:\[\[[^\]]*\]\]|[^\w]|_)+")


def is_navigation_file(path: Path) -> bool:
    """True for an Antora navigation file, whose lists are menus."""
    return path.name == NAVIGATION_FILE


def strip_item_text(text: str) -> str:
    """Text of an item without rule id, checkbox or non-breaking spaces (check_lists.py)."""
    text = RULE_ID.sub("", text.replace(NBSP, " "))
    return CHECKBOX.sub("", text).strip()


def is_sentence_item(bullet_line: str) -> bool:
    """True when the item opens on an uppercase letter, the mark of a complete sentence
    (LIS-16), once its marker, anchors, checkbox, emoji, markup and quotes are skipped.
    No verb is looked for: a capital is the only sign, as in check_lists.py."""
    match = ITEM.match(bullet_line.strip())
    if not match:
        return False
    first = ITEM_OPENING.sub("", match.group(2))[:1]
    return first.isupper()


def _labels(items: list) -> tuple | None:
    """The bold labels that open every top-level item, or None if one has none."""
    found = [BOLD_LABEL.match(strip_item_text(text)) for depth, text in items if depth == 1]
    if len(found) < 2 or not all(found):
        return None
    return tuple(match.group(1) for match in found)


def _is_template_heading(headings: list) -> bool:
    titles = [title.replace(NBSP, " ") for _, title in headings]
    return any(DATED_ENTRY.match(t) or TEMPLATE_SECTION.search(t) for t in titles)


def _lists(lines: list):
    """Yield (item_line_indices, items, under_template_heading) for each list of the page;
    items are (depth, text), grouped as check_lists.py groups them."""
    headings = []  # stack of (level, title)
    verbatim = None
    i = 0
    while i < len(lines):
        line = lines[i]
        if line in VERBATIM_DELIMITERS and verbatim in (None, line):
            verbatim = None if verbatim else line
            i += 1
            continue
        if verbatim or line.startswith("//"):
            i += 1
            continue
        heading = HEADING.match(line)
        if heading:
            level = len(heading.group(1))
            while headings and headings[-1][0] >= level:
                headings.pop()
            headings.append((level, line))
        if ITEM.match(line):
            indices, items = [], []
            while i < len(lines) and lines[i] not in LIST_BREAKERS:
                if not lines[i]:
                    # A blank line then "+" attaches the next block to an ancestor item.
                    if lines[i + 1 : i + 2] != ["+"]:
                        break
                    i += 2
                    continue
                match = ITEM.match(lines[i])
                if match:
                    indices.append(i)
                    items.append([len(match.group(1)), match.group(2)])
                elif items:
                    items[-1][1] += " " + lines[i]
                i += 1
            yield indices, items, _is_template_heading(headings)
            continue
        i += 1


def template_item_lines(lines: list) -> frozenset:
    """Indices of the item lines that belong to a list with a fixed template (LIS-21)."""
    found = list(_lists(lines))
    counts = {}
    for _, items, _ in found:
        signature = _labels(items)
        if signature:
            counts[signature] = counts.get(signature, 0) + 1
    spared = set()
    for indices, items, under_template_heading in found:
        if under_template_heading or counts.get(_labels(items), 0) >= 2:
            spared.update(indices)
    return frozenset(spared)
