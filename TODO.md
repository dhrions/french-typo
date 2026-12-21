# TODO

Backlog technique du dépôt (voir `conventions-suivi-taches.adoc` de `repos-meta` pour la distinction avec `ROADMAP.md`). Une ligne par tâche ; le détail vit dans `todo/`.

## ▶️ À faire

### Sélection des règles (cf. ROADMAP 🟠) ([contexte](todo/selection-des-regles.md))

- [ ] Découper `add_nbsp` en familles nommées (guillemets, ponctuation double, nombres et monnaies, abréviations, ordinaux), sans changer la sortie
- [ ] Ajouter à `format_text` un interrupteur par famille, et pour `normalize_units` et `remove_useless_spaces`, défauts inchangés → [détail](todo/selection-des-regles.md#api)
- [ ] Transmettre ces interrupteurs dans `format_anki_html`
- [ ] Permettre de désactiver TYP‑16 (et les familles) depuis la CLI
- [ ] Documenter les interrupteurs (README, `usage.adoc`), cocher le jalon, et inscrire au `TODO.md` d'`anki-french-typo` le branchement sur le moteur

### 📝 Documentation

- [ ] Mettre les listes du README et de `usage.adoc` aux règles de `writing-style` : amorce qui annonce le nombre d'items (LIS‑4), élément-clé en gras (LIS‑19) ; `writing-style/scripts/check_rules.py` les relève
