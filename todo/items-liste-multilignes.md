# Préserver les items de liste écrits sur plusieurs lignes

**Il casse les items de liste écrits sur plusieurs lignes** (relevé le 13/12/2026) : sans `--no-list-punctuation`, il prend chaque ligne de continuation pour la fin de l'item. Il pose alors un point au milieu de la phrase (`(MAC` devient `(MAC.`, `au même` devient `au même.`) et retire le retrait de la ligne suivante, qui sort de l'item. La ponctuation de fin d'item doit aller à la dernière ligne de l'item, avant la ligne vide ou l'item suivant, et les lignes de continuation doivent garder leur retrait. Cas réels : `freebox-tools`, `installation.adoc` ; `kinetic-kudzu`, `networking.adoc` et `security.adoc`, essayés sur une copie.

**Avec `--no-list-punctuation`, le retrait disparaît quand même** (relevé le 17/12/2026 sur `vivid-yam`, `incidents/incident-2026-12-17.adoc`) : aucun point ajouté, mais toutes les lignes de continuation des items de liste à puces et numérotées perdent leurs 2 espaces de tête.
