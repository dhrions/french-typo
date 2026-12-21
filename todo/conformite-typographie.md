# Règles typographiques françaises couvertes (contexte, relevé le 21/12/2026)

Sur les 20 règles de typographie française que l'outil vise, il en applique ou en signale 16 : les 13 premières du tableau de la page « Règles appliquées », celle de la date et celle de l'heure sont réécrites, celle des termes anglais est signalée par `--check`, comme la date écrite en toutes lettres. La citation traduite, le mot décisif en gras et le nom technique en code demandent un jugement de sens : elles sont hors outil par nature, et la page des règles appliquées le dit. Reste l'apostrophe.

## Apostrophe

Le lecteur lit une apostrophe typographique ; une apostrophe droite est admise dans une source quand l'outil la convertit.

* **AsciiDoc** : Asciidoctor convertit au rendu l'apostrophe droite placée entre 2 lettres. Le vérifier sur un build avant de conclure que l'adaptateur AsciiDoc n'a rien à faire.
* **Anki** : le HTML d'une note est affiché tel quel. L'adaptateur Anki remplace l'apostrophe droite entre 2 lettres par « ’ », sous un interrupteur, sans toucher aux attributs HTML ni au code. Le greffon `anki-french-typo` décidera s'il l'expose comme préférence.
