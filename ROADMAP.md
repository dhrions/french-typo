# Roadmap

Feuille de route de **French Typo**
(jalons organisés par priorité — le détail d'implémentation vit dans `TODO.md`)

---

## 🔴 Priorité très haute

### Positionnement du moteur
- [x] **Moteur autonome** : cœur typographique pur, sans dépendance à une interface ou à un environnement hôte
- [x] **Périmètre clarifié** : le dépôt ne porte que le moteur et sa CLI, les intégrations applicatives vivent dans leurs propres dépôts
- [x] **Source unique des règles typographiques** : toute règle applicable au HTML Anki (ajout et nettoyage de nbsp, ordinaux, unités, guillemets, cloze) est portée par le moteur via `format_anki_html`, point d'entrée désormais testé et idempotent — reste au consommateur de s'y brancher

### Distribution
- [x] **Publication PyPI automatisée** : release déclenchée par les commits, gatée par les tests

---

## 🟠 Priorité haute

### Couverture typographique française
- [x] **Ponctuations doubles et unités** : espaces insécables, normalisation des unités, ordinaux en exposant
- [x] **Guillemets français** : espaces insécables autour de « et »
- [x] **Guillemets simples** : prise en charge de ‹ et ›
- [x] **Abréviations courantes** : traitement des formes usuelles (M., MM., Mme(s), Mlle(s), Dr, Pr, St/Ste, Cie, Éts)

### Règles typographiques françaises
- [x] **Règles typographiques françaises couvertes** : chaque règle de typographie française qu'un outil peut appliquer est réécrite, ou signalée par `--check` quand la réécriture serait risquée (termes anglais, heures, dates, ponctuation des listes et apostrophe typographique côté Anki faits) ; les règles sont écrites en toutes lettres sur la page « Règles appliquées », et celles qui demandent un jugement de sens (citation traduite, mot décisif, nom technique) restent hors outil par nature

### Contrôle par l'appelant
- [x] **Sélection des règles** : un interrupteur par famille de règles dans `format_text` et `format_anki_html`, et l'option répétable `--disable <nom>` de la CLI, défauts inchangés — condition préalable à toute interface de préférences côté consommateur

---

## 🟡 Priorité moyenne

### Fiabilité
- [x] **Suite de tests automatisée** : couverture du cœur, des adaptateurs et de la CLI, exécutée sur plusieurs versions de Python
- [ ] **Idempotence garantie** : appliquer le formatage deux fois produit le même résultat, sur tous les adaptateurs

### Élargissement des formats
- [x] **AsciiDoc** : adaptateur gérant blocs littéraux, commentaires et ponctuation des listes
- [x] **Anki** : adaptateur gérant le HTML et les clozes
- [ ] **Markdown** : adaptateur respectant les blocs de code et la syntaxe inline

---

## 🟢 Priorité basse

### Structure du dépôt
- [x] **Documentation publiée** : documentation Antora construite et déployée automatiquement
- [ ] **Gouvernance de contribution** : conditions d'accueil de contributions externes définies
