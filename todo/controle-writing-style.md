# Contrôle des pages de `writing-style` (contexte, relevé le 10/12/2026)

`writing-style` veut contrôler la typographie de ses pages avec cet outil plutôt qu'avec un script à lui (une seule implémentation des règles de `typographie.adoc`). Lancé sur une copie de ses pages (`french-typo --nbsp --no-list-punctuation`), l'outil réécrit à tort : chaque défaut a sa ligne et son annexe dans la sous-section du `TODO.md`.

Une fois le mode `--check` livré, `writing-style/scripts/check_rules.py` l'appelle (`french-typo --check --nbsp --no-list-punctuation docs/modules/ROOT/pages`).
