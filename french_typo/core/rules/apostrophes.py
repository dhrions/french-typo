"""Typographic apostrophe: a straight `'` between two letters becomes `’`.

Used by the Anki adapter only. Anki displays the HTML of a note as is, whereas
Asciidoctor converts the straight apostrophe at rendering time, so the AsciiDoc
adapter leaves it alone (the switch is off by default in `format_text`).

What is converted: `l'amorce`, `aujourd'hui`, `qu'à`, `L'Été` (Unicode letters,
accented included). The apostrophe may be separated from its letters by cloze
markers or HTML tags (`l'{{c1::amorce}}`, `{{c1::l'}}amorce`, `l'<b>amorce</b>`),
which are note text around the word.

What is left alone:
- quotes used as quotation marks (`'mot'`: a space, a tag-less start of text or
  a punctuation mark stands on one side, not a letter);
- the HTML entity `&#39;` (it is not a straight apostrophe in the text);
- the content of `<code>` and `<pre>`;
- the attributes of HTML tags, masked by the engine before any rule runs.
"""

import re

_LETTER = r"[^\W\d_]"
# What may sit between the apostrophe and a letter without being text:
# cloze delimiters and HTML tags.
_MARKER = r"(?:\}\}|\{\{c\d+::|<[^<>]*>)"

_APOSTROPHE_PATTERN = re.compile(
    rf"(?<={_LETTER})({_MARKER}*)'(?={_MARKER}*{_LETTER})"
)
_CODE_PATTERN = re.compile(
    r"(<(?:code|pre)\b[^>]*>.*?</(?:code|pre)\s*>)", re.DOTALL | re.IGNORECASE
)

TYPOGRAPHIC_APOSTROPHE = "’"


def _convert(text: str) -> str:
    return _APOSTROPHE_PATTERN.sub(
        lambda m: m.group(1) + TYPOGRAPHIC_APOSTROPHE, text
    )


def format_apostrophes(text: str) -> str:
    """Replace a straight apostrophe between two letters with `’`."""
    parts = _CODE_PATTERN.split(text)
    # split with 1 group: [text, code, text, code, ..., text]
    for i in range(0, len(parts), 2):
        parts[i] = _convert(parts[i])
    return "".join(parts)
