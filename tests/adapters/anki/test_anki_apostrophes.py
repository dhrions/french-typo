from french_typo.adapters.anki.formatter import format_anki_html


def test_on_by_default():
    assert format_anki_html("l'amorce d'{{c1::un}} {{c2::l'x}}") == (
        "l’amorce d’{{c1::un}} {{c2::l’x}}"
    )


def test_switch_off():
    assert format_anki_html("l'amorce", apostrophes_enabled=False) == "l'amorce"


def test_attributes_and_code_untouched():
    src = '<span title="l\'x">l\'a</span> <code>l\'a</code>'
    assert format_anki_html(src) == '<span title="l\'x">l’a</span> <code>l\'a</code>'


def test_quotation_marks_and_entity_untouched():
    assert format_anki_html("'mot' et l&#39;a") == "'mot' et l&#39;a"


def test_idempotent():
    once = format_anki_html("l'{{c1::amorce}} : aujourd'hui, 5 km")
    assert format_anki_html(once) == once
