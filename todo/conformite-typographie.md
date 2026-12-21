# Règles de typographie.adoc couvertes (contexte, relevé le 21/12/2026)

Sur les 20 règles TYP de `writing-style/docs/modules/ROOT/pages/typographie.adoc`, l'outil en applique ou en signale 15 : TYP‑1 à 13 et TYP‑16 sont réécrites, TYP‑14 est signalée par `--check`. TYP‑17 (citation traduite), TYP‑19 (mot décisif en gras) et TYP‑20 (nom technique en code) demandent un jugement de sens : elles sont hors outil par nature, et la page de conformité le dira. Restent TYP‑15 et TYP‑18.

## TYP-15

Une date lue dans une phrase s'écrit JJ/MM/AAAA ; une date qui est une donnée (nom de fichier, valeur de configuration, message de commit) garde le format de son outil.

* **Réécrire** une date ISO de la prose (`2026-11-27` → `27/11/2026`), hors code, blocs, attributs, cibles de liens et noms de fichiers (`incident-2026-12-21.adoc`), sur le modèle de TYP‑16 (`french_typo/core/rules/times.py`), avec un interrupteur et un nom pour `--disable`.
* **Signaler sans réécrire** une date en toutes lettres (« le 27 novembre 2026 ») : sa conversion est ambiguë (« le 1^er^ mai », une date sans année).
* Mesurer sur des copies de pages réelles avant d'activer la réécriture par défaut (skill `task-agents`, § 5).

## TYP-18

Le lecteur lit une apostrophe typographique ; une apostrophe droite est admise dans une source quand l'outil la convertit.

* **AsciiDoc** : Asciidoctor convertit au rendu l'apostrophe droite placée entre 2 lettres. Le vérifier sur un build avant de conclure que l'adaptateur AsciiDoc n'a rien à faire.
* **Anki** : le HTML d'une note est affiché tel quel. L'adaptateur Anki remplace l'apostrophe droite entre 2 lettres par « ’ », sous un interrupteur, sans toucher aux attributs HTML ni au code. Le greffon `anki-french-typo` décidera s'il l'expose comme préférence.
