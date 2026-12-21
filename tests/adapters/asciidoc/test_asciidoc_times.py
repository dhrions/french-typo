"""TYP-16 in AsciiDoc: times rewritten in prose, never in code, blocks or link targets."""

from click.testing import CliRunner

from french_typo.adapters.asciidoc.check import check_asciidoc_file
from french_typo.adapters.asciidoc.formatter import format_asciidoc_text
from french_typo.cli import fix

NBSP = " "


def _format(text, **options):
    return format_asciidoc_text(text, punctuate_lists=False, **options)


def test_prose_time_rewritten_with_nbsp_characters():
    assert _format("Coupure à 08:47.\n", add_nbsp=True) == f"Coupure à 8{NBSP}h{NBSP}47.\n"


def test_prose_time_rewritten_with_ordinary_spaces_without_nbsp():
    assert _format("Coupure à 08:47.\n") == "Coupure à 8 h 47.\n"


def test_inline_code_untouched():
    line = "Le journal dit `08:47:12 link down` à 08:47.\n"
    assert _format(line) == "Le journal dit `08:47:12 link down` à 8 h 47.\n"


def test_literal_passthrough_untouched():
    assert _format("Voir +13:20+.\n") == "Voir +13:20+.\n"


def test_listing_and_literal_blocks_untouched():
    text = "----\nà 13:20 et 08h00\n----\n....\n12:21:46\n....\n"
    assert _format(text, add_nbsp=True) == text


def test_comment_untouched():
    assert _format("// à 13:20\n") == "// à 13:20\n"


def test_urls_and_macro_targets_untouched():
    text = "https://x.fr/a?t=13:20 et link:https://x.fr/13:20[à 13:20] et xref:p.adoc#t13:20[]\n"
    expected = (
        "https://x.fr/a?t=13:20 et link:https://x.fr/13:20[à 13 h 20] et xref:p.adoc#t13:20[]\n"
    )
    assert _format(text) == expected


def test_cross_reference_untouched():
    assert _format("Voir <<t13:20>>.\n") == "Voir <<t13:20>>.\n"


def test_attribute_entries_untouched():
    text = ":revdate: 2026-12-11 13:20\n:description: Le relevé de 13:20.\n:toc:\n"
    assert _format(text, add_nbsp=True) == text


def test_block_attributes_untouched():
    text = '[cols="1h,2"]\n'
    assert _format(text, add_nbsp=True) == text


def test_list_items_and_table_cells():
    text = "* reprise à 13:20\n|13:20 |08h00\n"
    assert _format(text) == "* reprise à 13 h 20\n|13 h 20 |8 h\n"


def test_list_item_punctuation_still_applies():
    text = "Relevés :\n\n* à 13:20\n* à 14:05\n"
    assert format_asciidoc_text(text) == "Relevés :\n\n* à 13 h 20 ;\n* à 14 h 05.\n"


def test_check_reports_time(tmp_path):
    page = tmp_path / "page.adoc"
    page.write_text("Coupure à 08:47.\n\nLe journal dit `08:47:12`.\n", encoding="utf-8")

    discrepancies = check_asciidoc_file(page, add_nbsp=True)

    assert [(d.line, d.after) for d in discrepancies] == [
        (1, f"Coupure à 8{NBSP}h{NBSP}47.")
    ]
    result = CliRunner().invoke(fix, ["--check", "--nbsp", str(page)])
    assert result.exit_code == 1
    assert "+ Coupure à 8⍽h⍽47." in result.output
    assert page.read_text(encoding="utf-8") == "Coupure à 08:47.\n\nLe journal dit `08:47:12`.\n"
