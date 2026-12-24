# CHANGELOG


## v1.14.2 (2026-12-24)

### 🐛

- 🐛 fix(asciidoc): let a page title spare only the lists right under it
  ([`d100be2`](https://github.com/dhrions/french-typo/commit/d100be2b419dff13ad89bfa7dc0ada311357db12))


## v1.14.1 (2026-12-23)

### 🐛

- 🐛 fix(units): bind a number to a unit of information
  ([`f9e045d`](https://github.com/dhrions/french-typo/commit/f9e045db0e980a8b91798d5c817a325fe692f38c))


## v1.14.0 (2026-12-22)

### Other

- 📝 docs(todo): let --check and --nbsp leave AsciiDoc attribute lines alone
  ([`36f4ca1`](https://github.com/dhrions/french-typo/commit/36f4ca1b9e114e39c21511f11f2c1ef2b1a72409))

- 📝 docs(todo): limit a template page title to the lists right under it
  ([`3c431a6`](https://github.com/dhrions/french-typo/commit/3c431a63f9af80a8712817343e917c2a015bcfa5))

### ✨

- ✨ feat(cli): let --disable attributes leave the attribute entries as written
  ([`092fe16`](https://github.com/dhrions/french-typo/commit/092fe16cf5e2a74c47f19d2161e28c4502151603))

### 🐛

- 🐛 fix(times): leave the positions cited after a source name alone
  ([`9c686b9`](https://github.com/dhrions/french-typo/commit/9c686b95592c70365402488ff16891dcb0003802))

- 🐛 fix(units): bind a number to a duration written in full
  ([`d0a455a`](https://github.com/dhrions/french-typo/commit/d0a455a9cc0fb2f510b8006d5c37aa5b5810b22c))


## v1.13.0 (2026-12-21)

### Other

- 📝 docs(incidents): date the incident title as DD/MM/YYYY
  ([`dc780eb`](https://github.com/dhrions/french-typo/commit/dc780eb7b229e205fce6db2ee22f99e768b0197a))

- 📝 docs: document the apostrophe rule and close the typography coverage milestone
  ([`3129611`](https://github.com/dhrions/french-typo/commit/3129611d9d65eb6075387fb97d342292df90f1a9))

### ✨

- ✨ feat(anki): write a typographic apostrophe between two letters
  ([`f223123`](https://github.com/dhrions/french-typo/commit/f223123d59bdf009b456e992e27f4e7ee6a54cde))


## v1.12.0 (2026-12-21)

### Other

- 📝 docs(incidents): record the list punctuation incident of 21/12/2026
  ([`30d18ba`](https://github.com/dhrions/french-typo/commit/30d18bacacabda6b9c8c73f401770f48619ed403))

- 📝 docs(todo): break down the writing-style conformance milestone
  ([`a5ef644`](https://github.com/dhrions/french-typo/commit/a5ef644234a82d82916741d7357b2b4c31daa372))

- 📝 docs: add a page listing the typography rules the tool applies
  ([`366e1c3`](https://github.com/dhrions/french-typo/commit/366e1c395aad49d2a09861181bb17d1790d20c37))

- 📝 docs: document the dates rule and its --disable name
  ([`089cc39`](https://github.com/dhrions/french-typo/commit/089cc399e80fdc4659833e0e4b58a413430b8230))

- 📝 docs: expand acronyms and split two-idea paragraphs in the README and usage page
  ([`dc6ee72`](https://github.com/dhrions/french-typo/commit/dc6ee7294478db1908b2aa760da4829e58aeeb09))

- 📝 docs: give the README and usage page lists a counted lead-in and a bold key element
  ([`dd52c49`](https://github.com/dhrions/french-typo/commit/dd52c49a0f7b946d77b115fbc51bdaea97accd0e))

### ✨

- ✨ feat(typography): write ISO dates in prose as DD/MM/YYYY and report dates in letters
  ([`ba0b30b`](https://github.com/dhrions/french-typo/commit/ba0b30b6628783b9b0b7a5f41d548efeb5bf9c6a))

- New core rule `format_dates` (switch `format_dates_enabled`, off by default), turned on by the
  AsciiDoc adapter only, off for attribute values and for the date of a journal entry heading;
  `--disable dates` turns it off. Anki is excluded, like the times rule. - Left alone: dates glued
  to letters, digits or path characters (file names, paths, ISO datetimes), a date followed by a
  time, dates inside quotation marks, ISO weeks and ordinal dates, invalid calendar dates. -
  `--check` reports, without rewriting, a date written in letters (`date-in-letters`), outside code,
  quotations, bibliographies and legal text titles; the summary counts each warning rule. - Extract
  the per-line prose formatting (`prose.py`) and the prose line iteration shared by the warnings
  (`prose_lines.py`). - Fix a crash of `--disable times` or `--disable superscripts` on an attribute
  entry: the switch was passed twice to the core engine.


## v1.11.0 (2026-12-21)

### Other

- ♻️ refactor(core): split the nbsp families into a subpackage
  ([`7a3d6fa`](https://github.com/dhrions/french-typo/commit/7a3d6fa3b981d65192488b783ada69ab4be11235))

nbsps.py had reached 222 lines with two families still to come. The families move to thematic
  modules (punctuation, measures, words) and the package __init__ keeps only the family order and
  add_nbsp; every public name is still importable from french_typo.core.rules.nbsps.

- 📝 docs: document rule switches and --disable, close the rule-selection milestone
  ([`287f8d4`](https://github.com/dhrions/french-typo/commit/287f8d46810408eecac8de58339558b9d56b67d1))

### ✨

- ✨ feat(cli): add --disable to switch a typography rule off
  ([`f4c6d6c`](https://github.com/dhrions/french-typo/commit/f4c6d6cb51f6c8462a0d3006fb0f3827bd20f117))

- ✨ feat(core): nbsp between a noun and its roman numeral
  ([`0dc0119`](https://github.com/dhrions/french-typo/commit/0dc0119fa0c311173efb931f08772541866448ab))

New roman_numerals nbsp family, ported from the anki-french-typo add-on: « Louis XIV », « chapitre
  III », « Louis {{c1::XIV}} ». Same noun list and name heuristic as the add-on, with guards it
  lacks: numerals use I, V, X, L only (no « type C », CD, DC, CV, MIX, CDI), a lone L is a size, a
  lone I after a name needs an ordinal suffix (« François Ier », not « Then I »), a lone V or X
  after a sentence's first word is a variable (« Soit X »), and capitalised function words are never
  names (« Au XVIIIe siècle »). On by default, behind the roman_numerals_enabled switch of
  format_text and format_anki_html: on the 4 measured repositories it changes 160 AsciiDoc lines,
  all noun + numeral.

- ✨ feat(core): nbsp between the groups of digits of a number
  ([`b7e2869`](https://github.com/dhrions/french-typo/commit/b7e2869dbbd5881de71cf833e1fdd4839b8f9734))

New digit_groups nbsp family, ported from the anki-french-typo add-on: « 1 000 000 » becomes «
  1&nbsp;000&nbsp;000 ». Stricter than the add-on: the first group has 1 to 3 digits and starts the
  number, so years (« 2026 2027 », « en 2026 100 personnes »), small-number lists, phone numbers and
  identifiers stay apart. On by default, behind the digit_groups_enabled switch of format_text and
  format_anki_html: on the 4 measured repositories it changes 168 AsciiDoc lines, all true
  thousands.

### 🐛

- 🐛 fix(anki): keep the unit nbsp after a cloze
  ([`9005179`](https://github.com/dhrions/french-typo/commit/9005179bee5bc2724f56f61db28d3434bee16b42))

{{c1::5}} km lost its nbsp: the units rule put it after the cloze, then clean_nbsp_after_cloze
  removed it because units were missing from its lookahead. The cleanup now keeps a nbsp before a
  whole unit symbol when the units family is on, and still removes it when the family is off.

- 🐛 fix(anki): never insert a space after a cloze before a unit
  ([`8474077`](https://github.com/dhrions/french-typo/commit/8474077cfffa38d5948b801d69b0a34c9d9bbf25))

The Anki unit rule turned '}}' followed by any of the letters °CkmgLhmin into '}}&nbsp;', inserting
  a space that was not there: {{c1::5}}min became {{c1::5}} min and {{c1::rapide}}ment was cut in
  two. It now only turns an existing space into a nbsp, and only when a whole unit symbol (shared
  with the core units rule as UNIT_SYMBOLS) ends where a measure ends.

- 🐛 fix(core): nbsp after an abbreviation followed by a cloze
  ([`fd24b7e`](https://github.com/dhrions/french-typo/commit/fd24b7ef5de4b6a89cdbd44da899925864505974))

« M. {{c1::Dupont}} » got no nbsp: the lookahead (?=\w) failed on the cloze's opening braces. A
  following {{ is now accepted.

- 🐛 fix(core): no nbsp after an ordinal suffix before punctuation
  ([`f130346`](https://github.com/dhrions/french-typo/commit/f1303469c689264332a558c634cf44c760bd7f84))

« 4<sup>e</sup> , » became « 4<sup>e</sup>&nbsp;, »: the suffix rule turned any following space into
  a nbsp. It now does so only when the word the ordinal binds to follows (a word, a number, a cloze
  or an opening tag), as the add-on already does since its note 1783252411686.

- 🐛 fix(core): stop taking the first letter of a word for an hour or a unit
  ([`ca4f97e`](https://github.com/dhrions/french-typo/commit/ca4f97e49507678daa49e3368b7ec23503dbc13a))

The hours rule (\d+)\s*(h)(\d*) had no boundary: « 3 hommes » and « 1 000 habitants » got a nbsp. «
  h » now has to be followed by its minutes or end the word. The units rule had the same flaw
  through two gaps: an apostrophe ended the unit (« en 1789 l'Assemblée », « 2 s'opposent ») and
  IGNORECASE made « M. Dupont » a metre and « N53M » a measure. It is now case-sensitive (lowercase
  l kept for the litre), refuses an apostrophe after the symbol, and accepts a ² or ³ exponent (« 5
  000 m² »). Currency keeps its nbsp after a multiplier (« 60 M€ », « 1 Md€ »).


## v1.10.0 (2026-12-21)

### Other

- ♻️ refactor(core): split add_nbsp into named rule families
  ([`45d5ab9`](https://github.com/dhrions/french-typo/commit/45d5ab9c2f15c3fb4c4cf658cf39f69dc27d62d0))

- 📝 docs(roadmap): drop off-scope milestones, add writing-style conformance, break down rule
  selection
  ([`d02a164`](https://github.com/dhrions/french-typo/commit/d02a164da4c6e86e3dc93819d008e5f53b2654c4))

### ✨

- ✨ feat(anki): forward rule switches through format_anki_html
  ([`31f90ff`](https://github.com/dhrions/french-typo/commit/31f90ff05a99cb0758b622c82a81227b4ca4cabe))

- ✨ feat(core): let callers switch each typography rule family on or off
  ([`e229211`](https://github.com/dhrions/french-typo/commit/e2292116e1b1d6a17bf6a56e88c8a45758ee84b8))


## v1.9.1 (2026-12-21)

### 🐛

- 🐛 fix(asciidoc): add no punctuation after a list item that ends with a quoted sentence
  ([`6bdc4a3`](https://github.com/dhrions/french-typo/commit/6bdc4a383736ed5299d13bcd07931bdde18a2aa5))


## v1.9.0 (2026-12-21)

### Other

- 📝 docs: document TYP-14, TYP-16 and fixed-template lists, close their TODO tasks
  ([`ea7a60c`](https://github.com/dhrions/french-typo/commit/ea7a60c61e98000cb833439860126763c3c65d86))

### ✨

- ✨ feat(asciidoc): report English terms written in roman in --check mode (TYP-14)
  ([`89dfd75`](https://github.com/dhrions/french-typo/commit/89dfd75d5246a8b95cc9dc6aec92e6c58f66ab9c))

- ✨ feat(typography): write times of day as « 13 h 20 » outside code (TYP-16)
  ([`56c3b28`](https://github.com/dhrions/french-typo/commit/56c3b2840efae842a42ab901db5b9d3db0a64693))

New core rule french_typo/core/rules/times.py, enabled by the AsciiDoc adapter on prose only (inline
  code, blocks, URLs, macro targets and attribute entries stay untouched). Clock notation (13:20,
  08:00, 12:21:46) and the unspaced h notation (13h20, 13H20, 8h00, 2h45min) are rewritten; ratios,
  ports, addresses, datetimes, UTC offsets, invalid values and H:MM:00 are left alone. With --nbsp
  every space of the time is non-breaking. Anki output is deliberately excluded.

### 🐛

- 🐛 fix(asciidoc): leave fixed-template lists, sentence items and nav.adoc unpunctuated (LIS-21,
  LIS-16)
  ([`6afcd41`](https://github.com/dhrions/french-typo/commit/6afcd41c3296fc18c8e0dfc7722ca9ae4b602973))

- Lists with a fixed template keep their items as written (LIS-21): under a "Renvois", "Points
  ouverts" or "Sources" heading, under a dated journal heading in any file, or whose top-level items
  all open on the same bold labels in at least 2 lists of the page. Detection mirrors
  writing-style's check_lists.py, in its own module list_templates.py. - A non-last item that opens
  on an uppercase letter keeps its final period instead of getting ';' (LIS-16: a complete sentence
  ends with '.'). - Antora nav.adoc files are menus: their lists are never punctuated. - A nested
  item or a block delimiter (====, |===...) now ends the item above it, instead of being punctuated
  as its last line ("====." and nested items losing their period).

- 🐛 fix(asciidoc): leave tables, glossed questions and capital-or-digit sentence items unpunctuated
  (LIS-16, LIS-21)
  ([`5dd1495`](https://github.com/dhrions/french-typo/commit/5dd149561124281187a0e3bb4c349eada8c6c1bb))

- List items inside a table (|===, ,===, :===, !===, nested included) are not punctuated:
  check_lists.py skips table content. - A question followed by a gloss, "... ? (libre)", ends as a
  question and is left alone (check_lists.py QUESTION_GLOSS). - A non-last item keeps its final
  period unless it opens on a lowercase letter, exactly check_lists.py's test: digits, emoji and
  anchors count as sentence openings. - A constrained single-star label, *Passage*, counts as a bold
  label when spotting repeated card templates. - Template section headings (Renvois, Points ouverts,
  Sources) match in any case: "= Les sources".

- 🐛 fix(asciidoc): skip quotations and bibliographic entries in the TYP-14 check
  ([`ba167f1`](https://github.com/dhrions/french-typo/commit/ba167f120fc78ba82e54d91fa5d89ff96351685e))


## v1.8.1 (2026-12-20)

### Other

- 📝 docs(todo): record three false positives seen while checking writing-style
  ([`91d3fde`](https://github.com/dhrions/french-typo/commit/91d3fdec86b7cf0d1f98c0fd8801ada399a0b598))

### 🐛

- 🐛 fix(asciidoc): leave block attributes, rule identifiers and template markers alone
  ([`4581de3`](https://github.com/dhrions/french-typo/commit/4581de3fdb1d9f8af3b6a4f0be25da975e28ae03))

- block attribute lines ([cols="1h,2,2"]) are not prose - no ordinal superscript in an attribute
  value (:description:) - a unit followed by a hyphen and a digit is an identifier (61 L-16) - ‹ ›
  are quotes only when spaced; ‹concept› is a template marker - multi-line list items keep their
  indentation and are punctuated on their last line - TODO: remove the delivered items and their
  annexes


## v1.8.0 (2026-12-20)

### Other

- 📝 docs(todo): list items wrapped over several lines get broken by the list punctuation
  ([`93224ad`](https://github.com/dhrions/french-typo/commit/93224ad111cdd52bd84b66953c13c339db056ad3))

- 📝 docs(todo): migrate TODO.md to the one-line-per-task index with todo/ annexes
  ([`de1d6ba`](https://github.com/dhrions/french-typo/commit/de1d6baf149fbc96635b20e6ee67dbac677b54ff))

- 📝 docs(todo): note a second occurrence of the stripped non-breaking spaces
  ([`95ae608`](https://github.com/dhrions/french-typo/commit/95ae6085a0cbe1b17c17174dd99192219c5b8c35))

- 📝 docs(todo): note that nbsp are stripped from AsciiDoc without --nbsp
  ([`30386f0`](https://github.com/dhrions/french-typo/commit/30386f0b709a9ee4bb01d757388b82f9c4e50578))

- 📝 docs(todo): record the ordinal in commit hashes and the punctuation of journal entries
  ([`0608753`](https://github.com/dhrions/french-typo/commit/06087539239a935848f16dfe9112cd3f388fd6f4))

- 📝 docs: note that list indentation is lost even with --no-list-punctuation
  ([`49b5fe3`](https://github.com/dhrions/french-typo/commit/49b5fe335eed9f1e749393750264ddc0556e34ce))

- 📝 Log what stops french-typo from checking writing-style's pages
  ([`68a357f`](https://github.com/dhrions/french-typo/commit/68a357fad746f8b01980dc58e167fb8eb718a9d7))

- 📝 TODO: convert and check times as 13 h 20 (TYP-16)
  ([`e30b642`](https://github.com/dhrions/french-typo/commit/e30b6423177cca92225c453fb3fa709905f65b88))

- 📝 TODO: the check mode should also flag English terms set in roman (TYP-14)
  ([`c68b625`](https://github.com/dhrions/french-typo/commit/c68b6257829d506c7c3ad66d3a1b341806fea836))

- 🔧 ci: resync docs workflow and drop .repo-meta.json
  ([`3a82a5b`](https://github.com/dhrions/french-typo/commit/3a82a5b17a08115ae3414928de24649b1d058369))

### ✨

- ✨ feat(asciidoc): add a --check mode and stop rewriting what writing-style keeps
  ([`bec5de4`](https://github.com/dhrions/french-typo/commit/bec5de406cdc8351b3d0059d86c85f279c9a968b))

- --check lists discrepancies (file, line, before/after) without writing, exits 1 if any - existing
  non-breaking spaces are kept, with or without --nbsp - inline code and +literal+ passthroughs are
  never touched - no ordinal superscript at the end of an alphanumeric word (commit hashes) - drop
  the frozen 1.0.0 version from the README header and badge - TODO: remove the delivered items and
  their annexes


## v1.7.1 (2026-11-03)

### 🐛

- 🐛 fix(useless-spaces): keep the space before a dotted name such as .claude/ or .gitignore
  ([`717a1b4`](https://github.com/dhrions/french-typo/commit/717a1b4ff8f795170a92a6ff2a995fa810f945eb))


## v1.7.0 (2026-11-01)

### Other

- 📝 docs(asciidoc): document protected spans, AsciiDoc ordinals and --no-list-punctuation
  ([`eceea23`](https://github.com/dhrions/french-typo/commit/eceea23ce89cae0506b86036c25462dd8bcbab24))

- 📝 docs(todo): purge items checked more than 30 days ago
  ([`b095ebb`](https://github.com/dhrions/french-typo/commit/b095ebbdfa09b87e24713ed41fc03644d526ea47))

- 📝 docs: rewrite the TL;DR in the paragraph format
  ([`90ea6b5`](https://github.com/dhrions/french-typo/commit/90ea6b509a0fb0f2506f50ee8d02fe2b27a04cad))

- 🔧 chore(git): stop tracking generated egg-info (already gitignored)
  ([`4f0a68a`](https://github.com/dhrions/french-typo/commit/4f0a68a0af78be62eeb21f75b0cc49b2853574d0))

### ✨

- ✨ feat(asciidoc): protect non-prose spans and add --no-list-punctuation
  ([`e4c296b`](https://github.com/dhrions/french-typo/commit/e4c296bb7ac26cbb922d485a5ea0146b2e6da79f))

Fixes found by running --nbsp on notes-videos (2026-11-01): - formulas (stem:[...], latexmath:[...],
  ++++ blocks), URLs, macro targets, inline code and cross references are no longer touched by the
  rules (a YouTube id "...Ee6hI" was split as "6 h", breaking the link); - ordinals are written with
  AsciiDoc superscript (1^er^) instead of HTML <sup>, which Asciidoctor displays verbatim; - a list
  item ending with ':', '?', '!' or '…' keeps its punctuation (no more "cadre :." or "possibilité
  ?.").

New --no-list-punctuation option to leave list item endings alone.


## v1.6.1 (2026-10-14)

### Other

- 🔧 chore: retire french_typo.egg-info/ du suivi git
  ([`f8566d7`](https://github.com/dhrions/french-typo/commit/f8566d77634ba3d979780e26e9b763416b1e6b72))

Artefact régénéré à chaque pip install -e (pip build editable) : sa présence en tracké faisait
  dériver silencieusement des métadonnées (version 1.1.0 restée figée alors que pyproject.toml était
  à 1.5.0) sans qu'aucun commit ne le mette à jour explicitement.

### 🐛

- 🐛 fix(formatter): never apply the typography rules inside HTML tag attributes
  ([`766d22c`](https://github.com/dhrions/french-typo/commit/766d22c13cb71ac0ec68a28765a043e33bdc7391))

The ordinal rule rewrote hexadecimal file names in src: « paste-…933d.jpg » became «
  paste-…933<sup>d</sup>.jpg », an image lost. format_text now masks each attribute block behind a
  private-use sentinel and restores it untouched; the tag name stays visible. 165 Anki notes were
  found with damaged attributes on 2026-10-14 (src, style, href).


## v1.6.0 (2026-09-01)

### ✨

- ✨ feat(formatter): rend format_sup_numbers optionnel dans format_text()
  ([`9cde8a9`](https://github.com/dhrions/french-typo/commit/9cde8a99b9573945821f6e2a77ae69ec5e27cafd))

Ajoute format_sup_numbers_enabled (défaut True, comportement inchangé pour les appelants existants).
  Nécessaire pour qu'un consommateur (panneau de préférences anki-french-typo) puisse réellement
  désactiver le formatage des ordinaux/n° en exposant — jusqu'ici appliqué sans condition,
  indépendamment de tout choix côté appelant.


## v1.5.0 (2026-09-01)

### ✨

- ✨ feat(nbsps): ajoute les guillemets simples ‹ › dans le core
  ([`1533104`](https://github.com/dhrions/french-typo/commit/15331041e251f9e126f9d5a71996422ca45205dc))

Même traitement que « » (espace insécable, idempotence). Rapatrie ici l'implémentation faite par
  erreur dans anki-french-typo (rules.py), qui n'avait rien de spécifique à Anki.


## v1.4.0 (2026-09-01)

### Other

- 🎨 chore(icon): retouche l'icône french-typo à partir d'anki-french-typo sans l'étoile
  ([`cf4958f`](https://github.com/dhrions/french-typo/commit/cf4958f605efb848559baa40b73b5069990e2313))

### ✨

- ✨ feat(nbsps): ajoute l'espace insécable après les abréviations usuelles
  ([`2b4ed0e`](https://github.com/dhrions/french-typo/commit/2b4ed0e6163695b0a3dbd2e5ec092ce9cfd32cfe))

Traite M., MM., Mme(s), Mlle(s), Dr, Pr, St/Ste, Cie et Éts : le nbsp est inséré dès que
  l'abréviation est suivie d'un mot, pour éviter qu'elle ne reste seule en fin de ligne. Règle
  placée dans le core (typographie française générique, sans rien de spécifique à Anki ou AsciiDoc).


## v1.3.1 (2026-08-14)

### Other

- 🎨 chore(icon): régénère l'icône french-typo avec le T et le drapeau français
  ([`8216843`](https://github.com/dhrions/french-typo/commit/82168432fee4489dfb201a6269996d133ec7e4bc))

Reprend le T violet de anki-french-typo.png en satellite, ajoute la pastille drapeau français et un
  texte avec guillemets « » pour mieux évoquer la typographie française.

### 🐛

- 🐛 fix(docs): affiche l'illustration du dépôt dans README et index Antora
  ([`5ea84a2`](https://github.com/dhrions/french-typo/commit/5ea84a21f9f62ababdf7f60c57c4a2b1bce809bb))

Le symlink docs/modules/ROOT/images/ et la ligne image:: manquaient depuis la génération de l'icône,
  donc rien n'était jamais déployé.


## v1.3.0 (2026-08-11)

### Other

- 📝 docs: documente --nbsp et le comportement réel de l'adaptateur AsciiDoc
  ([`0fc6bad`](https://github.com/dhrions/french-typo/commit/0fc6bad1d144d001774ec7bbf99bf786ef979d3d))

La CLI n'expliquait pas le flag --nbsp. La section AsciiDoc ne mentionnait ni la protection des
  marqueurs structurels (titres, attributs, chemins relatifs, URL) ni le fait que la sortie est le
  vrai caractère U+00A0 et non l'entité HTML &nbsp; (réservée à l'adaptateur Anki) — cf. commit
  1d1cffc.

### ✨

- ✨ feat(icon): ajoute l'icône french-typo sous program-icon v13
  ([`61b17bb`](https://github.com/dhrions/french-typo/commit/61b17bbe50a8f5a2cb95d0828b29cd47a28e0146))


## v1.2.3 (2026-08-11)

### 🐛

- 🐛 fix(asciidoc): corrige 4 corruptions et sort un vrai U+00A0
  ([`1d1cffc`](https://github.com/dhrions/french-typo/commit/1d1cffcdf8eb636eb76ba6aec4f3d58cae2d9177))

Trouvés en conditions réelles sur le corpus de general-knowledge :

- core/rules/nbsps.py : la règle '=' matchait aussi le marqueur de titre AsciiDoc (= Titre, ==
  Sous-titre...), pas seulement le signe mathématique. Exclut désormais le cas où tout ce qui
  précède le '=' sur la ligne n'est que d'autres '='. - core/rules/useless_spaces.py : la
  suppression d'espace avant un point cassait les chemins relatifs (:imagesdir: ./images ->
  :imagesdir:./images). Exclut le point suivi de '/'. - core/rules/nbsps.py : la règle '%' cassait
  les URL-encodings (%C3%A9nie -> %C3&nbsp;%A9nie). Exclut tout '%' suivi de deux caractères
  hexadécimaux, quel que soit ce qui précède le chiffre. - adapters/asciidoc/rules.py, formatter.py
  : la ponctuation de fin de liste ne reconnaissait pas '&nbsp;' comme une espace lors du nettoyage,
  produisant un doublon ('mot&nbsp; ;'). Le add_nbsp est maintenant propagé pour ponctuer avec la
  bonne espace directement.

Change aussi la sortie de l'adaptateur AsciiDoc : écrit le vrai caractère U+00A0 plutôt que l'entité
  '&nbsp;' (pensée pour du HTML, toujours utilisée telle quelle par l'adaptateur Anki). Lit aussi
  bien l'une que l'autre en entrée pour rester idempotent sur un fichier déjà formaté par une
  version antérieure de l'outil.

56 tests existants toujours au vert ; testé en conditions réelles sur les 35 fichiers .adoc de
  content/modules/ de general-knowledge (build Antora sans warning après coup).


## v1.2.2 (2026-07-29)

### 🐛

- 🐛 fix(ci): aligne docs.yml sur le canonique et fiabilise le déploiement
  ([`59da5d9`](https://github.com/dhrions/french-typo/commit/59da5d93cf51139e6a81b38279014a2831125cc9))

Trois suppositions du workflow sont remplacées par des vérifications :

- le dossier de build portait le nom du dépôt, alors qu'il porte celui du composant Antora — il est
  désormais lu dans docs/antora.yml ; - le `rm -rf` précédait la copie : un build absent ou mal
  nommé vidait la doc en ligne puis échouait. Un garde-fou vérifie avant de détruire ; - la page
  d'accueil redirigeait vers un « main/ » codé en dur, lien mort sur tout dépôt dont la branche
  n'est pas main. La redirection n'est posée que si Antora n'a pas produit d'index à la racine, et
  vers la version réellement construite.

Le fichier est maintenant identique dans tous les dépôts du parc, à la variable REPO près.

Norme : repos-meta, docs-repos/.../archetype-workflow-docs.adoc


## v1.2.1 (2026-07-27)

### 🐛

- 🐛 fix(ci): ne publier sur PyPI que si semantic-release a réellement bumpé
  ([`fd5d83a`](https://github.com/dhrions/french-typo/commit/fd5d83a585972aaacdad2ad0a7e36a607ce87e6f))

Les jobs Release des commits docs-only (📚, 🗺️ — non mappés dans commit_parser_options) échouaient
  systématiquement (runs #4, #5 sur GitHub Actions) : Build package et Publish to PyPI s'exécutaient
  sans condition, re-uploadant le wheel de la version déjà publiée. PyPI refuse tout re-upload d'un
  fichier de version existante -> échec de 'Publish to PyPI' à chaque commit sans bump.

Ajout d'une étape 'Determine next version' qui compare 'semantic-release version
  --print-last-released' et '--print' (stdout uniquement, le message informatif de psr va sur stderr
  — vérifié localement) pour déterminer si un nouveau tag serait créé. Semantic Release, Build
  package et Publish to PyPI sont maintenant conditionnés sur ce résultat.

Vérifié localement : sur l'état actuel (1.2.0 déjà publié, aucun commit de bump depuis), le script
  produit released=false comme attendu.


## v1.2.0 (2026-07-27)

### Other

- ✅ test(anki): fiabiliser le point d'entrée format_anki_html
  ([`b218b83`](https://github.com/dhrions/french-typo/commit/b218b83ccea5afe3f69f9857cfa35bd86ab67638))

Troisième volet du jalon roadmap 'source unique des règles typographiques'. format_anki_html() — le
  point d'entrée censé être LE point de composition core + règles Anki — n'avait aucun test :
  impossible de vérifier que l'assemblage (core -> nettoyage core -> règles Anki -> dédoublonnage ->
  nettoyage HTML/cloze) ne produisait pas d'artefact.

Ajouté : - Cas bout-en-bout repris de anki_french_typo/tests/test_formatter.py - Test d'idempotence
  explicite (objectif ROADMAP.md 'Idempotence garantie'), sur guillemets, unités, ordinaux, cloze et
  balises HTML - Test de composition cloze + guillemets + ordinal ensemble

Confronté manuellement aux fixtures de anki-french-typo/tests/ (lecture seule) pour vérifier
  l'équivalence de comportement.

56 tests verts.

- 📚 docs: corriger convention émojis dans nav et pages, ajouter workflow déploiement
  ([`c6677cc`](https://github.com/dhrions/french-typo/commit/c6677cc9ba478df87018baf59004b5dda9e291fe))

- nav.adoc : déplacer émojis à l'intérieur des xref labels (Antora supprime orphelins) — pattern :
  xref:page.adoc[🏠 Label] au lieu de 🏠 xref:... - installation.adoc, usage.adoc, workflows.adoc,
  semantic-release.adoc : ajouter émojis aux titres H2 pour cohérence interne avec README -
  .gitea/workflows/docs.yml : créer le workflow de build + déploiement Antora sur docs.dhrions.fr,
  plus trigger cross-repo de régénération de l'index repos-meta (via REPOS_META_DISPATCH_TOKEN)

- 🔥 refactor: supprimer l'add-on Anki legacy format_anki_notes/
  ([`0d96468`](https://github.com/dhrions/french-typo/commit/0d964681089ebb57504a6c817f2db643135c4811))

Supplanté par le dépôt autonome anki-french-typo, qui consomme french-typo depuis PyPI et fournit
  une UI complète (éditeur, navigateur, réviseur). Le legacy n'avait plus de commit fonctionnel
  depuis le 2026-01-03, soit deux jours avant le premier commit d'anki-french-typo.

Supprimés : - format_anki_notes/ (add-on legacy et ses 10 modules) - tests/format_anki_notes/,
  tests/test_format_anki_notes.py, tests/test_logger.py - tests/conftest.py (stub aqt : plus aucun
  test ne dépend d'Anki) - meta.json (manifeste de l'add-on legacy)

Conservé : french_typo/adapters/anki/, l'adaptateur du moteur, consommé par anki-french-typo.

Le dépôt ne contient plus que le moteur et sa CLI — plus aucune dépendance à aqt, y compris en test.
  36 tests verts.

- 🗺️ docs: ajouter ROADMAP.md et les renvois depuis README et index Antora
  ([`892cf47`](https://github.com/dhrions/french-typo/commit/892cf47f9667440d1d2b79a38465c53637716e5e))

Feuille de route au niveau jalon (charte conventions-suivi-taches.adoc) : positionnement du moteur
  comme source unique des règles, complétion de la typographie française, élargissement des formats,
  extensibilité long terme.

README.adoc et docs/.../index.adoc y renvoient par un lien, sans recopier la feuille de route
  (source unique).

- 🗺️ docs: cocher le jalon 'source unique des règles typographiques'
  ([`3ad70c5`](https://github.com/dhrions/french-typo/commit/3ad70c58e21a8ce7d49a70fe6c14301c0b591b2d))

Atteint côté moteur : catégorie de nettoyage nbsp ajoutée, règles HTML manquantes complétées dans
  l'adaptateur Anki, point d'entrée format_anki_html testé et idempotent. Le moteur ne force plus
  aucun consommateur à réimplémenter ces règles localement — commits 8757b22, 9915112, b218b83.

### ✨

- ✨ feat(anki): compléter les règles HTML-spécifiques manquantes
  ([`9915112`](https://github.com/dhrions/french-typo/commit/991511210697ed55cdd6cda54ff417c4b171f0d2))

Deuxième volet du jalon roadmap 'source unique des règles typographiques'. Deux capacités manquaient
  dans l'adaptateur Anki, forçant une réimplémentation côté add-on (anki_french_typo/rules.py) :

- Ponctuation collée sans espace à une balise fermante (</b>: -> </b>&nbsp;:) — le core ne gère que
  le cas avec espace - Nettoyage des nbsp mal placés après une balise HTML fermante ou après une
  cloze }} — le moteur ne savait qu'ajouter du nbsp, jamais en corriger un mal placé dans ce
  contexte

nbsp_before_punctuation_after_tag, clean_nbsp_after_html_tags et clean_nbsp_after_cloze rejoignent
  format_anki_specific_rules(), dans l'ordre validé par l'add-on (ajout -> dédoublonnage ->
  nettoyage).

tests/adapters/anki/test_rules.py était vide malgré son nom — comblé.

- ✨ feat(core): ajouter une catégorie de règles de nettoyage nbsp
  ([`8757b22`](https://github.com/dhrions/french-typo/commit/8757b22d5bc73ebe2879e448843402e7f318db7a))

Le moteur ne savait qu'ajouter du nbsp (add_nbsp) ou tout supprimer (remove_all_nbsp) — rien pour
  corriger un nbsp mal placé après une virgule ou en début de ligne. C'était l'une des deux lacunes
  empêchant le jalon roadmap 'source unique des règles typographiques' : l'add-on Anki avait dû
  écrire cette catégorie lui-même (anki_french_typo/rules.py).

Ajouté : - french_typo/core/rules/nbsp_cleanup.py : clean_nbsp_after_comma, clean_leading_nbsp -
  Composées dans format_text(), après add_nbsp, sous le même flag add_nbsp_enabled

Corrigé au passage : add_nbsp() sur les guillemets n'était pas idempotent (ré-appliquer le formatage
  doublait le nbsp autour de « »). Ajout des gardes négatives déjà présentes côté add-on.


## v1.1.0 (2026-07-27)

### Other

- Ci: publish to PyPI via trusted publishing on release
  ([`3ed91e5`](https://github.com/dhrions/french-typo/commit/3ed91e5169cdb8ce76bbe5768b11f3754d3b1f06))

- Refactor: dedupe ordinal-suffix nbsp regex between core and anki adapter
  ([`d897eb1`](https://github.com/dhrions/french-typo/commit/d897eb15909b171f4be3150c7c636b883e4cdc8e))

- ♻️ refactor(core,anki): dédupliquer, supprimer le code mort, séparer l'I/O
  ([`8339a1d`](https://github.com/dhrions/french-typo/commit/8339a1daac3f723f552c8fa3e769646c20a39ab0))

- format_anki_notes/format_note.py : factorise la boucle de formatage de champs dupliquée entre
  editor/format.py et browser/format.py - supprime french_typo/core/profiles.py (TypoProfile),
  orphelin : importé nulle part, jamais utilisé par format_text() - supprime l'import mort 'from aqt
  import mw' dans editor/button.py - french_typo/adapters/asciidoc/formatter.py : extrait
  _format_lines(), fonction pure de transformation, de format_asciidoc_file() qui ne gère plus que
  la lecture/écriture fichier - french_typo/core/rules/units.py : factorise
  normalize_km/normalize_kg en une table UNITS itérée par normalize_simple_units()

- ✅ test: réécrire les tests obsolètes, ajouter cli/logger/core_formatter
  ([`b03d77f`](https://github.com/dhrions/french-typo/commit/b03d77fc46ee2527e4a29849de21f5addeca89dd))

- tests/conftest.py : stub léger du module aqt (MagicMock, mw=None comme le vrai module avant init
  Anki) quand l'add-on Anki n'est pas installé, pour que la suite se collecte en CI sans dépendance
  lourde à 'anki'/'aqt' - ajout de pytest-mock (dev extra) requis par les tests utilisant 'mocker' -
  réécriture complète des 5 fichiers de test entièrement commentés (test_browser_format.py,
  test_browser_menu.py, test_editor_button.py, test_editor_format.py, test_format_anki_notes.py),
  désynchronisés du code actuel (messages d'erreur, signatures) : plus de couverture fictive -
  tests/test_cli.py : --version, fichier unique, mode répertoire, chemin invalide (aucun test
  n'existait pour l'entrypoint packagé) - tests/test_logger.py : le mock PermissionError/os.makedirs
  ne pouvait jamais s'exécuter (mw valait None) ; réécrit en 3 tests couvrant StreamHandler (mw
  absent), FileHandler (mw disponible) et le fallback PermissionError réellement atteint -
  tests/core/test_core_formatter.py (vide) : couvre format_text() et le flag add_nbsp_enabled

Suite complète vérifiée verte (53 tests) avec et sans Anki réel installé (env/ local vs stub aqt).

- 💄 docs(readme): mettre à jour la version, ajouter TL;DR et émojis
  ([`462663d`](https://github.com/dhrions/french-typo/commit/462663d10ffe50f843bf4d795f3b13c32e4641c8))

- version 0.2.0 -> 1.0.0 (en-tête, ligne de révision, badge) - ajout du bloc ⚡ TL;DR après les
  badges - émoji sur chaque titre de section et chaque élément de liste - ✔️ -> ✅ (pool canon de la
  charte pour Fonctionnalités) - suppression de la section 'Profils disponibles' : documentait une
  API profile=TypoProfile.* qui n'existe pas dans format_text() (dead code, cf. suppression de
  l'import TypoProfile dans core/formatter.py) - exemple d'usage bibliothèque corrigé pour refléter
  la signature réelle de format_text(text, add_nbsp_enabled=...)

- 📋 Cocher les items traités du TODO.md (full-review 2026-07-27)
  ([`240ee12`](https://github.com/dhrions/french-typo/commit/240ee12373e2444d89daf9c6e2df5a2349b9e2f8))

- 📝 docs(antora): créer la structure de documentation Antora
  ([`abdc085`](https://github.com/dhrions/french-typo/commit/abdc085ea08b5b76e48b06b8cee24ae49ac9162e))

- .repo-meta.json (dépôt personnel maintenu, migration décentralisée) - docs/antora.yml,
  docs/antora-playbook.yml, docs/modules/ROOT/nav.adoc - socle obligatoire (archétype 🛠️ Projet
  applicatif) : index.adoc, installation.adoc, usage.adoc - pages conditionnelles : workflows.adoc,
  semantic-release.adoc

Le contenu usage.adoc corrige au passage un exemple obsolète du README (l'API
  'profile=TypoProfile.ANKI' documentée n'existe plus dans format_text ; TypoProfile n'est utilisé
  par aucun code du dépôt).

### ✨

- ✨ deps(dev): déclarer l'extra dev (pytest, python-semantic-release)
  ([`44d8248`](https://github.com/dhrions/french-typo/commit/44d82487d3292a2a68128fda5e5b48d068308af5))

- pyproject.toml n'exposait aucun extra dev alors que .github/workflows/tests.yml installe déjà 'pip
  install -e ".[dev]"' -> extra inexistant, install en échec - pytest était utilisé
  (tests/test_formatter.py) sans être déclaré nulle part - python-semantic-release borné >=9,<10,
  identique au workflow de release

pip-audit exécuté sur l'environnement du projet : aucune vulnérabilité actionnable sur les
  dépendances déclarées (click reste non borné en haut, les CVE trouvées concernent des versions
  anciennes déjà couvertes par la plage >=8.0 avec résolution vers une version patchée).

### 🐛

- 🐛 fix(release): corriger semantic-release et gater la release par les tests
  ([`4bc122b`](https://github.com/dhrions/french-typo/commit/4bc122b8c1a152f10113b83ccfb5bce89161bc45))

- commit_parser: angular -> emoji (les commits gitmoji n'étaient jamais détectés par le parser
  angular, releases vertes sans tag) - ajout de version_variables, commit_parser_options,
  commit_message [skip ci] - job release gaté par needs: test - python-semantic-release borné à
  >=9,<10 dans le workflow - ajout de __version__ et --version au CLI - préfixe ❌ sur le message
  d'erreur CLI


## v1.0.0 (2026-07-09)

### Other

- 1.0.0
  ([`dcc1c89`](https://github.com/dhrions/french-typo/commit/dcc1c89499e0327c61cea04cdd8ebff49bea623b))

Automatically generated by python-semantic-release

- Ci: add semantic-release configuration [skip ci]
  ([`7582cb1`](https://github.com/dhrions/french-typo/commit/7582cb10c161364e9482b7dfa2faec0a418f59e1))

- Fix: add package __init__.py exporting format_text
  ([`c43c1e8`](https://github.com/dhrions/french-typo/commit/c43c1e86b0924f70c4d384a6fa6ece88d528fc2a))

Le dossier french_typo/ n'avait pas de __init__.py racine : le paquet était donc résolu comme un
  namespace package (sans __file__), et `from french_typo import format_text` échouait avec
  "ImportError: cannot import name 'format_text' from 'french_typo' (unknown location)".

Ajoute le __init__.py racine qui ré-exporte format_text depuis french_typo.core.formatter.

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>

- 💩 Add code
  ([`07c4e06`](https://github.com/dhrions/french-typo/commit/07c4e06cb252f247147aebc90a52136e555b0fb7))

### ✨

- ✨ Add a rule
  ([`7ec6771`](https://github.com/dhrions/french-typo/commit/7ec677108833bc69a5ce9e31fdbfe7ebb5d8c88b))

- ✨ Add a rule
  ([`8eaaffb`](https://github.com/dhrions/french-typo/commit/8eaaffbca7ee8703592653b6a093cfcb0e1eeab2))

- ✨ Add rule for lists
  ([`b273b75`](https://github.com/dhrions/french-typo/commit/b273b752bbdd97885789405f00d5af0d0b40ddbd))

- ✨ Improve
  ([`e4ffd86`](https://github.com/dhrions/french-typo/commit/e4ffd86e15d060f5a9ad424bc1766c144b24e45e))

- ✨ Improve
  ([`c8a52f7`](https://github.com/dhrions/french-typo/commit/c8a52f708517aaaa665e9fbdc8cbbb8412058aec))

### 🐛

- 🐛 Fix
  ([`30b46a7`](https://github.com/dhrions/french-typo/commit/30b46a7884af5ce8e1ab1f47e6e2837ed1500fa6))


## v0.2.0 (2026-01-03)

### Other

- ✅ Add test
  ([`822b167`](https://github.com/dhrions/french-typo/commit/822b1670296b8c88b1910daca8788e780c0e804e))

- ✅ Add test
  ([`3661f36`](https://github.com/dhrions/french-typo/commit/3661f36ef8ba45d46fcb6828481a67258d2a0e9e))

- ✅ Add test for logger
  ([`338b019`](https://github.com/dhrions/french-typo/commit/338b0195240f724ecc71f2a20d95d7b12c8acaca))

- ✅ Add test for main
  ([`54e4c09`](https://github.com/dhrions/french-typo/commit/54e4c09a1736207a30f03a883c26ea5b8d04e551))

- ✅ Add tests
  ([`3449ac1`](https://github.com/dhrions/french-typo/commit/3449ac193a56e243ff0b852994028f9b9e223dbe))

- ✏️ Fix
  ([`4552889`](https://github.com/dhrions/french-typo/commit/4552889087e893547a534f00d95c0ede99d8048d))

- ✏️ Fix
  ([`0e42fc7`](https://github.com/dhrions/french-typo/commit/0e42fc75efc4ab846df9fb2941485847b10e7147))

- 🎨 Format code
  ([`3921f59`](https://github.com/dhrions/french-typo/commit/3921f597dbc0c3536073a22b43ba0143b84c49d4))

- 🎨 Format module
  ([`31d19b7`](https://github.com/dhrions/french-typo/commit/31d19b7671f5b6e30caf05cbf5a3a3b119bf0429))

- 💡 Improve docstring
  ([`0b06dbc`](https://github.com/dhrions/french-typo/commit/0b06dbc5e1281b15349b74fcebb046d4272894aa))

- 💩 ✅ Add tests to implement correctly
  ([`8ab86d4`](https://github.com/dhrions/french-typo/commit/8ab86d4ebcab2bbd5327e47a0b29669f517705f1))

- 📝 Update doc
  ([`89cb2c1`](https://github.com/dhrions/french-typo/commit/89cb2c12820de23d75cf746744f4a49a7fd9c164))

- 🔥 Remove bad rule
  ([`f84c7df`](https://github.com/dhrions/french-typo/commit/f84c7df2fce392bd971dbe7c67169ed3cabd725c))

- 🔥 Remove code
  ([`b9c1c77`](https://github.com/dhrions/french-typo/commit/b9c1c77a8651e63749f238d7d928ed849b9f1d1f))

- 🔥 Remove file
  ([`c1783f2`](https://github.com/dhrions/french-typo/commit/c1783f2f731d81dc78720f0229bc38977f702c6b))

- 🔥 Remove some rules
  ([`970d96c`](https://github.com/dhrions/french-typo/commit/970d96ca7c86e54b1e3557186cb827cc78c8ce30))

- 🔧 Update gitignore
  ([`91cd6d3`](https://github.com/dhrions/french-typo/commit/91cd6d33ce082e85dd774ba5d9ccedfb1eb8e65b))

### ✨

- ✨ Add management of Anki rules
  ([`5104877`](https://github.com/dhrions/french-typo/commit/510487758c5da7944f6f033a716acef0efd64ed9))

- ✨ Enhance to manage a case
  ([`521613b`](https://github.com/dhrions/french-typo/commit/521613bbaa52ca43f7111c85f25bca03fa7a2954))

- ✨ Enhance to manage a case
  ([`4f706ec`](https://github.com/dhrions/french-typo/commit/4f706ec68328020d24ba7699701cfd5d9758e763))

- ✨ Improve script
  ([`84fb286`](https://github.com/dhrions/french-typo/commit/84fb2866a1ce0f62c86e0a45b13120b8f393dfa0))

### 🐛

- 🐛 Fix
  ([`2fe4253`](https://github.com/dhrions/french-typo/commit/2fe4253c6295009e8b1187cc68961154dc4f901d))


## v0.1.0 (2025-08-26)

### Other

- Initial commit
  ([`fbfae6a`](https://github.com/dhrions/french-typo/commit/fbfae6a814d6ad0b67cec387b1dd44354af6d455))

- 🏗️ Improve architecture
  ([`64c98b9`](https://github.com/dhrions/french-typo/commit/64c98b98388816d387be78218d73366ca73297b2))

- 📝 Add changelog
  ([`72aacf9`](https://github.com/dhrions/french-typo/commit/72aacf9cfcaf4eb62b42e3268344b0a3e705f240))

- 📝 Add README.adoc
  ([`2b87faf`](https://github.com/dhrions/french-typo/commit/2b87fafb15d49553a8ab4c3782cd39fc55de41f0))

- 📝 Update
  ([`c031d1e`](https://github.com/dhrions/french-typo/commit/c031d1efea96946c63633bd07a6ddea321c5e11b))

- 📝 Update
  ([`a1c191d`](https://github.com/dhrions/french-typo/commit/a1c191d8080fc16f02e00957f0ef0081ff9f5edc))

- 📝 Update doc
  ([`55d776c`](https://github.com/dhrions/french-typo/commit/55d776ca10276cae01bf4118602e777e7039617e))

- 🔥 Remove file
  ([`0f7d942`](https://github.com/dhrions/french-typo/commit/0f7d94245ff0f4f14ce02f27ce86e94b79b60c93))

- 🔧 Add requirements.txt
  ([`3f9ed71`](https://github.com/dhrions/french-typo/commit/3f9ed711081d9a4496880197635f58460cb8ea61))

- 🔧 Update gitignore
  ([`7e3ba2e`](https://github.com/dhrions/french-typo/commit/7e3ba2edfebba9c7b55576c4f09893ba8ef50279))

- 🔧 Update gitignore
  ([`dbc5d06`](https://github.com/dhrions/french-typo/commit/dbc5d0673474c9198d8d949ff8fd0044c15553f5))

- 🔧 Update meta.json
  ([`ea0cb31`](https://github.com/dhrions/french-typo/commit/ea0cb31173bf75bf1e18471999c6be5e3eb9a361))

- 🚚 Copy code from other folder
  ([`41a8363`](https://github.com/dhrions/french-typo/commit/41a8363fe68928e6f5a7dc8f1a256051579880c8))

### ✨

- ✨ Enhance management of nbsps
  ([`72483ef`](https://github.com/dhrions/french-typo/commit/72483ef5511f44e9d39f05215b2facc4fe67c589))
