"""Rewrites seen while checking real documentation pages (10/12/2026 to 20/12/2026)."""

from french_typo.adapters.asciidoc.formatter import format_asciidoc_file

NBSP = " "


def _format(tmp_path, content, **options):
    path = tmp_path / "page.adoc"
    path.write_text(content, encoding="utf-8")
    format_asciidoc_file(path, **options)
    return path.read_text(encoding="utf-8")


def test_inline_code_entity_is_untouched(tmp_path):
    line = "Écrire `&nbsp;` dans le code.\n"
    assert _format(tmp_path, line) == line
    assert "`&nbsp;`" in _format(tmp_path, line, add_nbsp=True)


def test_literal_passthrough_is_untouched(tmp_path):
    line = "Les fautes +KM+, +1er+ et +n°+ sont citées.\n"
    assert _format(tmp_path, line, add_nbsp=True) == line


def test_plus_signs_in_prose_are_not_a_passthrough(tmp_path):
    # "1 + 1 + 1": spaces around the signs, no literal passthrough.
    assert "1er" not in _format(tmp_path, "Le 1er calcul : 1 + 1 + 1.\n")


def test_commit_hash_gets_no_ordinal_superscript(tmp_path):
    line = "Fait au commit 77ba37d puis eedf23d.\n"
    assert _format(tmp_path, line) == line


def test_isolated_ordinal_still_gets_superscript(tmp_path):
    assert "1^er^" in _format(tmp_path, "Le 1er janvier.\n")


def test_existing_nbsp_kept_without_nbsp_option(tmp_path):
    line = f"Pourquoi{NBSP}? Voici{NBSP}: un{NBSP}; deux{NBSP}!\n"
    assert _format(tmp_path, line) == line


def test_correct_nbsp_kept_with_nbsp_option(tmp_path):
    line = (
        f"1{NBSP}000{NBSP}000, 800{NBSP}px, Louis{NBSP}XIV, chapitre{NBSP}III, "
        f"1^er^{NBSP}janvier, n^o^{NBSP}4, XX^e^{NBSP}siècle.\n"
    )
    assert _format(tmp_path, line, add_nbsp=True) == line


def test_space_next_to_existing_nbsp_is_absorbed(tmp_path):
    assert _format(tmp_path, f"Voici {NBSP}: la suite.\n") == f"Voici{NBSP}: la suite.\n"


def test_list_punctuation_after_existing_nbsp(tmp_path):
    content = f"* un{NBSP};\n* deux\n"
    assert _format(tmp_path, content, add_nbsp=True) == f"* un{NBSP};\n* deux.\n"


def test_block_attribute_line_is_untouched(tmp_path):
    content = '[cols="1h,2,2"]\n|===\n|a |b |c\n|===\n'
    assert _format(tmp_path, content, add_nbsp=True) == content


def test_attribute_value_gets_no_superscript(tmp_path):
    result = _format(tmp_path, ":description: la 2e personne : la suite\n", add_nbsp=True)
    assert result == f":description: la 2e personne{NBSP}: la suite\n"


def test_rule_identifier_is_not_a_unit(tmp_path):
    line = "Soit 61 L‑16 et 56 L-4.\n"
    assert _format(tmp_path, line, add_nbsp=True) == line
    assert f"5{NBSP}L" in _format(tmp_path, "Verser 5 L d’eau.\n", add_nbsp=True)


def test_template_markers_are_not_quotes(tmp_path):
    line = "Le **‹concept›** ‹verbe›.\n"
    assert _format(tmp_path, line, add_nbsp=True) == line
    assert f"‹{NBSP}cité{NBSP}›" in _format(tmp_path, "Il dit ‹ cité › ici.\n", add_nbsp=True)


def test_multiline_item_keeps_indent_without_punctuation(tmp_path):
    content = "* Un item (MAC\n  suite de l’item\n* Autre\n"
    assert _format(tmp_path, content, punctuate_lists=False) == content


def test_multiline_item_is_punctuated_on_its_last_line(tmp_path):
    content = "* Un item (MAC\n  suite de l’item\n* Autre\n  fin\n"
    assert _format(tmp_path, content) == "* Un item (MAC\n  suite de l’item ;\n* Autre\n  fin.\n"
