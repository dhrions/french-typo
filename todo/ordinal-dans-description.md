# Pas d'exposant AsciiDoc dans un attribut d'en-tête

**Il pose un exposant dans `:description:`** (relevé le 20/12/2026, `writing-style`, `redaction.adoc`) : `la 2e personne` devient `la 2^e^⍽personne`, alors qu'une valeur d'attribut part telle quelle dans la balise `<meta>`, où `^e^` s'affiche en clair. Le README dit aussi que les attributs `:clé: valeur` sont ignorés : la valeur, elle, est traitée.
