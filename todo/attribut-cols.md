# Ne pas toucher aux lignes d'attributs de bloc

**Il réécrit une ligne d'attributs de bloc** (relevé le 20/12/2026, `writing-style`, `listes.adoc`) : avec `--nbsp`, `[cols="1h,2,2"]` devient `[cols="1⍽h,2,2"]`, l'unité « h » étant reconnue après le chiffre ; le tableau ne se rend plus. Une ligne qui n'est qu'un `[…]` d'attributs n'est pas de la prose.
