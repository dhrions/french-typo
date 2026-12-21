"""Report English terms written in roman (writing-style rule TYP-14), never rewrite them.

TYP-14: an English term is written in italics, except an acronym, a proper noun, a word that
entered French usage ("thread") and a text that cannot carry italics. Telling those four cases
apart takes judgement, so this module only *reports*, from a short list of terms the tool
carries, and the formatter is never involved.

Inclusion criterion for `ENGLISH_TERMS`: a term a French reader still perceives as English
(no French dictionary entry, a French equivalent is usually available) and that shows up in
French technical prose. A word in common usage (workflow, thread, bug, email, web, blog,
cloud, ...) is left out on purpose: a false alarm costs more than a miss, and a list full of
usage words would make the check useless. When in doubt, leave the term out.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from french_typo.adapters.asciidoc.formatter import (
    ATTRIBUTE_ENTRY,
    BLOCK_ATTRIBUTES,
    IGNORED_PREFIXES,
    VERBATIM_DELIMITERS,
)
from french_typo.adapters.asciidoc.protected import mask_protected

RULE_ID = "TYP-14"

ENGLISH_TERMS = (
    "Augmentation System",
    "knowledge base",
    "bootstrapping",
    "best practice",
    "lessons learned",
    "state of the art",
    "proof of concept",
    "rule of thumb",
    "trade-off",
    "tradeoff",
    "single source of truth",
    "vendor lock-in",
    "feedback loop",
    "pain point",
    "use case",
    "building block",
    "bottom-up",
    "top-down",
    "stakeholder",
    "mindset",
    "know-how",
    "side effect",
    "boilerplate",
    "open-ended",
    "hands-on",
)

# Italic spans: `_x_`, `__x__`, `*_x_*` (constrained and unconstrained, bold-italic included).
_ITALIC = re.compile(r"(?<![\w_])_[^_\n]+_(?![\w_])|__[^\n]+?__")
_MASK = ""


def _term_pattern(term: str) -> str:
    words = re.split(r"[ -]", term)
    separator = r"[  -]"
    return separator.join(re.escape(word) for word in words)


# Whole words, case-insensitive, optional plural 's', longest term first.
_TERMS_PATTERN = re.compile(
    r"(?<![\w-])(?:"
    + "|".join(_term_pattern(t) for t in sorted(ENGLISH_TERMS, key=len, reverse=True))
    + r")s?(?![\w-])",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class RomanTerm:
    path: Path
    line: int
    term: str

    def render(self) -> str:
        return (
            f"{self.path}:{self.line}\n"
            f"  ! {RULE_ID} : « {self.term} » écrit en romain, à mettre en italique "
            "(sauf acronyme, nom propre ou mot d'usage)"
        )


def find_roman_terms(line: str) -> list[str]:
    """English terms of the list found in roman in one prose line."""
    masked, _ = mask_protected(line)
    masked = _ITALIC.sub(lambda m: _MASK * len(m.group(0)), masked)
    return [m.group(0) for m in _TERMS_PATTERN.finditer(masked)]


def check_english_terms(path: Path) -> list[RomanTerm]:
    """Report the listed English terms written in roman, skipping non-prose lines."""
    findings = []
    open_delimiter = None
    for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), start=1):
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
        findings.extend(RomanTerm(path, number, term) for term in find_roman_terms(line))
    return findings
