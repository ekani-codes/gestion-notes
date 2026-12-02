from gestion_notes.notes import mention


def test_excellent_a_partir_de_18():
    assert mention(18) == "Excellent"
    assert mention(20) == "Excellent"


def test_tres_bien_sous_18():
    assert mention(17.99) == "Très bien"
