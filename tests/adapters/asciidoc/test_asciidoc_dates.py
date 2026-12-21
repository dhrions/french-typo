"""Dates in AsciiDoc: ISO dates rewritten in prose, dates in letters only reported."""

from click.testing import CliRunner

from french_typo.adapters.asciidoc.check import check_asciidoc_file
from french_typo.adapters.asciidoc.date_letters import (
    check_dates_in_letters,
    find_dates_in_letters,
)
from french_typo.adapters.asciidoc.formatter import format_asciidoc_text
from french_typo.cli import fix

NBSP = " "


def _format(text, **options):
    return format_asciidoc_text(text, punctuate_lists=False, **options)


# ISO dates: rewritten in prose.


def test_prose_date_rewritten():
    assert _format("Relu le 2026-12-21.\n") == "Relu le 21/12/2026.\n"


def test_heading_list_item_and_table_cell():
    text = "== Bilan du 2026-12-21\n* fait le 2026-12-20\n|2026-12-19 |ok\n"
    expected = "== Bilan du 21/12/2026\n* fait le 20/12/2026\n|19/12/2026 |ok\n"
    assert _format(text) == expected


def test_link_label_rewritten_but_target_untouched():
    text = "xref:incident-2026-12-21.adoc[Incident du 2026-12-21]\n"
    assert _format(text) == "xref:incident-2026-12-21.adoc[Incident du 21/12/2026]\n"


def test_inline_code_and_passthrough_untouched():
    text = "Le journal dit `2026-12-21 rotated` et +2026-12-21+, le 2026-12-21.\n"
    expected = "Le journal dit `2026-12-21 rotated` et +2026-12-21+, le 21/12/2026.\n"
    assert _format(text) == expected


def test_blocks_and_comments_untouched():
    text = "----\nle 2026-12-21\n----\n....\n2026-12-21\n....\n// le 2026-12-21\n"
    assert _format(text, add_nbsp=True) == text


def test_attribute_entries_untouched():
    text = ":revdate: 2026-12-21\n:description: Relevé du 2026-12-21.\n"
    assert _format(text, add_nbsp=True) == text


def test_urls_and_macro_targets_untouched():
    text = (
        "https://x.fr/2026-12-21/a et link:https://x.fr/2026-12-21[le 2026-12-21] "
        "et image:2026-12-21.png[] et <<2026-12-21>>\n"
    )
    expected = text.replace("[le 2026-12-21]", "[le 21/12/2026]")
    assert _format(text) == expected


def test_inline_anchor_untouched():
    assert _format("[[2026-12-21]]Le 2026-12-21.\n") == "[[2026-12-21]]Le 21/12/2026.\n"


def test_journal_entry_heading_keeps_its_template():
    # "== 2026-12-14 · ..." is the heading template of a journal entry.
    text = "== 2026-12-14 · relecture du 2026-12-13\n"
    assert _format(text) == text


def test_datetime_untouched_and_time_left_alone():
    assert _format("Relevé le 2026-12-11 13:20.\n") == "Relevé le 2026-12-11 13:20.\n"


def test_date_and_time_in_one_sentence():
    assert _format("Le 2026-12-11 à 13:20.\n") == "Le 11/12/2026 à 13 h 20.\n"


def test_disable_dates_keeps_iso(tmp_path):
    page = tmp_path / "p.adoc"
    page.write_text("Le 2026-12-21.\n", encoding="utf-8")
    assert CliRunner().invoke(fix, ["--disable", "dates", str(page)]).exit_code == 0
    assert page.read_text(encoding="utf-8") == "Le 2026-12-21.\n"


def test_check_reports_iso_date(tmp_path):
    page = tmp_path / "page.adoc"
    page.write_text("Le 2026-12-21.\n\nVoir `2026-12-21`.\n", encoding="utf-8")

    discrepancies = check_asciidoc_file(page)

    assert [(d.line, d.before, d.after) for d in discrepancies] == [
        (1, "Le 2026-12-21.", "Le 21/12/2026.")
    ]


