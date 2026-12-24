"""Lists the formatter leaves unpunctuated: fixed templates, sentence items that
keep their period and Antora navigation files."""

from french_typo.adapters.asciidoc.check import check_asciidoc_file
from french_typo.adapters.asciidoc.formatter import format_asciidoc_file, format_asciidoc_text
from french_typo.adapters.asciidoc.list_templates import is_sentence_item, template_item_lines

NBSP = " "


def _format(tmp_path, content, name="page.adoc", **options):
    path = tmp_path / name
    path.write_text(content, encoding="utf-8")
    format_asciidoc_file(path, **options)
    return path.read_text(encoding="utf-8")


# D1: template sections and dated entries


def test_renvois_section_is_left_as_written():
    content = (
        "== Renvois\n"
        "\n"
        "* xref:listes.adoc[Les listes]\n"
        "* xref:typographie.adoc[La typographie]\n"
    )
    assert format_asciidoc_text(content) == content


def test_points_ouverts_with_nbsp_and_emoji_is_left_as_written():
    content = (
        f"== ❓{NBSP}Points ouverts\n"
        "\n"
        "* Faut-il une règle pour les tableaux\n"
        "* le cas des listes numérotées\n"
    )
    assert format_asciidoc_text(content) == content


def test_sources_subsection_is_left_as_written():
    content = (
        "== Sources\n"
        "\n"
        "=== Articles\n"
        "\n"
        "* Sweller, J. (1988). Cognitive load. https://doi.org/10.1207/s15516709cog1202_4\n"
        "* Mayer, R. E. (2009). Multimedia learning\n"
    )
    assert format_asciidoc_text(content) == content


def test_dated_journal_entry_in_any_file_is_left_as_written():
    content = (
        "== Journal\n"
        "\n"
        "=== 14/12/2026 : renommage du module\n"
        "\n"
        "* Décidé : le module s’appelle « référentiel »\n"
        "* Attendu : les renvois mis à jour\n"
        "\n"
        "== 2026-12-15 · relecture\n"
        "\n"
        "=== Détail\n"
        "\n"
        "* première passe faite\n"
        "* seconde passe à prévoir\n"
    )
    assert format_asciidoc_text(content) == content


def test_section_after_a_template_section_is_punctuated_again():
    content = (
        "== Renvois\n"
        "\n"
        "* xref:a.adoc[A]\n"
        "\n"
        "== Suite\n"
        "\n"
        "Les 2 points :\n"
        "\n"
        "* premier point\n"
        "* second point\n"
    )
    assert format_asciidoc_text(content).endswith("* premier point ;\n* second point.\n")


# D2: lists of bold labels repeated across the page


CARD = (
    "* **Groupe** : les savoirs\n"
    "* **Sert** : l’enseignement.\n"
    "* **Origine** : la didactique\n"
)


def test_card_fields_repeated_twice_are_left_as_written():
    content = "=== Carte A\n\n" + CARD + "\n=== Carte B\n\n" + CARD
    assert format_asciidoc_text(content) == content


def test_bold_label_list_seen_once_is_still_punctuated():
    # "**Sert**" opens on a capital: like the reference list checker, the item counts as a sentence
    # and keeps its period.
    result = format_asciidoc_text("Les 3 champs :\n\n" + CARD)
    assert result.endswith(
        "* **Groupe** : les savoirs ;\n"
        "* **Sert** : l’enseignement.\n"
        "* **Origine** : la didactique.\n"
    )


def test_template_lines_cover_only_the_template_lists():
    lines = ("Intro :\n\n* a\n* b\n\n" + CARD + "\n" + CARD).split("\n")
    spared = template_item_lines(lines)
    assert 2 not in spared and 3 not in spared
    assert {5, 6, 7, 9, 10, 11} <= spared


# D3: a complete sentence keeps its period


def test_sentence_items_keep_their_period():
    content = (
        "Les 3 constats :\n"
        "\n"
        "* La règle vaut pour tous les dépôts.\n"
        "* **Le hook** bloque le commit.\n"
        "* [[x]]☐ « Le test » passe.\n"
    )
    assert format_asciidoc_text(content) == content


def test_fragment_ending_with_period_before_the_last_still_gets_a_semicolon():
    content = "Les 2 cas :\n\n* une règle.\n* La phrase.\n"
    assert format_asciidoc_text(content) == "Les 2 cas :\n\n* une règle ;\n* La phrase.\n"


def test_sentence_item_without_punctuation_gets_a_semicolon_as_before():
    content = "Les 2 cas :\n\n* La règle vaut\n* fin\n"
    assert format_asciidoc_text(content) == "Les 2 cas :\n\n* La règle vaut ;\n* fin.\n"


def test_multiline_sentence_item_keeps_its_period():
    content = "Les 2 cas :\n\n* La règle vaut\n  partout.\n* fin\n"
    assert format_asciidoc_text(content) == content.replace("* fin\n", "* fin.\n")


def test_is_sentence_item():
    assert is_sentence_item("* La règle.")
    assert is_sentence_item("* ☑ _Le_ cas.")
    assert is_sentence_item("* ❌ **Amorce vide** — la carte est floue.")
    assert not is_sentence_item("* la règle.")
    assert not is_sentence_item("* « la règle ».")
    assert not is_sentence_item("* xref:a.adoc[A].")
    assert is_sentence_item("* 3 règles.")
    assert is_sentence_item("* **1** : IDX dit le public.")


