# Affichage en salle d'attente : l'affiche du décret

> Source : Décret n° 2026-1043 du 12 novembre 2026, article 1er, qui crée l'article D. 1152-6 du code de la santé
> publique. Journal officiel : JORF n°0266 du 14/11/2026, texte n°18, NOR SFHH2628760D. Copié le 07/12/2026.
>
> Le texte ci-dessous est recopié mot pour mot : ne le reformule jamais, ne le raccourcis pas.

## 1. Article D. 1152-6

Dans les salles d'attente des locaux où est réalisée toute pratique médicale à visée esthétique mentionnée au II de l'article D. 1152-1, sont affichés :
1° « Toute pratique médicale à visée esthétique est réalisée dans un cadre non thérapeutique et repose sur le choix libre et éclairé de la personne » ;
2° Le diplôme ou le droit d'exercice complémentaire qui a été délivré au médecin en application des articles R. 4131-30 à R. 4131-35 lui permettant de réaliser l'activité.

## 2. Ce que porte l'affiche

Une page A4, en français quelle que soit la langue de la conversation, dans cet ordre (les textes entre guillemets sont
fixes, le programme les écrit lui-même) :

1. Le nom de la clinique (celui du compte, sauf si le praticien en veut un autre ou aucun).
2. Le titre « Information des patients ».
3. La phrase du 1°, mot pour mot, en gros : « Toute pratique médicale à visée esthétique est réalisée dans un cadre non
   thérapeutique et repose sur le choix libre et éclairé de la personne. » Tu ne la passes pas au programme.
4. L'intertitre « Diplôme ou droit d'exercice complémentaire du médecin » (au pluriel avec plusieurs médecins), puis,
   pour chaque médecin qui réalise des actes esthétiques dans ces locaux, son nom et, dessous, son diplôme ou son droit
   d'exercice complémentaire tel qu'il est écrit sur le document délivré.
5. En pied : « Affichage prévu par l'article D. 1152-6 du code de la santé publique (décret n° 2026-1043 du 12 novembre
   2026). »

Rien d'autre : ni prix, ni logo de Nextmotion, ni numéro RPPS, ni donnée de patient.

## 3. Les questions, une à la fois

1. **Les médecins.** Lis les collaborateurs de la clinique et propose ceux dont le rôle est médecin, plus le
   propriétaire du compte en le signalant comme tel (il n'est pas forcément médecin) : « Voici les médecins de votre
   compte : … Lesquels réalisent des actes esthétiques dans ces locaux ? ». Sans connecteur, demande leurs noms. Le nom
   s'écrit comme le médecin le veut (« Dr Claire Exemple »). Seize médecins au plus par affiche : au-delà, propose une
   affiche par salle d'attente, avec les médecins qui y reçoivent.
2. **Le diplôme ou le droit d'exercice, médecin par médecin.** « Quel diplôme ou droit d'exercice complémentaire permet
   au Dr … de réaliser ces actes ? Recopiez-le tel qu'il figure sur le document : son intitulé et, si vous les avez,
   l'université ou le conseil de l'Ordre qui l'a délivré, et l'année. »
   - Recopie la réponse telle quelle. N'invente rien, ne complète rien, ne devine aucun diplôme à partir de la
     spécialité du compte. Une faute de frappe évidente se corrige, et tu le dis. Ne commente pas le document recopié
     (tu ne dis pas s'il convient ou non) : le médecin sait lequel lui permet l'activité.
   - Pas encore de document à recopier : propose une ligne laissée vide, à compléter à la main sur l'affiche imprimée.
     Dis en une phrase que le diplôme ou le droit d'exercice qui convient se vérifie auprès du conseil départemental de
     l'Ordre des médecins. Aucun avis juridique.
3. **Le nom en tête** : propose celui de la clinique du compte ; le praticien peut le changer ou n'en mettre aucun.

Pose ensuite une seule question de relecture, avec l'affiche entière telle qu'elle s'imprimera (les cinq éléments
ci-dessus, dans l'ordre).

## 4. Produire le PDF

**Si tu peux exécuter du code et créer des fichiers** : écris un fichier `affiche.json` dans le dossier de travail,

```json
{
  "clinique": "Cabinet du Dr Claire Exemple, Paris",
  "medecins": [
    {"nom": "Dr Claire Exemple", "titre": "<la ligne recopiée du document, telle que le médecin l'a donnée>"},
    {"nom": "Dr Paul Exemple", "titre": ""}
  ]
}
```

(`clinique` vide : pas d'en-tête ; `titre` vide : une ligne à compléter à la main), puis lance, depuis le dossier de ce
skill :

```
python3 scripts/affiche_salle_attente.py <dossier de travail>/affiche.json <dossier de travail>/affiche-salle-attente.pdf
```

Donne le fichier `affiche-salle-attente.pdf` au praticien. Au-delà de cinq médecins, la liste passe en deux colonnes ;
si elle ne tient plus sur une page, le programme s'arrête : propose une affiche par salle d'attente, avec les médecins
qui y reçoivent. S'il dit que les lignes des diplômes sont trop longues, propose au médecin de les raccourcir
(l'intitulé, l'organisme qui l'a délivré, l'année), avec son accord. S'il prévient que des caractères ne s'imprimeront
pas, dis lesquels et demande comment les écrire.
Si `reportlab` manque, le programme écrit à la place
`affiche-salle-attente.html`, une page A4 à imprimer : donne ce fichier et dis « Ouvrez-le, puis Imprimer ›
Enregistrer en PDF ».

**Sinon, ou si le programme échoue** : dessine l'affiche comme une page web à part, au format A4 (même contenu, même
ordre, la phrase du 1° en gros), que le praticien peut télécharger, ouvrir et imprimer seule ; et donne aussi son texte
en clair, prêt à coller dans un traitement de texte (Word, Pages) pour l'imprimer en grand. Ne lui dis pas d'imprimer
la conversation.

Puis, en une ligne : « Imprimez-la et affichez-la, bien visible, dans chaque salle d'attente où vous recevez des
patients pour des actes esthétiques. » Et propose de la refaire quand un médecin arrive ou obtient son droit d'exercice.
