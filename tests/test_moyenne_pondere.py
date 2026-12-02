import pytest

from gestion_notes.notes import moyenne


def test_moyenne_ponderee():
    assert moyenne([10, 20], [1, 3]) == 17.5


def test_sans_coefficients_comportement_inchange():
    assert moyenne([10, 12, 14]) == 12


def test_coefficients_de_longueur_differente():
    with pytest.raises(ValueError, match="autant de coefficients"):
        moyenne([10, 12], [1])
        

def test_coefficients_nuls():
    with pytest.raises(ValueError, match="nulle"):
        moyenne([10, 20], [0, 0])