"""Report English terms written in roman (a style rule), never rewrite them.

Rule: an English term is written in italics, except an acronym, a proper noun, a word that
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

RULE_ID = "english-term"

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


# Quotation spans on one line. A quotation spanning several lines is a known limitation:
# its inner lines are checked as prose.
_QUOTE = re.compile(r'«[^»]*»|“[^”]*”|"[^"]*"')
_QUOTE_FRAME = "   «»“”\""
# Headings whose list items are bibliographic entries.
_HEADING = re.compile(r"^(=+)\s+(.*)$")
_SOURCES_TITLE = re.compile(r"sources?|références?|bibliograph", re.IGNORECASE)
_LIST_ITEM = re.compile(r"^\s*(?:[*.-]+|\d+\.)\s+")
# `Name, X. (2019).` / `Name, X., & Other, Y. (2019a)`: an author-date bibliographic entry.
_BIBLIO_ENTRY = re.compile(r"[^\W\d_][\w'’-]+,\s+(?:[A-Z]\.[\s-]*)+.*\(\d{4}[a-z]?\)")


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
    quotes = [m.span() for m in _QUOTE.finditer(masked)]
    return [
        m.group(0)
        for m in _TERMS_PATTERN.finditer(masked)
        if not _inside_quotation(masked, m, quotes)
    ]


def _inside_quotation(text: str, match: re.Match[str], quotes: list[tuple[int, int]]) -> bool:
    """True when the match sits in a quotation that holds more than the term itself.

    A quotation or the title of a source follows the rule on translated quotations or its bibliographic style; quotes
    enclosing exactly the term are an isolated term, which the English-term rule still governs.
    """
    for start, end in quotes:
        if start <= match.start() and match.end() <= end:
            if text[start:end].strip(_QUOTE_FRAME) != match.group(0).strip(_QUOTE_FRAME):
                return True
    return False


def check_english_terms(path: Path) -> list[RomanTerm]:
    """Report the listed English terms written in roman, skipping non-prose lines."""
    findings = []
    open_delimiter = None
    sources_level = None  # heading level of the open "Sources" section, if any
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
        findings.extend(RomanTerm(path, number, term) for term in find_roman_terms(line))
    return findings
