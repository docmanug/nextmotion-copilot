# Devis, factures et encaissements

Tout se passe sur [ordinateur] dans le dossier du patient, sauf mention. Chaque soin est une **ligne** ; les colonnes
**Devis** et **Facture** y portent une pastille colorée. Un cadenas sur la colonne Facture = module facturation hors offre.
Tu **guides** : valider, encaisser, rembourser, faire un avoir ou faire signer sont des actes du client
(`shared/donnees-et-confidentialite.md`).

## Les couleurs
| Facture | Sens | | Devis | Sens |
|---|---|---|---|---|
| bleu | provisoire (brouillon) | | bleu | brouillon, modifiable |
| orange | validée, **en attente de règlement** | | orange | validé, **en attente de la réponse** du patient |
| violet | facture d'acompte (partiellement réglée) | | vert | accepté (ou déjà facturé) |
| vert | réglée | | rouge | refusé |
| rouge | neutralisée | | | |
Un petit symbole signature sur la pastille Facture = signée par le patient. Pour une facture, l'orange ne veut plus dire
« attente de signature » mais « attente de règlement ».

## Faire un devis, puis le faire signer
1. Ligne de traitement → colonne **Devis** → **« + »** → **« Créer un devis »**.
2. Choisissez le modèle de devis (celui du praticien est proposé), répondez aux questions, ouvrez « Paramètres du devis » si besoin
   (« Ajouter un code promo », « Afficher le texte libre et les notes internes », « Retirer tarifs sécu », « Ajouter au parcours
   patient »). Les « Blocs de texte prédéfinis » (menu entonnoir) ajoutent des paragraphes que vous pouvez retoucher pour ce devis.
3. Puis le choix : **« Générer un devis »** (il passe en orange, non modifiable), ou **« Proposer (devis modifiable) »** /
   **« Enregistrer le brouillon »** pour garder un brouillon bleu.
4. Le devis orange attend la réponse. Menu de la pastille : Prévisualiser, Voir Pdf, Télécharger le Docx, **Envoyer par mail**,
   Envoyer à un correspondant, **Modifier le PDF** (voir plus bas), puis les trois façons d'obtenir la signature :
   - **« Accepter »** : le patient signe à l'écran, devant vous [ordinateur] ou [iPhone/iPad] (`references/app-iphone-ipad.md`) ;
   - **« Envoyer en signature »** (devis **validé** seulement) : la fenêtre « Demande de signature » affiche l'adresse du patient
     (« L'invitation sera envoyée par email à… »). Le patient reçoit un **e-mail** avec un bouton ; il l'ouvre, lit le devis et le signe
     sur une page dédiée, quand il veut, de chez lui, **sans créer de compte ni se connecter**. Le devis passe en vert à sa signature.
     Chaque envoi utilise **1 crédit de signature** (500 sont inclus chaque mois ; « Plus de crédits de signature » bloque l'envoi). S'il n'a pas
     d'adresse, l'écran demande d'abord d'en ajouter une. Ensuite la pastille propose **« Demande de signature »** : Statut, Destinataire,
     « Expire le », « Renvoyer l'invitation », « Annuler la demande ». Un nouvel envoi remplace l'invitation précédente ; il faut attendre
     une minute entre deux envois. Ce n'est **pas possible** pour un devis à signature certifiée, ni pour un devis qui demande le parcours en
     deux étapes du portail patient, ni si une signature du praticien exigée par le modèle manque : le patient signe alors à l'écran
     (« Accepter ») ou dans son portail ;
   - **« Importer devis signé »** : un devis signé sur papier, scanné.
   Le patient peut aussi signer son devis, puis ses consentements, directement dans son portail (`references/portail-patient.md`).
   Le praticien clique lui-même sur « Envoyer en signature ». S'il te demande de l'envoyer à sa place : règle « Envoi d'une demande de
   signature » de `shared/outils-connecteur.md` (tu montres le patient, le devis et l'adresse exacte, tu attends son oui explicite, jamais pour un
   devis non validé).
5. Devis signé → pastille **verte**. « Refuser » le passe en rouge. « Editer les notes » ajoute une note au devis.
- Menu d'un brouillon : Modifier le devis, Supprimer le devis, Signer le brouillon de devis.
- **Corriger le PDF d'un devis** (un mot, une phrase à ajouter) : menu de la pastille Devis → **« Modifier le PDF »** (sous « Prévisualiser »), puis
  « Enregistrer ». Le PDF corrigé remplace celui du dossier : c'est lui qu'on affiche, télécharge et envoie par e-mail. Les lignes et les montants
  ne changent pas. L'entrée n'apparaît que si le collaborateur a le droit de modifier les documents du dossier. **Attention** : une signature
  faite dans Nextmotion (tablette, portail patient ou « Envoyer en signature ») refait le devis à partir de ses lignes, et **les corrections sont
  perdues**. Pour les garder : faire signer le devis imprimé, puis « Importer devis signé ». Même geste pour un document administratif
  (« Modifier le PDF du document ») : sa signature le régénère aussi depuis son modèle.
- **Suivre et relancer ses devis** : barre de gauche → **Conversion des devis** : les devis en cours, la prochaine étape, « Envoyer un rappel »
  (e-mail avec lien de signature, 1 crédit de signature par envoi), « Ajouter une note », filtre « Prochaine étape dépassée uniquement ».
- **Sur l'iPhone/iPad** les mêmes actions ont d'autres noms : « Générer un devis » (web) = « Confirmer » ; la signature finale = « Accepter ».
- **Devis chirurgical (actes CCAM)** : dans le tableau des lignes, **« Ajouter une ligne »** propose « Acte CCAM » (recherche par code ou libellé),
  « Acte CCAM de l'anesthésiste » (actes avec un tarif d'anesthésie), « Ligne libre » et « Dépassement ». Le PDF imprime les colonnes « Base Sécu »
  et « Dépassements et frais » ; certains modèles séparent le tableau du chirurgien et celui de l'anesthésiste (c'est le modèle qui décide).
  « Retirer tarifs sécu » (Paramètres du devis) n'existe que pour un devis fait uniquement d'actes CCAM. Les sous-tarifs d'un traitement se règlent
  dans Paramètres → Mes traitements. Tu ne chiffres jamais un acte : le praticien choisit et saisit.
