from pathlib import Path
import re
from typing import Mapping, Optional

from french_typo.core.formatter import format_text
from french_typo.adapters.asciidoc.protected import mask_protected, restore_protected
from french_typo.adapters.asciidoc.rules import punctuate_bullet_line, punctuate_item_end
from french_typo.adapters.asciidoc.list_templates import (
    is_navigation_file,
    is_sentence_item,
    spared_item_lines,
)

IGNORED_PREFIXES = ("//",)
BULLET_START = re.compile(r'^\*\s+')
INTRO_LINE = re.compile(r'.+:\s*$')
# Delimiters of blocks whose content is not prose: listing, literal, passthrough
# (a `[stem]` formula lives in a `++++` block).
VERBATIM_DELIMITERS = ("----", "....", "++++")
# The core engine writes superscripts as HTML, which Asciidoctor displays verbatim:
# AsciiDoc has its own syntax (`1^er^`).
HTML_SUP = re.compile(r'<sup>(.*?)</sup>')
# A line that is only block attributes (`[cols="1h,2,2"]`, `[[anchor]]`) is read by
# Asciidoctor, not by a reader: `1h` is a column spec, not an hour.
BLOCK_ATTRIBUTES = re.compile(r'^\[[^\]]*\]\]?\s*$')
# An attribute entry: its value goes verbatim into the HTML (`<meta>` for
# `:description:`), where `2^e^` would show its carets. Times are left alone there too: a
# value such as `:revdate: 2026-12-11 13:20` is data.
ATTRIBUTE_ENTRY = re.compile(r'^(:[\w-]+:)(.*)$')
LEADING_SPACES = re.compile(r'^[ \t]*')
# The core engine spells a non-breaking space '&nbsp;' (its lookarounds rely on it);
# AsciiDoc source carries the character itself, readable and rendered as is.
NBSP = "\u00a0"
NBSP_ENTITY = "&nbsp;"


def _format_prose(
    line: str,
    *,
    add_nbsp: bool,
    superscripts: bool = True,
    times: bool = True,
    switches: Optional[Mapping[str, bool]] = None,
) -> str:
    """Apply the core rules to a line, leaving formulas, URLs, macro targets and code alone.

    The leading indentation is kept: it carries the continuation of a list item, or a
    literal paragraph. `switches` are `format_text` keywords (`quotes_enabled=False`...);
    a rule this function already turns off for the line stays off.
    """
    switches = dict(switches or {})
    superscripts = superscripts and switches.pop("format_sup_numbers_enabled", True)
    times = times and switches.pop("format_times_enabled", True)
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
        **switches,
    )
    formatted = HTML_SUP.sub(r'^\1^', formatted)
    formatted = formatted.replace(NBSP_ENTITY, NBSP)
    return indent + restore_protected(formatted, spans)


# A nested item ("** x", "- x", ". x") or the delimiter of an example, sidebar, quote or
# open block, or of a table, ends the text of the item above it: punctuating it as that
# item's last line gave "====." and replaced the period of a nested item.
ITEM_BOUNDARY = re.compile(r'^(?:(?:\*+|-|\.+)\s|(?:={4,}|\*{4,}|_{4,}|--|[|,:!]={3,})$)')


def _item_end(lines: list, start: int) -> int:
    """Index of the last line of the list item that starts at `start`: continuation
    lines run until a blank line, the next item, a block delimiter or a `+` join."""
    end = start
    while end + 1 < len(lines):
        following = lines[end + 1].strip()
        if (
            following in ("", "+")
            or following in VERBATIM_DELIMITERS
            or ITEM_BOUNDARY.match(following)
        ):
            break
        end += 1
    return end


