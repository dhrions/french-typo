# TODO

Backlog technique du dépôt. Une ligne par tâche ; le détail vit dans `todo/`.

## ▶️ À faire

- [ ] `--check` et `--nbsp` : pouvoir laisser intactes les lignes d’attributs AsciiDoc (`:description:`, `:keywords:`), qu’un projet garde en espaces ordinaires ; aujourd’hui chacune remonte en écart à chaque contrôle (option, ou détection des lignes `:nom: valeur`).
- [ ] `list_templates.py` : un titre de page (`= Les renvois`, `= Veille des sources`) ne devrait faire un gabarit que des listes placées directement sous lui ; aujourd’hui il exempte de ponctuation toutes les listes de la page, sections comprises. Au passage, corriger la docstring du module, qui dit encore le contrôleur de listes sensible à la casse et limité à `**label**` : il ne l’est plus depuis le 23/12/2026.