- **Frais annexes** (consultation d'anesthésie, vêtements de contention, etc.) : à créer dans **Paramètres → Mes traitements → onglet « Frais annexes »**
  (case « Coché dès qu'un devis ou une facture affiche ses frais annexes »). Dans le devis ou la facture, la carte **« Frais annexes »** liste ceux à
  cocher ; ils comptent dans le total. Le bouton d'engrenage (« Paramètres du devis » ou « Paramètres de facturation ») a l'interrupteur
  « Afficher les frais annexes » (conservé pour les prochaines factures). Un modèle de devis peut imprimer le total avec ou sans frais annexes cochés.
- Un délai de réflexion entre devis et acte : pratique courante, à valider avec votre assurance ou votre Ordre. Ne donne aucune durée.

## Facturer
Colonne **Facture** → **« + »** (sur ordinateur) : il ouvre directement la fenêtre **« Créer une facture »** : modèle, questions, puis un récapitulatif
(roue « Paramètres de facturation » : « Ajouter un code promo », « Afficher le texte libre », « Masquer le prix unitaire », « Afficher les frais annexes »).
Il finit sur **quatre boutons**, chacun de la couleur de la pastille que la facture portera :
| Bouton | Couleur | Résultat |
|---|---|---|
| **« Enregistrer en brouillon »** | bleu | facture provisoire, rien d'encaissé |
| **« Entrer un règlement provisoire »** | bleu | provisoire + saisie du paiement (voir plus bas) |
| **« Créer la facture finale »** | orange | facture validée, **en attente de règlement** |
| **« Créer la facture finale et encaisser »** | vert | facture validée, puis la console de paiement : « Confirmer » |
- Avec un devis signé, la facture **reprend ses lignes** : remises (globale ou à la ligne) et frais annexes sont conservés, et le prix d'une ligne affiche
  le prix après remise et code promo. Sans devis accepté, le « + » est grisé (« Le devis doit être accepté avant de créer une facture »).
- Un paiement **partiel** dans la console fait émettre une **facture d'acompte** (l'écran prévient). Les boutons sont grisés si une remise dépasse la
  limite autorisée.
- Une facture provisoire n'entre pas en comptabilité. Seules les provisoires se **suppriment** ; une facture validée se corrige par un avoir.
- La numérotation est automatique, **propre à chaque société de facturation** : Paramètres → Comptabilité → Entité de facturation, « Numérotation »
  (un format pour les factures, devis, acomptes et avoirs, avec aperçu). Ne créez de factures définitives que volontairement.
- **NF525** (cliniques françaises) : se règle par entité de facturation (« Activer le scellement NF525 ») et **ne peut plus être désactivé**. Une fois activé,
  les factures, avoirs et paiements sont **scellés** (pied de page « Document scellé »), les formats de numérotation ne changent plus, et un document scellé
  ne se modifie ni ne se supprime : les corrections passent par un avoir. Tu n'affirmes pas que la clinique est « conforme » : renvoie à son comptable.
- **iPhone/iPad** : le « + » y garde son ancien menu tant que la dernière version de l'app n'est pas installée ; ne décris pas les quatre boutons sur le téléphone.

### Facture provisoire : l'assistante prépare, le médecin valide
1. Assistante : colonne Facture → « + » → « Entrer un règlement provisoire » (crée la provisoire et note le montant et le moyen de paiement).
2. Médecin, en fin de journée : roue **Paramètres → Comptabilité → Factures**, filtre **Émetteur** + date ; la pastille bleue → **« Valider »**
   après avoir vérifié montant et moyen de paiement.
Il n'y a pas d'icône drapeau ni de petit œil : tout passe par ces onglets. Dans le menu d'une facture provisoire (pastille bleue) : « Valider »,
« Valider et encaisser » et « Supprimer la facture ».
**Cliniques en NF525 : pas de règlement provisoire.** Le paiement sur un brouillon est refusé (« Validez la facture avant de modifier ses paiements ») :
il faut valider d'abord, puis encaisser (« Créer la facture finale et encaisser »).

### Encaisser, en une ou plusieurs fois
- Fenêtre **« Paiement de la facture »** : un ou plusieurs moyens de paiement avec leurs montants, ligne « Restant ».
  **« Paiement différé »** : indiquez la date (utile pour un chèque ; le comptable s'en sert). Un **code cadeau** se saisit sur chaque ligne de paiement.
  Un **code promo** se met sur le devis ou la facture (« Ajouter un code promo ») ; un devis ne prend qu'un code, et il s'applique aussi à la facture
  finale d'un devis signé (cure).
- **Codes promo** : Paramètres → Comptabilité → onglet **Codes promo** → « Ajouter un code promo » (fenêtre « Ajouter un code promotionnel » : code, début et fin de validité, montant ou
  pourcentage, « Appliquer à » : global clinique + médecin, clinique uniquement ou médecin uniquement). Interrupteur **« Utilisable plusieurs
  fois »** (badge « Réutilisable » : remise entière à chaque utilisation jusqu'à la fin de validité). Un code existant se **modifie** (« Modifier le code
  promo » : « Appliquer à » et le reste ; le code lui-même ne change plus) : les changements valent pour les prochains usages, les devis et factures déjà
  faits restent inchangés. Le nombre dans la colonne des utilisateurs, cliquable, donne la liste des patients qui l'ont utilisé.
- **Paiement partiel** : l'écran prévient « une facture d'acompte sera créée ».
- **Acompte** : encaisser une partie seulement dans la console de paiement de la fenêtre « Créer une facture » (« Souhaitez-vous émettre une facture
  d'acompte ? »), ou, sur une facture validée ou violette, menu de la pastille → **« Facture d'acompte »**. Pastille **violette**. Versements suivants :
  pastille violette → **« Régler »**. Quand tout est payé : **« Créer la facture finale »** → pastille **verte**. Le modèle de facture se choisit
  **avant** le premier paiement d'acompte. « Ajouter un acompte en brouillon » apparaît dans le menu d'un brouillon qui ne contient que des acomptes ;
  « Valider » fonctionne sur un brouillon avec acomptes (la date proposée est celle du premier acompte).
- **Impayés, acomptes, bons cadeaux** : carte patient → « Voir les informations administratives » : fenêtres « Impayés », « Acomptes »,
  « Bon cadeaux » (générer, modifier, envoyer par e-mail). Un patient peut avoir un « A rembourser ».

## Corriger ou annuler
| Situation | Geste |
|---|---|
| Facture **provisoire** | Menu de la pastille → « Supprimer la facture » |
| Facture **validée**, pas encore réglée | l'encaisser (« Régler ») ou faire un avoir |
| Facture **réglée**, erreur de paiement | « Modifier l'encaissement » (changer un paiement) ou « Annuler l'encaissement » (elle redevient « Validée »). **Impossible** si un avoir actif existe sur la facture (annulez d'abord l'avoir) ou si la facture est scellée NF525 (faire un avoir) |
| Facture réglée à reprendre | colonne **Avoir** → « Faire un avoir » |
| Remboursement encore dû | menu de l'avoir → **« Rembourser »** (onglet Avoirs de la comptabilité aussi) |
| Remboursement mal saisi | Comptabilité → Factures, menu de l'avoir → **« Modifier le remboursement »** : moyens de paiement, date, montant. On peut **baisser** le montant, jamais l'augmenter (pour plus, « Rembourser » ajoute un paiement) |
| Avoir validé par erreur | Comptabilité → onglet Avoirs → **« Annuler l'avoir »** : il garde son numéro et apparaît comme annulé, il n'est jamais supprimé. Réservé aux collaborateurs ayant accès aux avoirs ; refusé si un remboursement est déjà enregistré (contacter le support) ou si l'avoir est scellé NF525 (établir un nouveau document) |
| Carte cadeau déjà facturée | elle ne se supprime plus : faire un **avoir** sur sa facture, qui rembourse la carte |

## Autres gestes sur une facture
- **Refacturer un soin récurrent** : pastille d'une facture **réglée** (verte) → **« Dupliquer la facture »** : les lignes sont
  recopiées à la date du jour et « Créer la facture finale » s'ouvre. Le bouton **« Dupliquer »** de la barre de sélection fait pareil
  (une seule ligne à facture réglée sélectionnée). Pas pour les lignes de forfait. Sur l'iPhone (app 6.9.17 ou plus) : même idée sur une ligne payée.
- **Faire signer le patient** : menu de la pastille → **« Faire signer le patient »** (fenêtre « Signer la facture », tablette tendue au
  patient). N'apparaît que si le modèle de facture contient un champ de signature patient (réglage de modèle : mode configuration).
- **Envoyer** : Prévisualiser, Télécharger le PDF / le DOCX, Envoyer par e-mail, Envoyer à un correspondant.

## Retrouver et exporter
- **Comptabilité** : roue **Paramètres → Comptabilité**. Onglets Factures, Règlements, Devis, Avoirs, Répartition des honoraires,
  Moyens de paiement, Codes promo, Entité de facturation. Chaque liste a recherche et filtres (Émetteur, Modèle de document, Type de
  traitement, Moyens de paiements, Etat de la facture…). Détail des chiffres : `references/tableaux-de-bord.md`.
- **Export pour le comptable** : onglet Factures (ou Règlements) → filtrez la période → **« Exporter »** : « Télécharger les PDF »
  (toutes les factures, en zip), « Télécharger le récapitulatif (PDF) », « Télécharger l'Excel », « Télécharger l'Excel + ».
  Un export mensuel est une bonne habitude. Plusieurs cabinets : Paramètres → Rapports (`references/tableaux-de-bord.md`).
- L'interrupteur « Partagez automatiquement les documents comptables avec vos patients » est en haut de la page Comptabilité.
- **Répartition des honoraires** : onglet du même nom (quelle part pour la clinique, quelle part pour le praticien) ; l'Émetteur filtre
  par praticien. Pour la TVA et les règles fiscales, renvoyez au comptable : tu n'affirmes rien.
- **Tarifs des soins** (les « actes ») : Paramètres → **Mes traitements** → ajouter un traitement et son prix (mode configuration).

## Tutos et guides à nommer (titres à confirmer avec `find_guide`)
Tutos IA : « Créer un devis, le faire signer puis le transformer en facture » (ordinateur) · « Du traitement au devis signé, puis à la facture
et au paiement » (iPhone). Guides Jarvis : « Créer un devis depuis le dossier patient » · « Ajouter des blocs de texte prédéfinis à un devis » ·
« Appliquer un code promo sur une facture » · « Émettre un avoir et rembourser le patient depuis sa facture » · « Exporter les factures d'un mois en
PDF ou en Excel » · « Dupliquer une facture payée pour un soin récurrent » · « Faire signer une facture au patient » · « Partager automatiquement les
documents comptables avec vos patients ».
