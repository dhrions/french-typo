import re


def remove_useless_spaces(text: str, *, keep_nbsp: bool = False) -> str:
    """
    - Considère &nbsp; comme un espace sécable, sauf si keep_nbsp : il est
      alors conservé, et les espaces ordinaires qui le jouxtent sont absorbées
    - Réduit les espaces sécables multiples à un seul
    - Supprime les espaces sécables en début et fin de ligne
    - Supprime les espaces avant les points
    - Ne touche jamais aux retours à la ligne
    """

    # 0. Normalise tous les &nbsp; en espaces simples, ou absorbe les espaces
    # ordinaires qui jouxtent un &nbsp; conservé
    if keep_nbsp:
        text = re.sub(r"[ \t]*((?:&nbsp;)+)[ \t]*", "&nbsp;", text)
    else:
        text = text.replace("&nbsp;", " ")

    # 1. Supprime les espaces avant les points de ponctuation. Exclut le point
    # suivi d'un '/' ou d'un caractère de mot : ce n'est alors pas une fin de
    # phrase mais un chemin relatif (ex: ':imagesdir: ./images') ou un nom
    # commençant par un point (ex: 'le dossier .claude/', 'le fichier
    # .gitignore'), dont l'espace précédente doit être préservée.
    text = re.sub(r"[ \t]+\.(?![/\w])", ".", text)

    # 2. Réduit les séquences d'espaces/tabs internes
    text = re.sub(r"[ \t]{2,}", " ", text)

    # 3. Supprime les espaces sécables en début de ligne
    text = re.sub(r"(?m)^[ \t]+", "", text)

    # 4. Supprime les espaces sécables en fin de ligne
    text = re.sub(r"[ \t]+(?=\r?\n|$)", "", text)

    return text
