# Sélection des règles (contexte, relevé le 21/12/2026)

Le greffon `anki-french-typo` propose 4 interrupteurs : ordinaux, unités, guillemets, ponctuation double. Le moteur n'en expose qu'un, `format_sup_numbers_enabled`. Le greffon a donc recopié les 3 autres règles dans son propre `rules.py` (`apply_anki_rules`), et ces copies divergeront du moteur sans que rien ne le signale. La cause : `add_nbsp` (`french_typo/core/rules/nbsps.py`) traite d'un bloc les guillemets, la ponctuation double, les nombres et monnaies, les abréviations et les ordinaux.

## Découpage

Le découpage de `add_nbsp` est un refactor pur. On le vérifie de 2 façons :

* la suite de tests passe sans modification ;
* `french-typo --check --nbsp` donne les mêmes comptes qu'avant sur des copies de `writing-style`, `machine-a-concepts`, `corpus` et `anki-handbook`.

## API

La forme des interrupteurs est à trancher avant d'écrire le code. 2 options :

* **un argument booléen par famille** (`guillemets_enabled=True`…), dans le prolongement de `format_sup_numbers_enabled` et `format_times_enabled` : simple, mais la signature s'allonge à chaque règle ;
* **un ensemble de règles désactivées** (`disabled_rules=frozenset({"quotes"})`), avec des noms stables : la signature reste courte, et la CLI l'expose par une seule option répétable (`--disable quotes`). Il faut garder les arguments existants pour ne pas casser le greffon, qui vérifie la signature de `format_text` (`dependency_check.py`).

Dans les 2 cas, les valeurs par défaut gardent le comportement actuel.
