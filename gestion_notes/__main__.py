python - <<'EOF'
from pathlib import Path

path = Path("gestion_notes/__main__.py")
text = path.read_text(encoding="utf-8")

marker = "    args = parser.parse_args(argv)"
if marker in text:
    head, tail = text.split(marker, 1)
    export_idx = tail.find("    if args.export:")
    if export_idx != -1:
        body = """
    etudiants = lire_csv(args.fichier)
    for nom in [n for n, notes in etudiants.items() if not notes]:
        print(f"Avertissement : {nom} n'a aucune note, il est ignoré", file=sys.stderr)
        del etudiants[nom]

    lignes = classer(etudiants)
    affichage = lignes
    if args.tri == "nom":
        affichage = sorted(lignes, key=lambda ligne: ligne[1].casefold())
    for rang, nom, moy in affichage:
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy)}")

"""
        text = head + marker + body + tail[export_idx:]
        path.write_text(text, encoding="utf-8")
        print("Mis à jour avec succès.")
    else:
        print("Bloc 'if args.export:' introuvable.")
else:
    print("Ligne 'args = parser.parse_args(argv)' introuvable.")
EOF