# D4: Antora navigation file


NAV = "* xref:index.adoc[Accueil]\n* xref:listes.adoc[Les listes]\n"


def test_nav_file_is_not_punctuated(tmp_path):
    assert _format(tmp_path, NAV, name="nav.adoc") == NAV


def test_nav_file_is_not_reported_by_check(tmp_path):
    path = tmp_path / "nav.adoc"
    path.write_text(NAV, encoding="utf-8")
    assert check_asciidoc_file(path) == []


def test_same_list_in_an_ordinary_page_is_punctuated(tmp_path):
    assert _format(tmp_path, NAV) == (
        "* xref:index.adoc[Accueil] ;\n* xref:listes.adoc[Les listes].\n"
    )


# Non-regression


def test_ordinary_fragment_list_is_punctuated(tmp_path):
    content = "Les 3 outils :\n\n* un marteau\n* une scie.\n* une pince\n"
    assert _format(tmp_path, content) == (
        "Les 3 outils :\n\n* un marteau ;\n* une scie ;\n* une pince.\n"
    )


def test_nested_items_are_not_the_end_of_their_parent():
    content = (
        "Les 2 sources :\n"
        "\n"
        "* la page Méthode, pour 2 règles :\n"
        "** les listes ordonnées ;\n"
        "** l’émoji avant chaque élément.\n"
        "* la mémoire\n"
    )
    assert format_asciidoc_text(content) == content.replace("* la mémoire\n", "* la mémoire.\n")


def test_example_block_delimiter_is_not_punctuated():
    content = "[NOTE]\n====\n* premier point\n* second point\n====\n"
    assert format_asciidoc_text(content) == (
        "[NOTE]\n====\n* premier point ;\n* second point.\n====\n"
    )


# Follow-up: tables, glossed questions, digit openings, single-star labels, case


def test_list_inside_a_table_is_left_as_written():
    content = (
        '[cols="1,2"]\n'
        "|===\n"
        "|Notions\n"
        "a|\n"
        "* xref:notions.adoc#cle[clé]\n"
        "* xref:notions.adoc#crc[CRC]\n"
        "|===\n"
    )
    assert format_asciidoc_text(content) == content


def test_list_inside_a_nested_or_csv_table_is_left_as_written():
    content = "|===\na|\n!===\n!x\n!===\n* un\n* deux\n|===\n\n,===\n* trois\n* quatre\n,===\n"
    assert format_asciidoc_text(content) == content


def test_list_after_a_table_is_punctuated_again():
    content = "|===\n|a\n|===\n\nLes 2 points :\n\n* un\n* deux\n"
    assert format_asciidoc_text(content).endswith("* un ;\n* deux.\n")


def test_question_with_a_gloss_is_left_alone():
    content = (
        f"Les 2 questions{NBSP}:\n"
        "\n"
        f"* l’issue reste-t-elle ouverte{NBSP}? (incertaine)\n"
        f"* ne produit-elle rien{NBSP}? (improductive)\n"
    )
    assert format_asciidoc_text(content) == content
    assert format_asciidoc_text(content, add_nbsp=True) == content


def test_digit_opening_item_keeps_its_period():
    content = (
        "Les 2 réponses :\n"
        "\n"
        "* **1** : IDX:12-13 dit le public.\n"
        "* **2** : NOT donne un seul mot par notion.\n"
    )
    assert format_asciidoc_text(content) == content


def test_single_star_labels_repeated_twice_are_left_as_written():
    entry = (
        "* *Passage* : `coup.adoc:99` : « Le saut est un coup. »\n"
        "* *Correction* : retirer la phrase\n"
    )
    content = "=== Constat 1\n\n" + entry + "\n=== Constat 2\n\n" + entry
    assert format_asciidoc_text(content) == content


def test_lowercase_sources_title_is_a_template_section():
    content = (
        "= Les sources\n"
        "\n"
        "* https://arxiv.org/pdf/2011.13845[Aberdein, A., « Dialogue Types » (2020)^]\n"
        "* https://en.wikipedia.org/wiki/Debate[Wikipédia, « Debate »^]\n"
    )
    assert format_asciidoc_text(content) == content


# A page title only counts for the lists right under it, unless the page is a bibliography


def test_page_title_spares_the_list_right_under_it():
    content = "= Les renvois\n\n* xref:a.adoc[A]\n* xref:b.adoc[B]\n"
    assert format_asciidoc_text(content) == content


def test_page_title_does_not_spare_the_sections_of_the_page():
    for title in ("Les renvois", "Veille des sources", "Registre et points ouverts"):
        content = f"= {title}\n\n== La règle\n\n* un mot\n* une phrase\n"
        expected = f"= {title}\n\n== La règle\n\n* un mot ;\n* une phrase.\n"
        assert format_asciidoc_text(content) == expected


def test_bibliography_page_spares_its_sections():
    for title in ("Sources", "Les sources", f"📚{NBSP}Les sources"):
        content = f"= {title}\n\n== Le droit\n\n* code pénal, article 323-1\n* arrêt de 2015\n"
        assert format_asciidoc_text(content) == content


def test_template_section_spares_its_subsections():
    content = "= Page\n\n== Sources\n\n=== Livres\n\n* un livre\n* un article\n"
    assert format_asciidoc_text(content) == content
