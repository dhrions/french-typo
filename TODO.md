# TODO

Backlog technique du dépôt (voir `conventions-suivi-taches.adoc` de `repos-meta` pour la distinction avec `ROADMAP.md`). Issu de la full-review du 2026-07-27, traité intégralement le 2026-07-27.

## Notes de suivi (hors items d'origine, découverts pendant le traitement)

- `tests/conftest.py` créé : stub léger du module `aqt` (absent de pip, propre au dev Anki) pour que la suite se collecte et s'exécute en CI sans dépendance lourde. `pytest-mock` ajouté à l'extra `dev` (requis par les tests réécrits, absent jusqu'ici).
- README.adoc : la section « Profils disponibles » documentait une API `format_text(text, profile=TypoProfile.ANKI)` inexistante (aucune trace dans le code réel) — retirée, remplacée par l'exemple correct (`add_nbsp_enabled=`).
- Suite de tests vérifiée verte (53 tests) dans deux environnements : avec le vrai Anki installé (`env/` local) et sans (stub `aqt` de CI).

## 📝 Documentation

- [ ] README.adoc : l'en-tête (`Version 1.0.0, 27/07/2026`) et le badge `version-1.0.0` sont figés alors que le paquet en est à `1.6.1` (`pyproject.toml`, PyPI) — les retirer ou les faire suivre par semantic-release (repéré le 2026-10-30, migration des TL;DR)

## 🐛 Utilisable comme contrôle des pages de `writing-style` (relevé le 10/12/2026)

`writing-style` veut contrôler la typographie de ses pages avec cet outil plutôt qu'avec un script à lui (une seule implémentation des règles de `typographie.adoc`). Lancé sur une copie de ses pages (`french-typo --nbsp --no-list-punctuation`), l'outil réécrit à tort :

- [ ] **Un mode `--check`** : lister les écarts (fichier, ligne, règle) et sortir en 1 sans rien réécrire, pour un hook ou un job de CI ; aujourd'hui l'outil ne fait que réécrire en place.
- [ ] **Le mode `--check` couvre aussi TYP‑14, l'italique des termes anglais** (relevé le 11/12/2026) : signaler un terme anglais en romain, d'après une liste de termes courants que l'outil porte (`Augmentation System`, `knowledge base`, `bootstrapping`…), sans jamais le réécrire, puisqu'un mot entré dans l'usage (« thread »), un nom propre ou un acronyme en sont exemptés ; des termes publiés en romain sur `machine-a-concepts` le 10/12/2026 sont passés inaperçus faute de ce contrôle.
- [ ] **TYP‑16, les heures en « 13 h 20 »** (relevé le 11/12/2026) : `writing-style` veut qu'une heure lue dans une phrase s'écrive « 13 h 20 », « 8 h » ou « 12 h 21 min 46 s », avec des insécables autour de « h », et non `13:20`, `13h20` ou `08:00`. L'outil peut la réécrire dans le texte, mais doit laisser intact le code inline et les blocs, où vivent les horodatages copiés d'un journal, qui restent des données. Le mode `--check` la signale aussi. Cas réel : `vivid-yam`, `software.adoc`, une quinzaine d'heures en `08:47` dans la prose, qui attendent cette règle pour être converties.
- [ ] **Il retire des espaces insécables correctes** : `1 000 000`, `800 px`, `Louis XIV`, `chapitre III`, `1^er^ janvier`, `n^o^ 4`, `XX^e^ siècle` (U+00A0 dans la source) ressortent avec une espace ordinaire, contre la règle qu'il applique lui-même aux groupes de chiffres et aux unités.
- [ ] **Sans `--nbsp`, il retire toutes les espaces insécables d'un fichier AsciiDoc** (relevé le 18/12/2026, `machine-a-concepts`, `les-skills.adoc`) : lancé sans option pour corriger une section neuve, il a remplacé par une espace ordinaire chaque U+00A0 déjà présente devant `:`, `;`, `?` et `!`, soit 77 lignes touchées sur 179, alors que le dépôt les emploie partout. L'absence de `--nbsp` devrait vouloir dire « ne pas en ajouter », pas « retirer celles qui existent ». Contournement en attendant : restaurer la page depuis git et poser les insécables du seul passage neuf.
- [ ] **Il touche au code inline** : `` `&nbsp;` `` devient `` ` ` `` (U+00A0), alors que le README promet de ne jamais modifier le code inline.
- [ ] **Il prend les repères de gabarit pour des guillemets simples** : `‹concept›` devient `‹ concept ›` avec des insécables ; à décider : ne traiter `‹ ›` que comme guillemets suivis d'une espace, ou laisser `writing-style` écrire ses gabarits autrement.
- [ ] **Les contre-exemples** : `« KM »`, `« 1er »`, `« n° »`, cités exprès comme fautes, sont corrigés ; `writing-style` les écrit désormais en passage littéral (`+1er+`), que l'outil doit laisser intact : aujourd'hui il les corrige aussi (`+KM+` devient `+km+`, `+1er+` devient `+1^er^+`, constaté le 10/12/2026), alors que le passage littéral n'est pas du texte.

- [ ] **Il casse les items de liste écrits sur plusieurs lignes** (relevé le 13/12/2026) : sans `--no-list-punctuation`, il prend chaque ligne de continuation pour la fin de l'item. Il pose alors un point au milieu de la phrase (`(MAC` devient `(MAC.`, `au même` devient `au même.`) et retire le retrait de la ligne suivante, qui sort de l'item. La ponctuation de fin d'item doit aller à la dernière ligne de l'item, avant la ligne vide ou l'item suivant, et les lignes de continuation doivent garder leur retrait. Cas réels : `freebox-tools`, `installation.adoc` ; `kinetic-kudzu`, `networking.adoc` et `security.adoc`, essayés sur une copie. **Avec `--no-list-punctuation`, le retrait disparaît quand même** (relevé le 17/12/2026 sur `vivid-yam`, `incidents/incident-2026-12-17.adoc`) : aucun point ajouté, mais toutes les lignes de continuation des items de liste à puces et numérotées perdent leurs 2 espaces de tête.
- [ ] **Il pose un exposant dans un identifiant de commit** (relevé le 19/12/2026, `machine-a-concepts`, journaux `decisions.adoc`) : un hash court qui finit par une lettre d'ordinal après un chiffre (`77ba37d`, `eedf23d`) devient `77ba37^d^`. Un ordinal ne se reconnaît qu'après un nombre entier isolé, jamais au bout d'un mot alphanumérique.
- [ ] **Sans `--no-list-punctuation`, il ponctue les listes à gabarit fixe** (relevé le 19/12/2026, même dépôt) : les entrées de journal (« Décidé : … », « Fait : … ») reçoivent un point-virgule et seule la dernière garde son point, alors que LIS‑21 de `writing-style` les dispense de la ponctuation d'une énumération. Lancé sur les 130 pages du dépôt, l'outil réécrivait environ 7 600 lignes.

Une fois le mode `--check` livré, `writing-style/scripts/check_rules.py` l'appelle (`french-typo --check --nbsp --no-list-punctuation docs/modules/ROOT/pages`).
