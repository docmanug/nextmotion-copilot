# Le portail patient

Le **portail patient** est l'espace en ligne du patient (adresse patient.nextmotion.net). Il demande l'option **Portail patient** dans l'offre (sans elle, un cadenas apparaît
côté clinique). Il n'y a pas d'application patient dans l'App Store : le patient l'utilise dans son navigateur. Langue : celle du navigateur.
Tu **guides** : tu n'envoies pas d'e-mail au patient, sauf la demande de signature à distance d'un seul devis validé ou consentement en attente, selon la règle « Envoi d'une demande de signature à distance » de `shared/outils-connecteur.md` (`shared/donnees-et-confidentialite.md`).

## À quoi sert le portail (à dire simplement)
Le patient y **signe ses devis et ses consentements**, remplit son questionnaire de santé, voit ses rendez-vous et ses photos (celles que vous partagez), son plan de traitement,
ses ordonnances et ses factures, et vous écrit par chat (avec l'option chat/visio). Il peut prendre, modifier ou annuler un rendez-vous ; en le déplaçant, il peut choisir le praticien (`references/agenda.md`). Selon
les réglages de la clinique, certaines de ces rubriques sont masquées (voir plus bas).

## Ouvrir le portail à un patient [ordinateur]
1. À la création du patient (Patients → « Ajouter un patient »), laissez la case **« Créer l'espace patient »** cochée : « Le patient recevra un e-mail pour activer son espace personnel ».
   Il faut l'**adresse e-mail** du patient et l'option Portail patient.
2. La case est cochée par défaut selon la préférence **« Créer le portail patient par défaut »** (Paramètres → Mon compte → Mon profil). Si la clinique **ne veut pas** d'envoi automatique,
   décochez-la **avant** d'ajouter ou d'importer des patients.
3. Le patient reçoit l'e-mail « Activation du portail patient » : le lien n'est valable qu'un temps, et **seul le dernier e-mail fonctionne**.

## « Mon patient n'arrive pas à entrer dans son portail »
1. Vérifiez l'adresse e-mail du patient (⋮ → « Modifier les informations du patient »).
2. Dossier du patient → **icône du portail patient** sur l'en-tête bleu de la carte patient (un écran avec un téléphone ; barrée
   tant que le patient n'a pas activé son espace). Elle ouvre la fenêtre « Portail patient », qui affiche l'état et l'adresse
   e-mail du patient :
   - compte **pas encore activé** (« Portail non activé ») → bouton **« Renvoyer le lien d'invitation »** ;
   - compte **déjà activé** (« Portail actif depuis le … ») → bouton **« Renvoyer le lien de connexion »** (e-mail « Rappel du
     portail patient »), réservé aux collaborateurs qui en ont le droit ;
   - **sans adresse e-mail**, aucun lien ne peut partir : la fenêtre propose « Modifier les informations du patient ».
   Ces deux actions ne sont plus dans le menu ⋮ du dossier.
3. Dites au patient d'ouvrir le **dernier** e-mail reçu (les liens plus anciens ne marchent plus) et de regarder ses courriers indésirables.
4. Sinon, sur la page de connexion, il choisit **« Recevoir un lien de connexion par e-mail »** (lien à usage unique) ou « Mot de passe oublié ? ».
Si le patient ne reçoit rien : `references/messages-sms-whatsapp.md` (statut de livraison de l'e-mail), puis le support.
Plusieurs patients peuvent partager un compte (proches) : le patient choisit « Qui utilise le portail ? ».

## Ce que voit le patient (libellés tels qu'à son écran)
- **Accueil** « Bonjour, <prénom> » : **« À faire pour votre clinique »** (questionnaire « Quelques questions sur votre santé », « Devis à signer », « Consentement à signer »,
  « Document à compléter », « Document à lire »), **« Prochain rendez-vous »** (Modifier / Annuler, consignes avant et après, « Prendre un rendez-vous »), « Rejoindre la visioconsultation »
  (cinq minutes avant), « Une question ? Écrire à votre clinique », « Votre dossier ». À la première connexion, un écran « Bienvenue, <prénom> » liste ce qu'il reste à compléter (« Plus tard »).
- **Votre dossier** : « Devis et consentements », « Questionnaires », « Ordonnances », « Factures », « Photos et produits » (Photos, Produits utilisés), « Plan de traitement » (traitements, documents,
  notes du praticien), « Tous les documents ». Statuts : À signer, À compléter, En attente, Signé, Complété, Refusé. Il peut télécharger un PDF.
- **Chat** avec la clinique (texte et pièces jointes), notifications, **Mon profil** (lecture seule : « Pour modifier vos informations personnelles, contactez votre clinique »),
  guide d'utilisation et « Me déconnecter » dans le menu.
- **Ce qu'il ne fait pas** : modifier ses coordonnées (la clinique le fait), payer une facture en ligne (seul l'**acompte de réservation** se règle en ligne), recevoir des notifications sur son téléphone,
  passer une commande de produits.

## Faire signer un devis ou un consentement à distance
Un devis **peut** se signer à distance (depuis fin octobre 2026), à condition d'être **validé**. Deux chemins, au choix [ordinateur] :
1. **Le patient signe dans son portail** : il se connecte (lien d'invitation ou de connexion), ouvre « Devis à signer » puis ses consentements, qui s'enchaînent. Il faut l'option Portail patient et
   qu'il ait activé son espace.
2. **Vous l'envoyez en signature, sans compte** : pastille Devis (ou Consentement) → **« Envoyer en signature »** ; la fenêtre
   « Demande de signature » affiche le statut, l'adresse du destinataire (« L'invitation sera envoyée par email à … ») et ce que
   l'envoi coûte en crédits de signature. Chaque envoi utilise 1 crédit (500 inclus chaque mois) ; suivi et relance via
   « Demande de signature » (`references/devis-factures-encaissements.md`).

**Avant d'envoyer** : un e-mail part au patient. Montrez à la personne connectée (le client) le document et l'adresse qui recevra le lien, et
n'envoyez qu'après son oui explicite (Claude n'envoie rien tout seul : `shared/donnees-et-confidentialite.md`).

**Ce qui est possible, et ce qui ne l'est pas** (établi dans le code)
- Un **devis** doit être **validé** (pas un brouillon, pas un devis déjà accepté ou refusé). Un **consentement** doit être **en
  attente de signature** (pas déjà signé, pas un document importé). Sinon : « Ce document n'est pas en attente de signature ».
- Le patient doit avoir une **adresse e-mail** (« Ajoutez une adresse email au dossier du patient avant d'envoyer une invitation à signer »).
- **Refusés** : un devis dont le modèle demande le parcours de signature en deux étapes du portail (« Ce devis nécessite le
  parcours de signature en deux étapes du portail patient »), un devis en signature certifiée, et un document que le médecin ou
  l'émetteur n'a pas encore signé quand le modèle l'exige (« Le médecin doit signer ce document avant qu'il puisse être envoyé au
  patient »). Dans ces cas, le patient signe dans son portail ou à l'écran.
- **Un renvoi remplace le lien précédent** une fois le nouvel e-mail parti ; deux envois pour le même document doivent être
  espacés d'**une minute** (« Veuillez attendre une minute avant de renvoyer l'invitation »). « Annuler la demande » désactive le
  lien (« Le patient ne pourra plus signer avec ce lien »). Le lien est valable **7 jours** ; ensuite le statut est « Lien de signature
  expiré ». Un échec d'envoi se voit : « Échec de l'envoi de l'email de signature ». Sans crédit : « Plus de crédits de signature ».

**Ce que fait le patient, étape par étape** (aucun compte, aucun mot de passe) : il ouvre le lien reçu par e-mail, dans la langue
de son profil ; la page lui dit « <clinique> vous a envoyé ce document à signer » et lui montre le **document exact** en PDF ;
pour un consentement avec questionnaire, il clique « Répondre aux questions » puis « Continuer » ; il clique « Signer », trace sa
signature et valide. L'écran affiche « Votre document est signé » (« <clinique> l'a bien reçu »). Côté clinique, un devis passe
en **accepté** et un consentement en **signé**, avec son PDF régénéré, sans rien faire. Un lien déjà utilisé, annulé ou expiré
affiche un message et invite à redemander un lien à la clinique.
En présentiel, la signature se fait à l'écran (ordinateur ou iPad : `references/app-iphone-ipad.md`).

