"""List what the formatter would change in an AsciiDoc file, without writing it.

Meant for a hook or a CI job: a check must never rewrite, since a page the tool gets wrong
would be silently damaged (seen on real documentation pages on 18/12/2026 and 20/12/2026).
"""

from __future__ import annotations

import difflib
from dataclasses import dataclass
from collections.abc import Mapping
from pathlib import Path

from french_typo.adapters.asciidoc.formatter import format_asciidoc_text
from french_typo.adapters.asciidoc.list_templates import is_navigation_file

NBSP = " "


@dataclass(frozen=True)
class Discrepancy:
    path: Path
    line: int
    before: str
    after: str

    def render(self) -> str:
        # A non-breaking space is invisible in a terminal: show it as '⍽'.
        before = self.before.replace(NBSP, "⍽")
        after = self.after.replace(NBSP, "⍽")
        return f"{self.path}:{self.line}\n  - {before}\n  + {after}"


def check_asciidoc_file(
    path: Path,
    *,
    add_nbsp: bool = False,
    punctuate_lists: bool = True,
    switches: Mapping[str, bool] | None = None,
) -> list[Discrepancy]:
    """Return one discrepancy per source line the formatter would change or remove."""
    original = path.read_text(encoding="utf-8")
    # A navigation file is a menu, not an enumeration: its lists are never punctuated.
    punctuate_lists = punctuate_lists and not is_navigation_file(path)
    formatted = format_asciidoc_text(
        original, add_nbsp=add_nbsp, punctuate_lists=punctuate_lists, switches=switches
    )
    old_lines = original.split("\n")
    new_lines = formatted.split("\n")

    discrepancies = []
    matcher = difflib.SequenceMatcher(a=old_lines, b=new_lines, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        if tag == "insert":
            # A line added by the formatter (blank line after an introductory sentence):
            # report it against the source line it follows.
            anchor = max(i1, 1)
            discrepancies.append(
                Discrepancy(path, anchor, old_lines[anchor - 1], "\n".join(new_lines[j1:j2]))
            )
            continue
        replacements = new_lines[j1:j2]
        for offset, before in enumerate(old_lines[i1:i2]):
            after = replacements[offset] if offset < len(replacements) else ""
            discrepancies.append(Discrepancy(path, i1 + offset + 1, before, after))
    return discrepancies