# Dates in letters: reported by --check, never rewritten.


def test_letters_found():
    line = "Le 27 novembre 2026, le 1er mai, le 1^er^ mai 2026, le 3 décembre et le 03 Juin."
    assert find_dates_in_letters(line) == [
        "27 novembre 2026",
        "1er mai",
        "1^er^ mai 2026",
        "3 décembre",
        "03 Juin",
    ]


def test_letters_with_non_breaking_spaces():
    assert find_dates_in_letters(f"le 27{NBSP}novembre{NBSP}2026") == [
        f"27{NBSP}novembre{NBSP}2026"
    ]


def test_letters_not_found():
    for line in (
        "en décembre 2026",
        "mai 2026",
        "le 32 décembre",
        "le 0 mai",
        "10.3 mars",
        "`le 3 mars`",
        "voir https://x.fr/3 mars",
        "il dit « rendez-vous le 3 mars »",
        "les 3 marsupiaux",
        "la mairie",
        "le 21/12/2026",
        "l'arrêté du 31 août 2021",
        "la loi du 29 juillet 1881",
        "le décret n° 2021-123 du 3 mars 2021",
        "le décret n^o^ 2021-123 du 3 mars 2021",
        "l'arrêt du 14 mars 2018",
    ):
        assert find_dates_in_letters(line) == [], line


def test_letters_after_a_legal_text_without_du_still_reported():
    assert find_dates_in_letters("la loi votée le 3 mars 2021") == ["3 mars 2021"]


def test_letters_quoted_alone_are_an_example_not_reported():
    assert find_dates_in_letters("par exemple « 1^er^ janvier », puis le 3 mars") == ["3 mars"]


def test_letters_skip_blocks_attributes_and_bibliography(tmp_path):
    page = tmp_path / "page.adoc"
    page.write_text(
        ":revdate: 3 mars 2026\n"
        "----\nle 3 mars 2026\n----\n"
        "// le 3 mars\n"
        "Dupont, J. (2020). Titre, consulté le 3 mars 2024.\n"
        "== Sources\n\n* Article consulté le 4 mars 2024\n\n"
        "== Suite\n\nFait le 5 mars 2026.\n",
        encoding="utf-8",
    )
    assert [(f.line, f.date) for f in check_dates_in_letters(page)] == [(13, "5 mars 2026")]


def test_check_reports_letters_without_rewriting(tmp_path):
    page = tmp_path / "page.adoc"
    source = "Fait le 27 novembre 2026 et relu le 2026-12-21.\n"
    page.write_text(source, encoding="utf-8")

    result = CliRunner().invoke(fix, ["--check", str(page)])

    assert result.exit_code == 1
    assert page.read_text(encoding="utf-8") == source
    assert "+ Fait le 27 novembre 2026 et relu le 21/12/2026." in result.output
    assert (
        "! date-in-letters : « 27 novembre 2026 » écrite en toutes lettres, à écrire JJ/MM/AAAA"
        in result.output
    )
    assert "2 écart(s) dans 1 fichier(s) (dont 1 avertissement(s) date-in-letters)" in result.output


def test_check_counts_both_warning_rules(tmp_path):
    page = tmp_path / "page.adoc"
    page.write_text("Un use case du 3 mars.\n", encoding="utf-8")

    result = CliRunner().invoke(fix, ["--check", str(page)])

    assert result.exit_code == 1
    assert (
        "2 écart(s) dans 1 fichier(s) "
        "(dont 1 avertissement(s) english-term, 1 avertissement(s) date-in-letters)"
    ) in result.output


def test_rewrite_mode_leaves_letters(tmp_path):
    page = tmp_path / "page.adoc"
    page.write_text("Le 27 novembre 2026.\n", encoding="utf-8")
    assert CliRunner().invoke(fix, [str(page)]).exit_code == 0
    assert page.read_text(encoding="utf-8") == "Le 27 novembre 2026.\n"
