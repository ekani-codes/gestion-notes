from gestion_notes.__main__ import main


def test_tri_par_nom(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Zoe;18\nAbena;10\n", encoding="utf-8")
    main([str(fichier), "--tri", "nom"])
    lignes = capsys.readouterr().out.splitlines()
    assert "Abena" in lignes[0]
    assert "Zoe" in lignes[1]


def test_tri_par_moyenne_par_defaut(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Zoe;18\nAbena;10\n", encoding="utf-8")
    main([str(fichier)])
    assert "Zoe" in capsys.readouterr().out.splitlines()[0]