def _format_lines(
    lines: list,
    *,
    add_nbsp: bool,
    punctuate_lists: bool = True,
    switches: Optional[Mapping[str, bool]] = None,
) -> list:
    """
    Applique aux lignes d'un document AsciiDoc :
    - les règles typographiques générales (core)
    - les règles spécifiques AsciiDoc :
      - ignore les blocs littéraux (----)
      - ignore les commentaires //
      - ponctue correctement les listes :
        * ';' pour les items intermédiaires
        * '.' pour le dernier item
      - insère une ligne vide après une phrase introductive
        se terminant par ':' avant une liste
    """
    result = []
    in_literal_block = False
    open_delimiter = None
    # Line index -> is_last, for the last line of an item written over several lines.
    pending_item_ends = {}
    # Lists with a fixed template (LIS-21) or inside a table keep their items as written.
    template_items = spared_item_lines(lines) if punctuate_lists else frozenset()

    for i, line in enumerate(lines):
        # Ligne vide → conservée telle quelle
        if line == "":
            result.append(line)
            continue

        # Détection des blocs littéraux (listing, littéral, passthrough)
        stripped = line.strip()
        if stripped in VERBATIM_DELIMITERS and open_delimiter in (None, stripped):
            in_literal_block = not in_literal_block
            open_delimiter = stripped if in_literal_block else None
            result.append(line)
            continue

        # Ignorer blocs littéraux et commentaires
        if in_literal_block or line.lstrip().startswith(IGNORED_PREFIXES):
            result.append(line)
            continue

        if BLOCK_ATTRIBUTES.match(stripped):
            result.append(line)
            continue

        attribute = ATTRIBUTE_ENTRY.match(line)
        if attribute:
            name, value = attribute.groups()
            result.append(name + _format_prose(
                value, add_nbsp=add_nbsp, superscripts=False, times=False, switches=switches
            )
                          if value.strip() else line)
            continue

        next_line = lines[i + 1] if i + 1 < len(lines) else ""

        # 🔹 Règle : ligne introductive avant une liste
        if INTRO_LINE.match(line) and BULLET_START.match(next_line):
            formatted = _format_prose(line, add_nbsp=add_nbsp, switches=switches)
            result.append(formatted)
            result.append("")
            continue

        # 1. Typographie générale
        formatted = _format_prose(line, add_nbsp=add_nbsp, switches=switches)

        # 2. Règles spécifiques aux listes AsciiDoc
        if punctuate_lists and BULLET_START.match(formatted) and i not in template_items:
            end = _item_end(lines, i)
            after_item = lines[end + 1] if end + 1 < len(lines) else ""
            is_last = not BULLET_START.match(after_item.lstrip())
            # A complete sentence keeps its period before the last item (LIS-16).
            sentence = is_sentence_item(line)
            if end == i:
                formatted = punctuate_bullet_line(
                    formatted, is_last=is_last, add_nbsp=add_nbsp, sentence=sentence
                )
            else:
                pending_item_ends[end] = (is_last, sentence)
        elif punctuate_lists and i in pending_item_ends:
            is_last, sentence = pending_item_ends.pop(i)
            formatted = punctuate_item_end(
                formatted, is_last=is_last, add_nbsp=add_nbsp, sentence=sentence
            )
        if formatted.endswith(NBSP_ENTITY + ";"):
            formatted = formatted[: -len(NBSP_ENTITY) - 1] + NBSP + ";"

        result.append(formatted)

    return result


def format_asciidoc_text(
    text: str,
    *,
    add_nbsp: bool = False,
    punctuate_lists: bool = True,
    switches: Optional[Mapping[str, bool]] = None,
) -> str:
    """
    Formate le texte d'un document AsciiDoc (cf. _format_lines pour les règles
    appliquées). Préserve STRICTEMENT les lignes vides et la présence ou non
    du newline final. `switches` : mots-clés de `format_text` à passer tels quels
    (`quotes_enabled=False`...), cf. `switches.py`.
    """
    # 🔒 Conserver l'information "newline final"
    has_trailing_newline = text.endswith("\n")

    result = _format_lines(
        text.split("\n"),
        add_nbsp=add_nbsp,
        punctuate_lists=punctuate_lists,
        switches=switches,
    )

    output = "\n".join(result)

    # 🔒 Restaurer exactement le newline final
    if has_trailing_newline and not output.endswith("\n"):
        output += "\n"
    if not has_trailing_newline and output.endswith("\n"):
        output = output.rstrip("\n")

    return output


def format_asciidoc_file(
    path: Path,
    *,
    add_nbsp: bool = False,
    punctuate_lists: bool = True,
    switches: Optional[Mapping[str, bool]] = None,
) -> None:
    """Formate un fichier AsciiDoc en place (cf. format_asciidoc_text)."""
    original_text = path.read_text(encoding="utf-8")
    output = format_asciidoc_text(
        original_text,
        add_nbsp=add_nbsp,
        # A navigation file is a menu, not an enumeration.
        punctuate_lists=punctuate_lists and not is_navigation_file(path),
        switches=switches,
    )
    path.write_text(output, encoding="utf-8")
