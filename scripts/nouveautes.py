#!/usr/bin/env python3
"""Brouillon mensuel des nouveautés Nextmotion pour le plugin Nextmotion Copilot.

Lit les notes de nouveautés de l'équipe (`type: nouveautes`) plus récentes que la date `a-jour-au`
de shared/nouveautes.md, et ne garde que « Pour les cliniques » et « Corrections ».
Le dossier des notes se donne par `--cerveau DIR` ou par la variable d'environnement NM_NOUVEAUTES_DIR
(voir la note interne de la procédure, hors dépôt).
Le brouillon nomme des clients : il est écrit HORS du dépôt et doit être réécrit, jamais recopié.

Usage : python3 scripts/nouveautes.py [--depuis AAAA-MM-JJ] [--cerveau DIR] [--sortie FICHIER]
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FICHE = RACINE / "shared" / "nouveautes.md"
GARDEES = ("Pour les cliniques", "Corrections")
AVERTISSEMENT = (
    "> ATTENTION : brouillon de travail. Il nomme des clients et peut contenir de l'interne : à réécrire "
    "(vouvoiement, aucun prix, aucun nom de client ni de l'équipe, rien des outils internes), jamais à copier dans le dépôt."
)


def date_a_jour(fiche: Path) -> str:
    m = re.search(r"<!--\s*a-jour-au:\s*(\d{4}-\d{2}-\d{2})\s*-->", fiche.read_text(encoding="utf-8"))
    if not m:
        sys.exit(f"Ligne a-jour-au introuvable dans {fiche}")
    return m.group(1)


def lire_note(chemin: Path):
    """Retourne (date, {section: texte}) si la note est de type nouveautes, sinon None."""
    texte = chemin.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n?(.*)", texte, re.S)
    if not m:
        return None
    meta = dict(
        (k.strip(), v.strip().strip("\"'"))
        for k, _, v in (ligne.partition(":") for ligne in m.group(1).splitlines())
        if _
    )
    if meta.get("type") != "nouveautes" or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta.get("date", "")):
        return None
    sections, courante = {}, None
    for ligne in m.group(2).splitlines():
        if ligne.startswith("## "):
            titre = ligne[3:].strip()
            courante = titre if titre in GARDEES else None
            if courante:
                sections[courante] = []
        elif courante:
            sections[courante].append(ligne)
    return meta["date"], {k: "\n".join(v).strip() for k, v in sections.items()}


def prochaine_version() -> str:
    v = json.loads((RACINE / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    major, minor = v.split(".")[:2]
    return f"{major}.{int(minor) + 1}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--depuis", help="date AAAA-MM-JJ (défaut : a-jour-au de shared/nouveautes.md)")
    ap.add_argument("--cerveau", type=Path, help="dossier des notes de nouveautés (défaut : variable NM_NOUVEAUTES_DIR)")
    ap.add_argument("--sortie", type=Path)
    ap.add_argument("--fiche", type=Path, default=FICHE, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)

    depuis = a.depuis or date_a_jour(a.fiche)
    sortie = a.sortie or (
        Path.home() / "Projets" / "Autres" / "nm-tools" / f"copilot-{prochaine_version()}" / "brouillon-nouveautes.md"
    )
    if sortie.resolve().is_relative_to(RACINE):
        sys.exit("Le brouillon nomme des clients : écris-le hors du dépôt.")
    dossier = a.cerveau or (Path(os.environ["NM_NOUVEAUTES_DIR"]) if os.environ.get("NM_NOUVEAUTES_DIR") else None)
    if dossier is None:
        sys.exit(
            "Dossier des notes de nouveautés non indiqué : passez --cerveau DIR ou définissez NM_NOUVEAUTES_DIR "
            "(voir la note interne de la procédure mensuelle, hors dépôt)."
        )
    if not dossier.is_dir():
        sys.exit(f"Dossier introuvable : {dossier}")

    notes, ignorees = [], 0
    for f in dossier.glob("*.md"):
        r = lire_note(f)
        if r is None:
            ignorees += 1
        elif r[0] >= depuis and r[1]:
            notes.append(r)
    notes.sort(key=lambda n: n[0], reverse=True)

    out = [f"# Brouillon des nouveautés depuis le {depuis}", "", AVERTISSEMENT, ""]
    for date, sections in notes:
        out += [f"## {date}", ""]
        for nom in GARDEES:
            if sections.get(nom):
                out += [f"### {nom}", "", sections[nom], ""]
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(f"{len(notes)} note(s) depuis le {depuis} : {sortie}")
    if ignorees:
        print(f"{ignorees} fichier(s) .md ignoré(s) : pas de type nouveautes ou date illisible")
    return 0


if __name__ == "__main__":
    sys.exit(main())
