import pytest
from click.testing import CliRunner

from french_typo.adapters.asciidoc.switches import DISABLE_NAMES
from french_typo.cli import fix

NBSP = " "

# name -> (source line, result with every rule on, result with that rule off).
# The nbsp families need --nbsp to act.
CASES = {
    "times": ("Rendez-vous à 13h20.", f"Rendez-vous à 13{NBSP}h{NBSP}20.", f"Rendez-vous à 13{NBSP}h20."),
    "dates": ("Fait le 2026-12-21.", "Fait le 21/12/2026.", "Fait le 2026-12-21."),
    "quotes": ("Il dit «bonjour».", f"Il dit «{NBSP}bonjour{NBSP}».", "Il dit «bonjour»."),
    "double-punctuation": ("Pourquoi ?", f"Pourquoi{NBSP}?", "Pourquoi ?"),
    "math-signs": ("Soit 2 + 3 = 5.", f"Soit 2 + 3 ={NBSP}5.", "Soit 2 + 3 = 5."),
    "numbered-references": ("Voir article 3.", f"Voir article{NBSP}3.", "Voir article 3."),
    "digit-groups": ("Il y a 1 000 000 de cas.", f"Il y a 1{NBSP}000{NBSP}000 de cas.", "Il y a 1 000 000 de cas."),
    "roman-numerals": ("Sous Louis XIV, rien.", f"Sous Louis{NBSP}XIV, rien.", "Sous Louis XIV, rien."),
    "units": ("Il pèse 10 kg.", f"Il pèse 10{NBSP}kg.", "Il pèse 10 kg."),
    "percent-currency": ("Il paie 50 €.", f"Il paie 50{NBSP}€.", "Il paie 50 €."),
    "ordinal-nbsp": ("Au 1er rang.", f"Au 1^er^{NBSP}rang.", "Au 1^er^ rang."),
    "abbreviations": ("M. Dupont arrive.", f"M.{NBSP}Dupont arrive.", "M. Dupont arrive."),
    "superscripts": ("Le 2e étage.", f"Le 2^e^{NBSP}étage.", "Le 2e étage."),
    "useless-spaces": ("Deux  espaces ici.", "Deux espaces ici.", "Deux  espaces ici."),
    "unit-normalization": ("Voir 10 KM.", f"Voir 10{NBSP}km.", "Voir 10 KM."),
    "attributes": (":description: Un titre : 10 KM.", f":description: Un titre{NBSP}: 10{NBSP}km.", ":description: Un titre : 10 KM."),
}


def test_every_name_has_a_case():
    assert set(CASES) == set(DISABLE_NAMES)


@pytest.mark.parametrize("name", sorted(CASES))
def test_default_applies_the_rule(tmp_path, name):
    source, on, _ = CASES[name]
    page = tmp_path / "p.adoc"
    page.write_text(source + "\n", encoding="utf-8")

    assert CliRunner().invoke(fix, ["--nbsp", str(page)]).exit_code == 0
    assert page.read_text(encoding="utf-8") == on + "\n"


@pytest.mark.parametrize("name", sorted(CASES))
def test_disable_switches_off_only_that_rule(tmp_path, name):
    source, _, off = CASES[name]
    page = tmp_path / "p.adoc"
    page.write_text(source + "\n", encoding="utf-8")

    result = CliRunner().invoke(fix, ["--nbsp", "--disable", name, str(page)])

    assert result.exit_code == 0
    assert page.read_text(encoding="utf-8") == off + "\n"


@pytest.mark.parametrize("name", sorted(CASES))
def test_disable_in_check_mode(tmp_path, name):
    source, _, off = CASES[name]
    runner = CliRunner()
    page = tmp_path / "p.adoc"

    # The source is reported while the rule is active...
    page.write_text(source + "\n", encoding="utf-8")
    assert runner.invoke(fix, ["--check", "--nbsp", str(page)]).exit_code == 1
    # ...and a page already written as the rule leaves it is clean once it is disabled.
    page.write_text(off + "\n", encoding="utf-8")
    clean = runner.invoke(fix, ["--check", "--nbsp", "--disable", name, str(page)])
    assert clean.exit_code == 0
    assert clean.output == ""


def test_disable_is_repeatable(tmp_path):
    page = tmp_path / "p.adoc"
    page.write_text("Voir 10 KM  et Pourquoi ?\n", encoding="utf-8")

    result = CliRunner().invoke(
        fix, ["--nbsp", "--disable", "unit-normalization", "--disable", "useless-spaces",
              "--disable", "double-punctuation", str(page)]
    )

    assert result.exit_code == 0
    assert page.read_text(encoding="utf-8") == "Voir 10 KM  et Pourquoi ?\n"


def test_unknown_name_is_rejected(tmp_path):
    page = tmp_path / "p.adoc"
    page.write_text("Voir 10 KM.\n", encoding="utf-8")

    result = CliRunner().invoke(fix, ["--disable", "nope", str(page)])

    assert result.exit_code != 0
    assert "nope" in result.output
    assert page.read_text(encoding="utf-8") == "Voir 10 KM.\n"


def test_disable_attributes_leaves_the_prose_rules_on(tmp_path):
    page = tmp_path / "p.adoc"
    page.write_text(":keywords: un : deux\n\nUn titre : la suite.\n", encoding="utf-8")

    result = CliRunner().invoke(fix, ["--nbsp", "--disable", "attributes", str(page)])

    assert result.exit_code == 0
    expected = f":keywords: un : deux\n\nUn titre{NBSP}: la suite.\n"
    assert page.read_text(encoding="utf-8") == expected


@pytest.mark.parametrize("name", ["superscripts", "times", "dates"])
def test_disable_with_an_attribute_entry(tmp_path, name):
    # The attribute entry turns these rules off on its own: disabling them as well used to
    # pass the switch twice to the core engine and crash.
    page = tmp_path / "p.adoc"
    page.write_text(":description: Le 1er à 13:20 le 2026-12-21.\nTexte.\n", encoding="utf-8")

    result = CliRunner().invoke(fix, ["--check", "--disable", name, str(page)])

    assert result.exception is None or isinstance(result.exception, SystemExit)
    assert result.exit_code == 0
