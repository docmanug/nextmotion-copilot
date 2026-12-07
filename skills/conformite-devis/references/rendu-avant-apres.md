# Rendu avant / après : comment le dessiner

> Tu dessines toi-même le rendu, dans la conversation, à partir du HTML du modèle tel qu'il est enregistré. C'est une
> reconstruction : un saut de page peut tomber un peu autrement que dans le PDF imprimé par Nextmotion. Dis-le en une
> ligne au praticien et conseille un coup d'œil au premier vrai devis.

## Mise en page

- Une seule page web, deux colonnes : « Avant » à gauche, « Après » à droite.
- Chaque `div.page` du modèle est dessinée comme une feuille A4 (210 × 297 mm), réduite pour tenir dans sa colonne.
- Police « Open Sans », puis Arial ; taille de base 13,8 px, interligne 1,44.
- Marges de page : 20 mm de chaque côté, soit une zone de contenu de 170 × 257 mm (valeurs de `.page` et
  `.page_content` du gabarit d'impression de Nextmotion). `page_background` couvre toute la feuille. `page_footer` est
  posé dans la marge du bas (`.page_footer { bottom: 0; margin-bottom: -20mm }`) : il ne prend rien à la zone de
  contenu, qui garde ses 257 mm de haut.
- Les paragraphes n'ont pas de marge propre : seul le style écrit dans le modèle compte.

## Valeurs d'exemple (jamais un vrai patient)

| Élément | Valeur dessinée |
|---|---|
| Patient | « Mme Camille Exemple », née le 12/03/1985 |
| Ligne d'acte 1 | « Injection d'acide hyaluronique, lèvres, 1 seringue, 350,00 € » |
| Ligne d'acte 2 | « Toxine botulique, front, 1 zone, 300,00 € » |
| Totaux | 650,00 € TTC |
| Dates d'édition, d'émission et de remise au patient | la date du jour |
| Date du « bon pour accord » et dates des traitements | la date de remise plus cinq jours |
| Personne qui crée le devis (clés `issuer_*`) | « Dr Claire Exemple », médecine esthétique, RPPS « 10000000000 » (numéro d'exemple) |
| Médecin de la fiche du patient (clés `doctor_*`) | « Dr Paul Exemple », médecine esthétique, RPPS « 10000000000 » (numéro d'exemple) |
| Chaque signature | un rectangle gris clair portant le mot « signature » |

Toute autre clé de remplissage reçoit une valeur plausible et neutre, ou son libellé entre chevrons si tu n'en as
pas.

## Images

Chaque marqueur (`nm-image:` suivi d'un numéro) est dessiné comme un cadre gris à la taille de l'image, avec la mention
« logo » ou « image » selon sa place et sa taille. Un même numéro est une même image.

## Colonne « Après »

- Ce qui est ajouté ou changé est sur fond jaune pâle ; un interrupteur « Sans surlignage » le retire.
- Une feuille dont le contenu dépasse les 257 mm de la zone de contenu est entourée de rouge, avec la mention
  « dépasse la page ».
  Si la dernière feuille déborde, propose une page de plus (même `page_background` et même `page_footer` que la
  dernière, leurs marqueurs d'image recopiés tels quels) où passent le bloc légal et les signatures.

## Sous le rendu

La liste des changements, en français simple, vouvoiement, sans clé technique. Exemples : « le nom du médecin
référent est remplacé par celui du praticien qui fait l'acte », « ajout de l'article D. 1152-9 », « ajout des deux
signatures du patient », « la signature du médecin ne s'imprime pas : signez le devis à la main avant de le remettre ».

## Où l'afficher

Dans claude.ai et Claude Desktop, la page est un artefact. Là où les artefacts n'existent pas (Claude Code), écris le
HTML dans un fichier et donne son chemin complet.
