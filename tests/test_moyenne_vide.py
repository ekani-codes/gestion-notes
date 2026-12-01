import pytest

from gestion_notes.notes import moyenne


def test_moyenne_liste_vide():
    with pytest.raises(ValueError, match="liste vide"):
        moyenne([])
