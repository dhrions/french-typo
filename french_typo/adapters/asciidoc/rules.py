import re

BULLET_LINE = re.compile(r'^\*\s+.*')


def punctuate_bullet_line(
    line: str,
    *,
    is_last: bool,
    add_nbsp: bool = False,
    sentence: bool = False,
) -> str:
    """
    Ajoute la ponctuation correcte à une ligne de liste AsciiDoc :
    - ' ;' (ou '&nbsp;;' si add_nbsp) si ce n'est PAS le dernier item
    - '.' si c'est le dernier item

    La ponctuation existante est normalisée si nécessaire.
    """
    if not BULLET_LINE.match(line):
        return line

    return punctuate_item_end(line, is_last=is_last, add_nbsp=add_nbsp, sentence=sentence)


def punctuate_item_end(
    line: str,
    *,
    is_last: bool,
    add_nbsp: bool = False,
    sentence: bool = False,
) -> str:
    """Ponctue la dernière ligne d'un item, qu'elle soit la ligne de puce ou une ligne
    de continuation (item écrit sur plusieurs lignes)."""
    # An item that already ends with a colon (it introduces a sub-list), a question or an
    # exclamation mark keeps its punctuation: appending '.' or ';' gave 'cadre :.' and
    # 'possibilité ?.' (notes-videos, 2026-11-01).
    if re.search(r'[:?!…](?:[ \t]|&nbsp;)*$', line):
        return line
    # A question may carry a gloss in parentheses after its mark, "... ? (libre)": it
    # still ends as a question (`QUESTION_GLOSS` in the list checker this detection mirrors).
    if re.search(r'\?(?:\s|&nbsp;)*\([^()]*\)(?:[ \t]|&nbsp;)*$', line):
        return line
    # A quoted sentence closes the item with its own mark, "... sub-techniques. »": adding
    # '.' or ';' after the quote gave '. ».' (seen on a real page, 21/12/2026).
    if re.search(r'[.?!…](?:[ \t\u00a0]|&nbsp;)*[»”"](?:[ \t]|&nbsp;)*$', line):
        return line

    # A complete sentence ends with '.', even before the last item: `sentence`
    # says the item does not open on a lowercase letter. Its existing period is kept; a
    # lowercase fragment ending with '.' still gets ';'. Each item is judged on its own, as the style rule
    # and the list checker it mirrors judge it.
    if sentence and not is_last and re.search(r'[^.]\.[ \t]*$', line):
        return line.rstrip(" \t")

    # Supprimer toute ponctuation finale existante. Cette fonction tourne
    # après add_nbsp() : une espace déjà normalisée en '&nbsp;' doit être
    # reconnue au même titre qu'une espace normale, sinon elle survit au
    # nettoyage et se retrouve dupliquée par la ponctuation rajoutée plus bas
    # (ex: 'mot&nbsp;;' -> nettoyage incomplet -> 'mot&nbsp; ;').
    space_or_nbsp = r'(?:[ \t\u00a0]|&nbsp;)'
    line = re.sub(rf'{space_or_nbsp}*[.;]{space_or_nbsp}*$', '', line)

    if is_last:
        return line + "."
    return line + ("&nbsp;;" if add_nbsp else " ;")
