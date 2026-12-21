import click
from pathlib import Path
from french_typo import __version__
from french_typo.adapters.asciidoc.check import check_asciidoc_file
from french_typo.adapters.asciidoc.english_terms import RULE_ID, check_english_terms
from french_typo.adapters.asciidoc.formatter import format_asciidoc_file
from french_typo.adapters.asciidoc.switches import DISABLE_NAMES, disabled_switches


@click.command()
@click.version_option(version=__version__, prog_name="french-typo")
@click.argument("path", type=click.Path(exists=True))
@click.option(
    "--nbsp",
    is_flag=True,
    help="Ajoute des espaces insécables (&nbsp;). Désactivé par défaut pour AsciiDoc.",
)
@click.option(
    "--no-list-punctuation",
    is_flag=True,
    help="Ne touche pas à la ponctuation des fins d'items de liste (';' et '.').",
)
@click.option(
    "--disable",
    "disabled",
    multiple=True,
    type=click.Choice(sorted(DISABLE_NAMES)),
    help="Désactive une règle (répétable) : "
    + ", ".join(sorted(DISABLE_NAMES))
    + ". Les règles d'espaces insécables n'agissent qu'avec --nbsp.",
)
@click.option(
    "--check",
    is_flag=True,
    help="Liste les écarts (fichier, ligne, avant/après) et les termes anglais en romain (TYP-14) sans rien réécrire ; sort en 1 s'il y en a.",
)
def fix(path, nbsp, no_list_punctuation, disabled, check):
    """
    Corrige la typographie française des fichiers AsciiDoc.
    """
    p = Path(path)

    if p.is_file() and p.suffix == ".adoc":
        files = [p]
    elif p.is_dir():
        files = sorted(p.rglob("*.adoc"))
    else:
        raise click.BadParameter("❌ Chemin invalide")

    options = {
        "add_nbsp": nbsp,
        "punctuate_lists": not no_list_punctuation,
        "switches": disabled_switches(disabled),
    }
    if not check:
        for file in files:
            format_asciidoc_file(file, **options)
        return

    discrepancies = [d for file in files for d in check_asciidoc_file(file, **options)]
    warnings = [w for file in files for w in check_english_terms(file)]
    findings = [*discrepancies, *warnings]
    for finding in findings:
        click.echo(finding.render())
    if findings:
        summary = f"{len(findings)} écart(s) dans {len({f.path for f in findings})} fichier(s)"
        if warnings:
            summary += f" (dont {len(warnings)} avertissement(s) {RULE_ID})"
        click.echo(summary)
        raise SystemExit(1)


if __name__ == "__main__":
    fix()
