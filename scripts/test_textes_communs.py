"""Les phrases que Nextmotion affiche pour installer le plugin (fin de l'assistant de démarrage, Paramètres › Centre
d'intégration › Plugin Claude, e-mails d'accueil) sont reprises mot pour mot dans la documentation du plugin.

Nextmotion vérifie de son côté qu'il dit toujours ces mêmes phrases. Si l'une change, elle change des deux côtés, et
ce test avec elles : un mot de différence le fait échouer.
"""

import re
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

LIEN = "https://github.com/docmanug/nextmotion-copilot"
PHRASE = "configure mon compte Nextmotion"

INTRO = (
    "Avec le plugin Nextmotion Copilot, Claude paramètre votre compte avec vous, forme votre équipe et répond à vos "
    "questions sur Nextmotion, en langage naturel."
)
REGLE_DES_DONNEES = (
    "Le plugin demande à Claude de ne lire un dossier patient que si vous l'interrogez sur ce patient, et de "
    "n'écrire qu'à votre demande, après un récapitulatif, jamais dans le contenu médical du dossier d'un vrai "
    "patient (notes, comptes rendus, antécédents, ordonnances). Nextmotion ne bloque pas ces actions : Claude agit "
    "avec les droits de votre compte."
)
PREREQUIS = "Il vous faut un compte Claude payant (Pro, Max, Team ou Enterprise)."
ETAPES = [
    f"Copiez le lien du plugin : {LIEN}",
    "Dans Claude (l'application ou claude.ai), ouvrez Personnaliser › Plugins, cliquez sur Parcourir puis sur le +, "
    "choisissez Ajouter une place de marché puis Ajouter un dépôt, et collez le lien.",
    "Installez Nextmotion Copilot. Quand Claude vous le demande, connectez-vous avec votre compte Nextmotion et "
    "choisissez Toujours autoriser.",
    f"Ouvrez une nouvelle conversation et tapez : {PHRASE}",
    "Pour couper l'accès à tout moment : Personnaliser › Connecteurs › Nextmotion › Déconnecter.",
]
OU_LES_RETROUVER = "Vous retrouvez ces étapes dans Nextmotion : Paramètres › Centre d'intégration › Plugin Claude."

# Ce que disaient les versions précédentes : une promesse que Nextmotion ne tient pas lui-même.
ANCIENNES_FORMULES = ["n'écrit jamais de contenu médical", "Claude ne lit un dossier patient que si"]


def lire(chemin):
    return (RACINE / chemin).read_text(encoding="utf-8")


def paragraphes(texte):
    """Chaque paragraphe et chaque élément de liste, sans la marque de liste, les espaces resserrés."""
    trouves = []
    for bloc in re.split(r"\n\s*\n", texte):
        for ligne in re.split(r"\n(?=\d+\. |- )", bloc):
            ligne = re.sub(r"^(\d+\. |- )", "", ligne.strip())
            trouves.append(" ".join(ligne.split()))
    return trouves


def etapes_numerotees(texte, depuis):
    """Les cinq étapes numérotées qui suivent le titre donné, code en ligne compris, sans les accents graves."""
    suite = texte[texte.index(depuis) :]
    lignes = re.findall(r"^(\d)\. (.+)$", suite, re.MULTILINE)[:5]
    return [contenu.replace("`", "") for _, contenu in lignes]


class TestTextesCommuns(unittest.TestCase):
    def test_le_readme_dit_les_phrases_de_nextmotion(self):
        readme = lire("README.md")
        blocs = paragraphes(readme)
        for phrase in (INTRO, PREREQUIS, OU_LES_RETROUVER, REGLE_DES_DONNEES):
            with self.subTest(phrase=phrase[:40]):
                self.assertIn(phrase, blocs)
        self.assertEqual(etapes_numerotees(readme, "## Installation"), ETAPES)

    def test_le_guide_d_installation_dit_les_memes_phrases(self):
        guide = lire("docs/INSTALL.md")
        blocs = paragraphes(guide)
        for phrase in (PREREQUIS, REGLE_DES_DONNEES):
            with self.subTest(phrase=phrase[:40]):
                self.assertIn(phrase, blocs)
        self.assertEqual(etapes_numerotees(guide, "## Claude Desktop et claude.ai"), ETAPES)

    def test_la_page_du_connecteur_dit_la_meme_regle(self):
        self.assertIn(REGLE_DES_DONNEES, paragraphes(lire("CONNECTORS.md")))

    def test_plus_aucune_ancienne_formule_de_la_regle(self):
        for chemin in ("README.md", "docs/INSTALL.md", "CONNECTORS.md"):
            texte = lire(chemin)
            for formule in ANCIENNES_FORMULES:
                with self.subTest(fichier=chemin, formule=formule):
                    self.assertNotIn(formule, texte)

    def test_un_mot_change_fait_echouer(self):
        # Le test lui-même : la même règle, un mot de moins, n'est plus reconnue.
        modifiee = REGLE_DES_DONNEES.replace("jamais dans le contenu médical", "jamais le contenu médical")
        self.assertNotIn(modifiee, paragraphes(lire("README.md")))


if __name__ == "__main__":
    unittest.main()