## Choisir ce que voient les patients dans le portail
Paramètres › **Mon compte** › onglet **Portail patient** (« Ce que vos patients voient sur leur portail ») : une rubrique masquée disparaît
du portail pour **tous** les patients de la clinique ; les documents restent dans le dossier, rien n'est supprimé. Chaque
changement s'enregistre tout de suite ; « Voir tout » réaffiche tout ; le compteur dit « n rubriques sur 10 affichées ». Trois groupes :
- **Accueil** : « Rendez-vous » (prochain rendez-vous, passés, modifier ou annuler), « Messagerie » (masquée, les visioconsultations
  ne se rejoignent plus depuis le portail) ;
- **Documents** : « Plan de traitement », « Devis et consentements » (masquée, **les patients ne signent plus depuis le
  portail**), « Questionnaires », « Ordonnances », « Factures » (factures et avoirs à télécharger) ;
- **Photos et produits** : « Photos et vidéos », « Comparaisons d'images », « Produits utilisés ».
Si un patient ne voit plus une chose, vérifier d'abord cet onglet.

## Les photos : le patient ne voit que ce que vous partagez
« Mon patient ne voit pas ses photos » → **les avez-vous partagées ?** Dossier du patient → section **Journal** → ligne de la photo ou du montage → **« Partagez »**. Sans partage, il ne voit rien.
Le lien « Avant / Après » envoyé par e-mail est une page à part, protégée par un lien personnel.

## Le questionnaire d'antécédents dans le portail
Le patient le remplit lui-même si la clinique l'ouvre : Paramètres → **Antécédents**.
- Cochez, sous **chaque question**, la case qui l'ouvre au patient.
- Bouton « Paramètres » de la page : activez « Afficher automatiquement ce questionnaire après la première ouverture du portail patient » et « Rendre accessible ce questionnaire depuis le portail patient ».
  « Utiliser le modèle par défaut » repart d'un questionnaire standard.
- À la fin, la signature est demandée. Le patient voit « Commencer » puis « Envoyer mes réponses ».
Ces cases se cochent à l'écran.

## Réservation en ligne
La page où vos patients réservent (adresse du type patient.nextmotion.net/book/…) est hébergée par le portail. Le patient reçoit un e-mail de vérification, puis des e-mails pour modifier,
annuler ou confirmer (« Je confirme »). Un acompte peut être demandé (« Régler l'acompte »). Réglage des motifs réservables : mode configuration ; gestes d'agenda : `references/agenda.md`.

## Tutos et guides à nommer (titres à confirmer avec `find_guide`)
Guides Jarvis : « Renvoyer le lien de connexion au portail patient ». Pour montrer le geste « Inviter un patient dans son espace patient » ou « Faire signer un consentement à distance », demande à
Jarvis (« montre-moi comment inviter un patient dans son espace »).
