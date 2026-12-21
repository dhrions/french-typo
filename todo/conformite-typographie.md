# Règles typographiques françaises couvertes (contexte, relevé le 21/12/2026)

Sur les 20 règles de typographie française que l'outil vise, il en applique ou en signale 15 : les 13 premières du tableau de la page « Règles appliquées » et celle de l'heure sont réécrites, celle des termes anglais est signalée par `--check`. La citation traduite, le mot décisif en gras et le nom technique en code demandent un jugement de sens : elles sont hors outil par nature, et la page des règles appliquées le dit. Restent les dates et l'apostrophe.

## Dates

Une date lue dans une phrase s'écrit JJ/MM/AAAA ; une date qui est une donnée (nom de fichier, valeur de configuration, message de commit) garde le format de son outil.

* **Réécrire** une date ISO de la prose (`2026-11-27` → `27/11/2026`), hors code, blocs, attributs, cibles de liens et noms de fichiers (`incident-2026-12-21.adoc`), sur le modèle de la règle des heures (`french_typo/core/rules/times.py`), avec un interrupteur et un nom pour `--disable`.
* **Signaler sans réécrire** une date en toutes lettres (« le 27 novembre 2026 ») : sa conversion est ambiguë (« le 1^er^ mai », une date sans année).
* Mesurer sur des copies de pages réelles avant d'activer la réécriture par défaut.

## Apostrophe

Le lecteur lit une apostrophe typographique ; une apostrophe droite est admise dans une source quand l'outil la convertit.

* **AsciiDoc** : Asciidoctor convertit au rendu l'apostrophe droite placée entre 2 lettres. Le vérifier sur un build avant de conclure que l'adaptateur AsciiDoc n'a rien à faire.
* **Anki** : le HTML d'une note est affiché tel quel. L'adaptateur Anki remplace l'apostrophe droite entre 2 lettres par « ’ », sous un interrupteur, sans toucher aux attributs HTML ni au code. Le greffon `anki-french-typo` décidera s'il l'expose comme préférence.
