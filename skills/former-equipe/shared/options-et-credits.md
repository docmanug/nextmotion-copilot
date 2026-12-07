# Options et crédits — lire l'abonnement d'une clinique sans jamais parler prix

> Remplace l'ancien fichier sur les options. Règles générales (cadenas, clinique, accès) : `shared/regles-communes.md`.
> Outils : `shared/outils-connecteur.md`. Chemins d'écran : `shared/chemins-doctor-portal.md`.
> Données : `shared/donnees-et-confidentialite.md`.

## 1. Principes
1. **Raisonne par options, jamais par offre.** Le contenu des offres (Starter, Growth, Scale, Enterprise, anciennes offres)
   change : n'en déduis jamais ce que le client a. Lis les options une par une. Si le client demande ce que contient son
   offre, renvoie-le vers son conseiller ou vers le menu de son avatar › Factures d'abonnement.
2. **Ne propose jamais une section dont l'option est inactive.** Ne la fais pas non plus « à tout hasard » : le serveur
   n'empêche presque rien à l'écriture, c'est l'écran qui verrouille. Résultat : si tu configures une fonction hors offre,
   le client la verra ensuite grisée. **Ne tente donc jamais une écriture pour savoir si l'option existe.**
3. **Si tu ne peux pas lire les options** (l'outil ne répond pas) : ne bloque pas, n'affiche pas d'erreur. **Demande** au
   client, en une phrase : « Avez-vous l'Agenda dans votre offre ? Le voyez-vous dans le menu à gauche ? » avant d'écrire une
   section payante (agenda, factures, SMS, honoraires).
4. **Aucun prix, jamais.** Voir § 3.
5. Les options se lisent **pour la clinique choisie** (voir `shared/regles-communes.md` § 6). Dans un groupe de cliniques,
   les SMS et les sièges de collaborateurs peuvent être partagés au niveau du groupe.
6. **Upsell doux, une seule fois, en fin de parcours** : « Votre compte est configuré. D'autres fonctions existent (par
   exemple la réservation en ligne, l'agenda, les rappels) ; vous les verrez grisées avec un cadenas dans Nextmotion, et en
   cliquant dessus vous voyez comment les ajouter. » Aucune promesse, aucun prix, jamais pendant le parcours.

## 2. Lire les options : l'outil et la vraie réponse
- Outil : `oapi_clinic_feature_list`. Demande `limit=100` (50 par défaut). La réponse a la forme
  `{count, next, previous, data:[…]}` et contient **une ligne par option connue, même inactive** (environ 35 lignes).
- Exemple fidèle (champs utiles seulement) :

```json
{
  "count": 35, "next": null, "previous": null,
  "data": [
    {"code": "consult_digital.agenda", "is_enabled": true,  "count": 1, "used_count": 0, "remaining_count": 1, "end_time": null},
    {"code": "sms_communication",      "is_enabled": false, "count": 0, "used_count": 0, "remaining_count": 0, "end_time": null}
  ]
}
```

- **Seul `is_enabled: true` compte.** `is_enabled` est vrai quand le compteur est supérieur à 0 **et** que la date de fin est
  vide ou à venir.
- **Porte-monnaie** (SMS, minutes Copilot IA, crédits de signature, analyses de peau) : `is_enabled: false` veut souvent dire
  **« solde à 0 »**, pas « option non vendue ». Lis `remaining_count`.
- **Date de fin** (`end_time`) : vide pour un abonnement en cours ; une date veut dire fin ou résiliation programmée, ou option
  offerte pour une durée limitée. Si une option active se termine dans moins de 30 jours : « Votre option [nom] est programmée
  pour se terminer le [date]. Si ce n'est pas voulu, contactez votre conseiller. » (et non « pensez à la renouveler »).
- **Sièges de collaborateurs** : `count` = nombre de sièges **en plus du titulaire**. `used_count` n'est pas fiable : ne
  t'en sers pas comme garantie ; c'est le refus du serveur qui fait foi. Message au client : « Votre offre n'a plus de siège
  libre : vous pouvez en ajouter un ou passer à l'offre supérieure (bouton « Ajouter un collaborateur », grisé). »
- Les noms et descriptions renvoyés sont **en anglais** : ne les montre jamais, utilise la colonne « Nom pour le client »
  ci-dessous.
- **Aucune option active** (essai terminé, paiement refusé, résiliation) : n'écris rien dans le compte. Dis simplement que
  l'abonnement ne semble pas actif et oriente vers le conseiller ou vers la facture d'abonnement (menu de l'avatar ›
  Factures d'abonnement, si le paiement est en ligne).
- **Autres lignes** (partenaires, fonctions internes, ligne qui décrit une offre complète, assistant de démarrage) : ignore-les
  et ne les cite jamais.

## 3. Ne jamais répéter les champs de prix
La réponse contient des champs de prix et de mode de paiement. **Ne les cite jamais** (ni prix, ni remise, ni mode de
paiement), ne les copie pas dans un récapitulatif ni dans un fichier. Pour une question de tarif : « Vous le voyez dans
Nextmotion en cliquant sur la fonction grisée, ou auprès de votre conseiller. »

## 4. Table des options
Les noms de la colonne 2 sont ceux que voit le client.

| Code lu | Nom pour le client | Ce que ça débloque | Comment le lire |
|---|---|---|---|
| `consult_digital` | Consult Digital | Le socle : dossiers patients, **devis**, consentements, ordonnances, stock et traçabilité, catalogue, motifs, BoltNotes ; inclut les crédits de signature mensuels | `is_enabled` ; socle requis |
| `capture` | NM Capture | L'application iPhone/iPad pour des photos et vidéos standardisées, visibles ensuite sur le web | `is_enabled` |
| `consult_digital.accounting` | Facturation (verrou) / Comptabilité (menu) | **Factures, acomptes, avoirs, paiements, exports.** PAS les devis | `is_enabled` |
| `consult_digital.agenda` | Agenda | Menu Agenda, Paramètres › Agenda (salles, appareils, horaires, praticiens, consignes, prépaiement, formulaires de rendez-vous), bouton « Prendre un rendez-vous », application patient (rendez-vous et messagerie), rappels de rendez-vous | `is_enabled` |
| `consult_digital.patient_portal` | Portail patient | Espace patient en ligne : signature des devis et consentements, questionnaire, rendez-vous, photos, plan de traitement, chat (avec l'option chat/visio) | `is_enabled` |
| `consult_digital.chat_and_video_consultation` | Visio intégrée (et chat) | Appel vidéo et chat depuis le dossier | `is_enabled` |
| `consult_digital.api_and_automations` | API et automatisations | Clés d'API, Make, Zapier, n8n, scripts : **les appels directs à l'API de Nextmotion avec une clé exigent cette option**. Le connecteur Claude (toi) **en est exempté** : tes appels ne la demandent pas. **Ne conditionne pas ton aide** (voir `shared/regles-communes.md` § 11) | `is_enabled` |
| `consult_digital.whatsapp` | WhatsApp | Chat et rappels par WhatsApp | `is_enabled` |
| `good_review` | Avis patients | Demande d'avis après la visite (menu du patient) | `is_enabled` |
| `collaborator` | Collaborateurs (sièges supplémentaires) | Sièges de collègues en plus du titulaire, partagés sur l'abonnement | `count`, `remaining_count` |
| `consult_digital.copilot_ai` | Copilot IA (minutes) | Transcription, Consult IA, dictée ; réserve mensuelle remise à zéro | somme de `remaining_count` de cette ligne et de la ligne « à la demande » |
| `consult_digital.copilot_ai_on_demand` | Copilot IA à la demande | Minutes supplémentaires achetées | idem |
| `consult_digital.voice_agent` | Agent vocal IA (Téléphonie) | Répondeur IA de la ligne du cabinet ; minutes incluses chaque mois. Le propriétaire peut **l'ajouter lui-même en ligne** (bouton « Ajoutez l'agent vocal », Paramètres › Téléphonie) | `is_enabled`, `remaining_count` |
| `consult_digital.voice_agent_on_demand` | Minutes d'agent vocal | Minutes supplémentaires, achetées dans Paramètres › Téléphonie (« Acheter des minutes ») ou par recharge automatique | `remaining_count` |
| `consult_digital.ai_skin_analysis` | Analyse de peau IA | Analyses de peau par IA, lancées depuis l'iPhone ; résultat dans le journal du dossier | `remaining_count` |
| `consult_digital.document_signature` | Crédits de signature | « Envoyer en signature » (devis, consentements) par lien e-mail | `remaining_count` |
| `sms_communication` | Crédits SMS | Envoi des SMS (confirmations, rappels). Un porte-monnaie, pas un abonnement | `remaining_count` + interrupteur « Envoi de SMS » |
| lignes dont le code commence par `cloud` | Espace cloud (paliers) / Cloud illimité | Stockage de photos et vidéos au-delà de l'espace inclus | présence d'une ligne active |
| `three_d`, `three_d.lifetime` | NextMotion 3D | Application 3D / « miroir magique » (application séparée, pas NM Capture) | `is_enabled` ; hors de ton périmètre, n'en parle que si le client le fait |
| `support` | Forfait d'accompagnement | Heures avec le conseiller. À ne pas confondre avec l'assistance de l'application | n'en parle que si le client le fait |

Aucune de ces options ne contient de prix dans ce fichier, et il ne faut pas en ajouter.

## 5. Cas particuliers à connaître

**Devis et factures (ne mélange pas).** Les **devis** sont ouverts à tous les clients Consult Digital (modèle de devis,
création, envoi, signature). Les **factures, acomptes, avoirs, paiements** demandent l'option Facturation. La création de
protocoles n'en dépend pas ; la répartition des honoraires n'a de sens que pour plusieurs praticiens (la Facturation est
recommandée, mais ne masque pas la section pour autant).

**Agenda.** Sans Agenda, l'entrée « Calendrier » (page « Agenda ») est grisée avec un cadenas. Ne configure ni salles, ni
machines, ni horaires, ni confirmation de rendez-vous, ni prépaiement, ni réservation en ligne.

**Capture et Consult.** Trois cas : Consult + Capture (tout) ; Capture seul (« Votre offre est centrée sur les photos ; je
vous configure l'essentiel : profil, clinique, mots-clés. ») ; Consult sans Capture (pas d'app photo : ne parle pas des
mots-clés photos). La signature du praticien se dessine ou s'importe dans Mon compte › Mon profil quelle que soit l'option.

**SMS : trois conditions distinctes.** Pour qu'un SMS parte, il faut (1) l'interrupteur **« Envoi de SMS »** allumé
(éteint par défaut), (2) un modèle de SMS activé, (3) des crédits.
- Crédits > 0 et interrupteur allumé : les SMS partent.
- **Décompte des crédits** : un message de **160 caractères** au plus coûte **un crédit** ; au-delà, **un crédit par tranche de 153 caractères** (le texte compte une fois le nom du patient, le soin et la date insérés ; certains symboles comptent double). Raccourcir un modèle réduit donc son coût. Le coût dépend aussi du pays du numéro : n'annonce jamais un montant.
- **Recharge automatique** : dans la page des crédits SMS, le propriétaire ou un administrateur choisit un seuil (« Quand il reste moins de… SMS, ajouter… ») et une quantité ; le moyen de paiement par défaut (voir « Facturation » ci-dessous) est débité **une fois par semaine au plus**. Elle existe aussi pour les minutes d'agent vocal. Tu ne l'actives pas à la place du client : elle déclenche des paiements.
- **0 crédit** : ne dis pas « option non activée, contactez le support ». Dis « Il ne vous reste plus de crédits SMS :
  Paramètres › Communication › SMS › Crédits › Recharger » (un achat par prélèvement peut
  rester « en attente » jusqu'à confirmation de la banque ; les SMS en attente partent dès le rechargement).
- Crédits mais interrupteur éteint : « L'envoi est coupé ». **N'allume jamais l'interrupteur sans l'accord du client** : il
  envoie de vrais SMS à de vrais patients (règle des envois dans le fichier de données). Le sujet d'un SMS tient en 11
  caractères maximum (nom d'expéditeur).
- Une alerte (bandeau et e-mail) prévient environ deux semaines avant la fin des crédits.

**Crédits de signature.** 500 par mois sont inclus avec Consult Digital ; un rappel de signature coûte 1 crédit. Le bouton
« Envoyer en signature » indique le solde. À zéro : « Vous n'avez plus de crédit de signature ce mois-ci. Ils se renouvellent
chaque mois, ou contactez Nextmotion ; vous pouvez en attendant faire signer sur place (« Accepter ») ou envoyer le document
par e-mail simple. »

**Minutes Copilot IA (Consult IA et dictée).** Le compteur « n minutes Copilot IA restantes » se trouve près du bouton
« Ouvrir Copilot IA » du dossier patient ; l'infobulle donne la date de recharge. À 0 : « Contactez Nextmotion pour recharger »
(l'achat de minutes ne se fait pas par toi). Chaque pause coupe un segment facturé au minimum une minute sur iPhone ; la
dictée consomme aussi des minutes. Avec **Nextmotion Local**, aucune minute n'est décomptée et il n'y a pas de compteur. Le
client peut aussi désactiver Consult IA par collaborateur (Paramètres › Collaborateurs › « Consult AI »).

**Stockage.** Paramètres › Mon compte › onglet Ma clinique › **Utilisation du stockage**. Un espace est inclus dans l'abonnement, davantage avec une
option cloud. Bandeau orange quand il reste moins de 5 Go ; bandeau rouge quand c'est plein : **les nouvelles photos de
l'iPhone ne sont plus enregistrées**. Le propriétaire clique sur **« Augmenter mon espace »**, dans le bandeau ou dans la
page **Mon usage** (menu de l'avatar, quand elle est proposée) : une fenêtre lui présente les **paliers d'espace** disponibles
et il en achète un lui-même en ligne ; si aucune fenêtre ne s'ouvre, la demande part à son conseiller, qui le recontacte.
Les autres utilisateurs n'ont pas ce bouton : « Demandez au propriétaire du compte ». Tu n'achètes rien toi-même et tu ne cites ni palier chiffré ni prix.

**Acheter en ligne (options, collaborateurs, offre supérieure, stockage).** Seul le **propriétaire** peut acheter : clic sur la
fonction grisée ou sur « Ajouter un collaborateur », puis la fenêtre d'achat. Selon la façon dont l'abonnement est payé, l'achat se
règle par carte directement ; pour un abonnement payé par virement, la fenêtre propose de payer l'écart par carte ou
**« Parler à mon conseiller »**. Les autres utilisateurs ont le bouton « Parler à mon conseiller ». Jamais de prix de ta part
(voir § 3).

**Facturation (moyens de paiement et factures de Nextmotion).** Menu de l'**avatar** › **Facturation** (remplace l'ancienne
entrée « Mes factures Nextmotion » ; visible pour un administrateur de la clinique ou pour qui a le droit de voir les factures
d'abonnement). **Ne confonds pas** avec l'option « Facturation » (les factures que la clinique fait à ses patients, menu
Comptabilité) : ici, il s'agit de ce que **Nextmotion facture à la clinique**. Deux blocs : **Moyens de paiement** (« Ajouter un
moyen de paiement » : carte ou prélèvement SEPA ; « Définir par défaut » ; « Retirer ») et **Factures** (voir, « Télécharger »,
« Régler »). Seuls les administrateurs gèrent les moyens de paiement. Le moyen **par défaut** sert aux recharges (SMS, minutes
d'agent vocal) et au serveur privé, même si l'abonnement lui-même est payé autrement. Tu ne saisis jamais de numéro de carte ou
de compte : le client le fait lui-même à l'écran.

**WhatsApp.** Quatre conditions : l'option WhatsApp ; le téléphone connecté (Paramètres › Centre d'intégration › Intégration
native › WhatsApp) ; l'interrupteur **« Envoi WhatsApp »** (Paramètres › Communication › WhatsApp) ; des modèles activés.
Sans option, le serveur refuse l'envoi. Ne l'active jamais sans l'accord du client.

**Téléphonie IA (agent vocal).** Option « Agent vocal IA » ; écran Paramètres › Téléphonie ; minutes incluses chaque mois, plus
des minutes à la demande (onglet Forfait). Tu ne peux rien régler par outil : tu **guides**. Conseils : faire un **appel test**
avant de rediriger la ligne ; en France, laisser l'enregistrement audio désactivé sauf base légale documentée (texte de
l'écran). Sans l'option, le propriétaire peut l'ajouter lui-même (« Ajoutez l'agent vocal »). La page **Appels** a un onglet **« À revoir »**
(avec un compteur) pour les appels que l'agent n'a pas bien traités : le client y lit un conseil et peut le marquer réglé ou dire qu'il est
faux. Tu ne règles rien par outil.

**Nextmotion Local** (IA sur un ordinateur du cabinet). Ce n'est pas une option à lire : c'est un réglage de Paramètres › IA,
réservé aux utilisateurs qui ont le droit de gérer les machines. Il faut un Mac Apple silicon récent, allumé en permanence et
connecté. Ce qui tourne en local ne consomme pas de minutes. S'il est éteint, l'IA s'arrête (le client peut revenir
provisoirement sur « Dans le cloud »). Détails IA : skill Consult IA.

**Doctolib.** La **passerelle** Doctolib est proposée par défaut à tous les clients ; elle est **activée par Nextmotion** (pas
d'écran d'activation côté client : « répondez à l'e-mail de votre conseiller » ou bouée Support & tickets). L'**extension**
Doctolib (synchronisation instantanée des contacts et descente automatique des rendez-vous de Doctolib vers Nextmotion)
est réservée à l'offre **Scale** ; ne la promets pas aux autres clients et renvoie-les vers leur conseiller. Pas de carte Doctolib
dans le Centre d'intégration : l'accès aux outils Doctolib est une autorisation de collaborateur. Conséquence : quand la
passerelle est active, toute modification de catalogue part tout de suite vers Doctolib (voir le skill de configuration).

**Plusieurs cliniques.** Ne lis et n'écris que pour la clinique choisie. Les sièges et les SMS peuvent être partagés dans un
groupe. En mode groupe, un bandeau indique « Vous modifiez le groupe » ou « la clinique » : fais lire ce bandeau au client
avant d'écrire.

**Abonnement payé via l'App Store.** Si le client dit payer par l'App Store (son iPhone) : il gère son abonnement dans
**Réglages de l'iPhone › Abonnements**. Les factures d'abonnement et le changement d'offre en ligne ne sont pas disponibles
pour lui : renvoie vers son conseiller. Ne dis rien sur les prix des produits Apple.

**Fonction grisée (cadenas, « Débloquer »).** Voir `shared/regles-communes.md` § 9. Seul le propriétaire peut acheter en ligne ;
pour les autres : « Parler à mon conseiller ».

## 6. Ce que Claude ne fait pas
- Il n'achète ni ne recharge rien : il indique le chemin exact à l'écran.
- Il ne promet pas de remise, de geste commercial ni de date d'activation.
- Il ne crée pas de ticket : il indique la bouée **Support & tickets** ou Jarvis.
