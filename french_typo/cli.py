import click
from pathlib import Path
from french_typo import __version__
from french_typo.adapters.asciidoc.check import check_asciidoc_file
from french_typo.adapters.asciidoc.formatter import format_asciidoc_file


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
    "--check",
    is_flag=True,
    help="Liste les écarts (fichier, ligne, avant/après) sans rien réécrire ; sort en 1 s'il y en a.",
)
def fix(path, nbsp, no_list_punctuation, check):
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

    options = {"add_nbsp": nbsp, "punctuate_lists": not no_list_punctuation}
    if not check:
        for file in files:
            format_asciidoc_file(file, **options)
        return

    discrepancies = [d for file in files for d in check_asciidoc_file(file, **options)]
    for discrepancy in discrepancies:
        click.echo(discrepancy.render())
    if discrepancies:
        click.echo(f"{len(discrepancies)} écart(s) dans {len({d.path for d in discrepancies})} fichier(s)")
        raise SystemExit(1)


if __name__ == "__main__":
    fix()
