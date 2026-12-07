#!/usr/bin/env python3
"""Affiche de la salle d'attente exigée par l'article D. 1152-6 du code de la santé publique (décret n° 2026-1043).

Usage : python3 affiche_salle_attente.py affiche.json affiche-salle-attente.pdf

affiche.json :
  {"clinique": "Cabinet du Dr Claire Exemple, Paris",
   "medecins": [{"nom": "Dr Claire Exemple", "titre": "Diplôme d'études spécialisées de ..."},
                {"nom": "Dr Paul Exemple", "titre": ""}]}

« clinique » vide : pas d'en-tête. « titre » vide : une ligne laissée à compléter à la main.
Écrit un PDF A4 d'une page (reportlab). Sans reportlab, écrit une page HTML A4 à imprimer, même nom en .html.
La phrase du 1° de l'article est écrite ici, mot pour mot : elle ne vient jamais des données.
"""
import html
import json
import os
import sys

PHRASE = ("Toute pratique médicale à visée esthétique est réalisée dans un cadre non thérapeutique "
          "et repose sur le choix libre et éclairé de la personne.")
TITRE = "Information des patients"
PIED = ("Affichage prévu par l'article D. 1152-6 du code de la santé publique "
        "(décret n° 2026-1043 du 12 novembre 2026).")
A_COMPLETER = "Diplôme ou droit d'exercice : ........................................................................"

ENCRE, GRIS, TRAIT = "#1F2430", "#6B6F7A", "#2F6F6A"


def entete_medecins(n):
    return ("Diplôme ou droit d'exercice complémentaire du médecin" if n == 1
            else "Diplômes ou droits d'exercice complémentaires des médecins")


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        d = json.load(f)
    clinique = str(d.get("clinique") or "").strip()
    medecins = []
    for m in d.get("medecins") or []:
        nom = str(m.get("nom") or "").strip()
        if nom:
            medecins.append((nom, str(m.get("titre") or "").strip()))
    if not medecins:
        sys.exit("Aucun médecin dans les données : l'affiche porte au moins un médecin.")
    return clinique, medecins


def propre(t):
    # espaces fines et insécables étroites : absentes des polices de base du PDF
    return t.replace(" ", " ").replace(" ", " ").replace("‑", "-")


POLICES = [  # (normale, grasse), la première trouvée est intégrée au PDF
    ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    ("/usr/share/fonts/liberation-sans/LiberationSans-Regular.ttf", "/usr/share/fonts/liberation-sans/LiberationSans-Bold.ttf"),
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
]


def polices():
    """Une police intégrée au PDF si le système en a une (l'affiche s'imprime pareil partout), sinon Helvetica."""
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    for r, b in POLICES:
        if os.path.exists(r) and os.path.exists(b):
            try:
                pdfmetrics.registerFont(TTFont("Affiche", r))
                pdfmetrics.registerFont(TTFont("Affiche-Gras", b))
                return "Affiche", "Affiche-Gras"
            except Exception:
                continue
    return "Helvetica", "Helvetica-Bold"


