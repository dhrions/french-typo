from click.testing import CliRunner

from french_typo.adapters.asciidoc.english_terms import check_english_terms, find_roman_terms
from french_typo.adapters.asciidoc.formatter import format_asciidoc_text
from french_typo.cli import fix


def _check(tmp_path, text):
    path = tmp_path / "page.adoc"
    path.write_text(text, encoding="utf-8")
    return check_english_terms(path)


def test_roman_term_is_reported_with_its_line(tmp_path):
    findings = _check(tmp_path, "Intro.\n\nUne knowledge base partagée.\n")
    assert [(f.line, f.term) for f in findings] == [(3, "knowledge base")]
    assert "english-term" in findings[0].render()
    assert ":3" in findings[0].render()


def test_case_insensitive_and_plural():
    assert find_roman_terms("Best Practices du métier") == ["Best Practices"]


def test_multiword_term_with_non_breaking_space():
    assert find_roman_terms("une best practice") == ["best practice"]


def test_italics_are_not_reported():
    for line in (
        "Une _knowledge base_ partagée.",
        "Une __knowledge base__ partagée.",
        "Une *_knowledge base_* partagée.",
        "Le _bootstrapping_ du système.",
    ):
        assert find_roman_terms(line) == [], line


def test_protected_spans_are_not_reported(tmp_path):
    text = (
        "Voir `knowledge base` ici.\n"
        "Voir https://exemple.fr/knowledge-base ici.\n"
        "Voir xref:knowledge-base.adoc[la page].\n"
        "Voir <<knowledge base>>.\n"
        "link:knowledge-base.html[la page]\n"
    )
    assert _check(tmp_path, text) == []


def test_non_prose_lines_are_not_reported(tmp_path):
    text = (
        "[source,text]\n----\nknowledge base\n----\n\n"
        "....\nbootstrapping\n....\n\n"
        ":description: knowledge base\n"
        "// bootstrapping\n"
        '[cols="knowledge base"]\n'
    )
    assert _check(tmp_path, text) == []


def test_text_after_a_block_is_checked_again(tmp_path):
    findings = _check(tmp_path, "----\nx\n----\n\nle bootstrapping.\n")
    assert [f.line for f in findings] == [5]


def test_usage_words_are_not_reported():
    line = "Le workflow, un thread, un bug, un email, le web, un blog, le cloud."
    assert find_roman_terms(line) == []


def test_part_of_a_longer_word_is_not_reported():
    assert find_roman_terms("des boilerplates-like et un stakeholder-list") == []


def test_rewrite_mode_is_unchanged_by_the_check():
    text = "Une knowledge base et un bootstrapping.\n"
    assert format_asciidoc_text(text) == text


def test_cli_rewrite_mode_leaves_roman_term(tmp_path):
    path = tmp_path / "page.adoc"
    path.write_text("Une knowledge base.\n", encoding="utf-8")
    result = CliRunner().invoke(fix, [str(path)])
    assert result.exit_code == 0
    assert path.read_text(encoding="utf-8") == "Une knowledge base.\n"


def test_cli_check_exits_1_and_counts_the_warning(tmp_path):
    path = tmp_path / "page.adoc"
    content = "Voir 10 KM.\n\nUne knowledge base.\n"
    path.write_text(content, encoding="utf-8")
    result = CliRunner().invoke(fix, ["--check", str(path)])
    assert result.exit_code == 1
    assert "+ Voir 10 km." in result.output
    assert f"{path}:3" in result.output
    assert "english-term" in result.output
    assert "2 écart(s) dans 1 fichier(s) (dont 1 avertissement(s) english-term)" in result.output
    assert path.read_text(encoding="utf-8") == content


def test_cli_check_warning_alone_exits_1(tmp_path):
    path = tmp_path / "page.adoc"
    path.write_text("Une knowledge base.\n", encoding="utf-8")
    result = CliRunner().invoke(fix, ["--check", str(path)])
    assert result.exit_code == 1
    assert "1 écart(s) dans 1 fichier(s) (dont 1 avertissement(s) english-term)" in result.output


def test_cli_check_clean_with_italics(tmp_path):
    path = tmp_path / "page.adoc"
    path.write_text("Une _knowledge base_.\n", encoding="utf-8")
    result = CliRunner().invoke(fix, ["--check", str(path)])
    assert result.exit_code == 0
    assert result.output == ""


def test_term_inside_a_longer_quotation_is_not_reported():
    for line in (
        "footnote:[University of Reading, « Best Practice Guide: Speaking to the Masses »]",
        "« MITRE ATT&CK is a globally-accessible knowledge base of adversary tactics »",
        "« Inconsistencies within the knowledge base as well as the use case »",
        "“A decision may be \"proposed\" if the project stakeholders haven't agreed”",
        "« …combinations of building blocks ».",
        "(trad., « an evolving knowledge base »)",
        'Il écrit "a knowledge base of facts" ici.',
    ):
        assert find_roman_terms(line) == [], line


def test_quotes_enclosing_exactly_the_term_are_still_reported():
    assert find_roman_terms("le terme « Augmentation System » de la méthode") == [
        "Augmentation System"
    ]
    assert find_roman_terms("le terme « Augmentation System » ici") == [
        "Augmentation System"
    ]
    assert find_roman_terms("Boilerplate commun à chacun") == ["Boilerplate"]


def test_list_items_under_a_sources_section_are_skipped(tmp_path):
    text = (
        "= Page\n\n== Sources\n\n"
        "* link:https://x.org/a[Organizational building blocks for design]\n"
        "* « Bottom-Up Architecture Q and A: Or »\n\n"
        "== Suite\n\n* un use case en romain\n"
    )
    assert [f.line for f in _check(tmp_path, text)] == [10]


def test_prose_under_a_sources_section_is_still_checked(tmp_path):
    text = "== Références\n\nUne knowledge base.\n"
    assert [f.line for f in _check(tmp_path, text)] == [3]


def test_bibliographic_entry_is_skipped(tmp_path):
    text = (
        "Smith, J. (2019). Part II: with reference to teacher's knowledge base. _ZDM_.\n"
        "Une knowledge base.\n"
    )
    assert [f.line for f in _check(tmp_path, text)] == [2]