def pdf(clinique, medecins, sortie):
    from reportlab.lib.colors import HexColor
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import Paragraph
    from reportlab.pdfgen import canvas

    R, G = polices()
    W, H = A4
    marge = 22 * mm
    largeur = W - 2 * marge
    bas_pied = 18 * mm
    plancher = bas_pied + 14 * mm  # rien ne descend sous le filet du pied
    barre, retrait = 2.2 * mm, 9 * mm
    colonnes = 2 if len(medecins) > 5 else 1
    gouttiere = 10 * mm
    l_col = (largeur - (colonnes - 1) * gouttiere) / colonnes

    def x(t):
        return html.escape(propre(t), quote=False)

    def style(nom, police, taille, couleur, interligne=1.25):
        return ParagraphStyle(nom, fontName=police, fontSize=taille, leading=taille * interligne, textColor=HexColor(couleur))

    def haut(k):
        """Le haut de l'affiche à l'échelle k : (espace avant, paragraphe ou « trait », retrait)."""
        b = []
        if clinique:
            b.append((0, Paragraph(x(clinique), style("c", G, 13, GRIS)), 0))
        b.append((6 * mm if clinique else 0, Paragraph(x(TITRE), style("t", G, 30 * k, ENCRE, 1.15)), 0))
        b.append((14 * mm * k, "trait", 0))
        b.append((12 * mm * k, Paragraph(x(PHRASE), style("p", G, 27 * k, ENCRE, 1.3)), retrait))
        return b

    def fiches(kd):
        """Chaque médecin : (nom, ligne), à l'échelle kd."""
        return [(Paragraph(x(nom), style("n", G, 18 * kd, ENCRE)),
                 Paragraph(x(titre or A_COMPLETER), style("d", R, 13.5 * kd, ENCRE if titre else GRIS, 1.35)))
                for nom, titre in medecins]

    def h_fiche(f, kd):
        return f[0].wrap(l_col, H)[1] + 1.5 * mm * kd + f[1].wrap(l_col, H)[1]

    def mesure(k, kd):
        y = 0
        for avant, p, r in haut(k):
            y += avant + (1 if p == "trait" else p.wrap(largeur - r, H)[1])
        entete = Paragraph(x(entete_medecins(len(medecins))), style("h", G, 15 * kd, TRAIT))
        y += 18 * mm * kd + entete.wrap(largeur, H)[1]
        fs = fiches(kd)
        par_col = -(-len(fs) // colonnes)
        cols = [fs[i:i + par_col] for i in range(0, len(fs), par_col)]
        y += max(sum((7 if i == 0 else 8) * mm * kd + h_fiche(f, kd) for i, f in enumerate(col)) for col in cols)
        return y, entete, cols

    k, kd = 1.0, 1.0
    total, entete, cols = mesure(k, kd)
    dispo = H - marge - plancher
    while total > dispo and kd > 0.6:
        kd = round(kd - 0.05, 2)
        total, entete, cols = mesure(k, kd)
    while total > dispo and k > 0.7:
        k = round(k - 0.05, 2)
        total, entete, cols = mesure(k, kd)
    while total > dispo and kd > 0.4:
        kd = round(kd - 0.05, 2)
        total, entete, cols = mesure(k, kd)
    if total > dispo:
        sys.exit("Trop de médecins pour une page : faites une affiche par salle d'attente, avec les médecins qui y reçoivent.")

    c = canvas.Canvas(sortie, pagesize=A4)
    c.setTitle("Affichage en salle d'attente (article D. 1152-6)")
    y = H - marge
    for avant, p, r in haut(k):
        y -= avant
        if p == "trait":
            c.setStrokeColor(HexColor(ENCRE))
            c.setLineWidth(1.2)
            c.line(marge, y, marge + largeur, y)
            continue
        _, h = p.wrap(largeur - r, H)
        y -= h
        p.drawOn(c, marge + r, y)
        if r:
            c.setFillColor(HexColor(TRAIT))
            c.rect(marge, y, barre, h, stroke=0, fill=1)
    y -= 18 * mm * kd
    _, h = entete.wrap(largeur, H)
    y -= h
    entete.drawOn(c, marge, y)
    for n, col in enumerate(cols):
        yc, xc = y, marge + n * (l_col + gouttiere)
        for i, (nom, ligne) in enumerate(col):
            yc -= (7 if i == 0 else 8) * mm * kd
            _, h = nom.wrap(l_col, H)
            yc -= h
            nom.drawOn(c, xc, yc)
            yc -= 1.5 * mm * kd
            _, h = ligne.wrap(l_col, H)
            yc -= h
            ligne.drawOn(c, xc, yc)
    pied = Paragraph(x(PIED), style("f", R, 9, GRIS, 1.33))
    _, hp = pied.wrap(largeur, H)
    c.setStrokeColor(HexColor("#D5D7DC"))
    c.setLineWidth(0.6)
    c.line(marge, bas_pied + hp + 4 * mm, marge + largeur, bas_pied + hp + 4 * mm)
    pied.drawOn(c, marge, bas_pied)
    c.showPage()
    c.save()


def page_html(clinique, medecins, sortie):
    e = lambda t: html.escape(propre(t))
    lignes = "".join(
        f'<p class="nom">{e(nom)}</p><p class="titre{"" if titre else " vide"}">{e(titre or A_COMPLETER)}</p>'
        for nom, titre in medecins)
    tete = f'<p class="clinique">{e(clinique)}</p>' if clinique else ""
    doc = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Affichage en salle d'attente (article D. 1152-6)</title>
<style>
@page {{ size: A4; margin: 22mm; }}
body {{ font-family: "Helvetica Neue", Arial, sans-serif; color: {ENCRE}; margin: 0; }}
.clinique {{ font-size: 13pt; font-weight: 700; color: {GRIS}; margin: 0 0 6mm; }}
h1 {{ font-size: 30pt; margin: 0 0 14mm; padding-bottom: 12mm; border-bottom: 1.2pt solid {ENCRE}; }}
.phrase {{ font-size: 27pt; font-weight: 700; line-height: 1.3; border-left: 2.2mm solid {TRAIT}; padding-left: 6.8mm; margin: 0 0 18mm; }}
h2 {{ font-size: 15pt; color: {TRAIT}; margin: 0 0 7mm; }}
.nom {{ font-size: 18pt; font-weight: 700; margin: 8mm 0 1.5mm; }}
.titre {{ font-size: 13.5pt; line-height: 1.35; margin: 0; }}
.vide {{ color: {GRIS}; }}
footer {{ position: fixed; bottom: 0; left: 0; right: 0; font-size: 9pt; color: {GRIS}; border-top: .6pt solid #D5D7DC; padding-top: 4mm; }}
</style></head><body>
{tete}<h1>{e(TITRE)}</h1>
<p class="phrase">{e(PHRASE)}</p>
<h2>{e(entete_medecins(len(medecins)))}</h2>
{lignes}
<footer>{e(PIED)}</footer>
</body></html>
"""
    with open(sortie, "w", encoding="utf-8") as f:
        f.write(doc)


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage : python3 affiche_salle_attente.py affiche.json affiche-salle-attente.pdf")
    clinique, medecins = lire(sys.argv[1])
    sortie = sys.argv[2]
    try:
        import reportlab  # noqa: F401
    except ImportError:
        sortie = os.path.splitext(sortie)[0] + ".html"
        page_html(clinique, medecins, sortie)
    else:
        pdf(clinique, medecins, sortie)
    print(sortie)


if __name__ == "__main__":
    main()
