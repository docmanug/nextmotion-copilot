# Messages, SMS, WhatsApp, appels et leads

Tu **guides** : tu n'envoies jamais de message, SMS, WhatsApp ou e-mail à un patient (seule exception : la demande de signature à distance, règle de `shared/outils-connecteur.md`) (`shared/donnees-et-confidentialite.md`).
Tout se passe sur [ordinateur] sauf mention.

## Écrire à un patient
Deux chemins : barre de gauche → **Messages**, ou depuis le dossier du patient ⋮ → **« Envoyer un message »** (ouvre la bonne conversation).
- À gauche, la liste des contacts (recherche, messages non lus). Au centre, la conversation : texte, émojis, pièces jointes.
- En bas : **« Envoyer via : »** choisissez le canal : **message interne** (le patient le lit dans son portail), **SMS**, **WhatsApp**.
- Autres boutons : « Appel audio » / « Appel vidéo » / « Visioconsultation » (le patient reçoit un lien « Rejoindre la visioconsultation »,
  valable un temps limité), « Donner un rendez-vous », « Accéder au dossier patient ».
- Les réponses par SMS ou WhatsApp arrivent dans la bonne conversation.

### Un canal n'est pas proposé ? Les causes
| Canal absent ou grisé | Cause probable | Que faire |
|---|---|---|
| **WhatsApp** avec un cadenas | Votre offre n'inclut pas WhatsApp | Cliquer le cadenas ; le propriétaire peut le débloquer |
| **WhatsApp** sans cadenas, mais ne part pas | Aucun téléphone n'est connecté à WhatsApp | Paramètres → **Centre d'intégration** : connecter le téléphone (scanner le code QR avec WhatsApp). Paramètres → **Communication** → onglet WhatsApp : l'interrupteur « Envoi WhatsApp » doit être allumé (le texte sous l'interrupteur dit si aucun téléphone n'est connecté) |
| **SMS** absent | Interrupteur « Envoi de SMS » éteint, ou plus de crédits | Paramètres → Communication → SMS : « Envoi de SMS » (éteint par défaut) ; sous-onglet Crédits → « Recharger » |
| Aucun canal SMS/WhatsApp pour ce patient | Le patient n'a pas de numéro de téléphone | Ajouter son numéro dans « Modifier les informations du patient » |
| Message interne seul | Le patient n'a pas activé son portail | `references/portail-patient.md` |
Un patient « WhatsApp uniquement » n'a que ce canal. Les numéros doivent être au **format international** (+33…).
**WhatsApp ne part plus alors que tout était réglé ?** La liaison avec le téléphone a pu se couper. Paramètres → Centre d'intégration → WhatsApp : si le téléphone n'est plus connecté,
scannez de nouveau le code QR avec WhatsApp (le téléphone du cabinet, application ouverte). Les modèles WhatsApp n'ont ni objet ni limite de caractères de SMS.

## Mes patients ne reçoivent pas les SMS
Dans cet ordre :
1. **L'interrupteur d'envoi** : Paramètres → Communication → onglet SMS → « Envoi de SMS ». Éteint par défaut : acheter un pack ne l'allume pas.
2. **Les crédits** : en haut de l'écran, la pastille « n crédits SMS restants ». À zéro, un bandeau dit « Plus de crédits SMS : les SMS de rendez-vous
   ne partent plus ». Un bandeau « Il vous reste n SMS… » avertit environ deux semaines avant la fin.
3. **Un achat en attente** : un paiement par prélèvement SEPA reste « En attente » puis passe à « Réglé » (Paramètres → Communication → SMS,
   sous-onglets Crédits et Consommation). Les SMS en attente partent dans la minute qui suit la confirmation.
4. **Le numéro du patient** : au format international, sans faute.
5. Toujours rien : l'historique est dans l'onglet **Messages** (SMS), puis le support (`references/support-et-assistance.md`).
**Recharger** : sur le bandeau ou la pastille, « Recharger ». « Me le rappeler plus tard » masque le bandeau jusqu'au
lendemain ; « Ne plus afficher » le retire. Toute question de prix : renvoyez au conseiller.
**Le décompte** : un crédit couvre un SMS de 160 caractères au plus, puis un crédit par tranche de 153 caractères. Sous chaque modèle SMS, un compteur donne la longueur
une fois le nom, le soin et la date insérés, et le nombre de crédits par envoi (« Retirez n caractères pour utiliser un crédit de moins »). Le bandeau indique aussi
pour combien de temps il reste des SMS au rythme actuel ; il passe en alerte quand il reste environ deux semaines d'envois.
**La recharge automatique** : Paramètres → Communication → SMS → sous-onglet **Crédits**, carte « Recharge automatique » : « Quand il reste moins de… SMS, ajouter… » (on choisit le seuil et la
quantité), puis « Activer ». Elle est prélevée sur le moyen de paiement par défaut, une fois par semaine au plus. Il faut avoir enregistré une carte ou un compte (menu de l'avatar → **Facturation**) ;
seul un administrateur de la clinique peut l'activer ou la changer. Le sous-onglet **Consommation** montre les SMS par semaine et par modèle
(« Raccourcir » sur un modèle qui coûte deux crédits), et **Messages** la liste des SMS envoyés ou non envoyés, exportable en CSV.
Le **nom de l'expéditeur** des e-mails se règle dans la carte « Envoi d'e-mails » (voir plus bas) ; pour les SMS, c'est l'« Objet » de chaque modèle (11 caractères
maximum, Paramètres → Communication → SMS → Modèles).

## « Envoi d'e-mails » : expéditeur et adresse de réponse
Paramètres → **Communication** → onglet **Emails** : en haut, la carte **« Envoi d'e-mails »**. Elle contient l'interrupteur d'envoi (éteint, aucun e-mail ne part vers les patients,
même avec des modèles activés), le **« Nom de l'expéditeur »** (celui que le patient voit, par exemple « Dr. Dupont » ou « Clinique Paris », 64 caractères au plus) et l'**« Adresse e-mail pour les réponses »**.
Le bouton **« Modifier »** change l'un ou l'autre ; réservé à un administrateur de la clinique.
- **Les réponses d'un patient n'arrivent pas** : regardez d'abord cette carte. Sans adresse pour les réponses, elle affiche « Aucune pour l'instant : ajoutez-en une pour recevoir les
  réponses de vos patients ». Saisissez l'adresse de la clinique, enregistrez, puis demandez au patient de répondre de nouveau.
- Le nom d'expéditeur ne passe donc plus par le support.

## Les e-mails d'un patient dans Nextmotion
Les e-mails échangés avec un patient peuvent apparaître dans son dossier, sans quitter Nextmotion.
- **Connecter une boîte** : Paramètres → **Centre d'intégration** → carte **« Email »** → « Ajouter une boîte mail » : « Boîte mail partagée de la clinique » (l'adresse de l'accueil, par exemple)
  ou « Ma propre boîte mail ». Pour Gmail ou Google Workspace, **« Se connecter avec Google »** suffit : un clic, on choisit le compte Google qui reçoit les e-mails. Les autres
  fournisseurs (iCloud, OVH, Orange…) passent par « Autre fournisseur » : adresse, mot de passe d'application quand le fournisseur en demande un, et serveur sortant (SMTP). Ne demandez ni ne répétez jamais un mot de passe.
- **Réglages de la boîte** : « Historique à importer » (nouveaux e-mails seulement, ou 1, 3, 6, 12, 24 mois), « Qui peut lire ces emails », enregistrement des pièces jointes dans les documents du patient,
  et « Créer un lead quand une personne sans dossier patient écrit » (éteint par défaut : un formulaire du site ou un e-mail d'un inconnu devient alors un lead, texte compris, lisible par tous ceux qui ouvrent les Leads).
  Seul le propriétaire d'une boîte personnelle change ses réglages. Une boîte dont la connexion a expiré affiche « Reconnecter ».
- **Lire et répondre** : dans **Messages**, la conversation d'un patient a un onglet **« Emails »** ; « Nouvel e-mail » écrit au patient depuis la boîte partagée ou la vôtre, et l'on répond dans le même fil.
  Il faut une adresse e-mail dans le dossier du patient. Une boîte personnelle d'un collègue est en lecture seule : « répondez depuis votre messagerie ».
- **Retrouver d'anciens e-mails d'un patient** : dossier du patient → ⋮ → **« Retrouver les anciens emails »** ; ils arrivent dans le Journal en quelques minutes.
- Seuls les e-mails échangés avec des patients sont importés.

## Savoir si un e-mail est bien arrivé
Dans le dossier du patient, section **Journal** : cliquez l'e-mail envoyé. Sa fiche (Titre, De, À, Type) se termine par **« Statut de livraison »** :
une ligne par étape, pastille verte = remis, rouge = erreur. Cela suffit pour répondre à « je n'ai rien reçu ». Pour un devis ou un consentement
envoyé en signature, la pastille propose « Demande de signature » (statut, « Renvoyer l'invitation »). Pour une ordonnance, la pastille indique
« Envoyées le… ». La fiche se met à jour en direct.

## Demande d'avis
⋮ → **« Envoyer une demande d'avis positif »** : un message avec le lien d'avis de la clinique part au patient. À faire après une
consultation qui s'est bien passée. Si l'écran répond « Votre clinique n'a aucune URL d'avis configurée », renseignez-la
dans Paramètres → Mon compte → Ma clinique (« URL de demande d'avis positifs »). Un cadenas = fonction hors offre.
Les e-mails automatiques partent au nom du cabinet ; le nom de l'expéditeur se change dans la carte « Envoi d'e-mails » (Paramètres → Communication → Emails).

## Appels
Barre de gauche → **Appels** : l'historique des appels entrants, sortants et manqués (filtres par statut et période, recherche).
- Sur un appel : résumé et transcription, « Écouter l'enregistrement », **« Rappeler »**, **« Relance SMS »** / **« Relance WhatsApp »**
  (modèles rapides signés du nom de la clinique), « Planifier un rendez-vous », « Enregistrez cet appelant comme lead ».
- « Ajouter un appel » pour noter un appel à la main. **« Analyses »** : volume, durée moyenne, conversion en rendez-vous.
- **« Exporter »** : CSV, Excel ou PDF, à l'heure du cabinet. Un téléphone est intégré au navigateur (clavier, raccrocher, couper le son).
- Pour **retrouver et relancer un appelant** : filtre « Manqués » → ouvrez l'appel → Rappeler, ou Relance SMS / WhatsApp.
- Assistant vocal, onglet « À revoir » de cette page, réglages Paramètres → Téléphonie et dépannage : `references/telephonie.md`.

## Leads
Un **lead** est une personne qui vous a contactée sans être encore patiente. Barre de gauche → **Leads** : « Leads à traiter », recherche,
**« Créer un lead »** (Prénom, Nom, Email, Tél, Notes). Autres entrées : ⌘K → « Nouveau lead », ou depuis un appel.
Un message **WhatsApp** reçu d'un numéro sans dossier patient crée lui-même un lead (nommé d'après son nom WhatsApp, avec le texte du message dans les notes) ; le numéro d'un collaborateur n'en crée pas.
Un lead se **convertit en patient** quand il prend rendez-vous. Sur l'iPhone/iPad [iPhone/iPad] : onglet Leads (menu « Autre »), liste ou pipeline,
« Nouveau lead », « Convertir en patient », notification sur le téléphone.

## Sur l'iPhone / l'iPad [iPhone/iPad]
Fiche patient → onglet **Chat** (ou bouton éclair → « Chat », si le patient a un contact) : conversations Interne / SMS / WhatsApp, pièces jointes
(Photothèque, Caméra, iCloud, « Scanner un document »), visio programmée. Il faut l'option Portail patient et l'option chat/visio.

## Tutos et guides à nommer (titres à confirmer avec `find_guide`)
Tutos IA : « Activer WhatsApp et paramétrer les messages automatiques » · « Consulter les appels et activer la téléphonie » · « La messagerie »
· (iPhone) « Écrire à vos patients par chat » · « Leads : traiter une demande en une minute ». Guides Jarvis : « Écrire à un patient depuis son dossier »
· « Recharger vos crédits SMS » · « Suivre la consommation et les envois de SMS » · « Suivre vos achats de crédits SMS en attente » · « Masquer l'alerte
« Aucun crédit SMS » » · « Exporter le journal d'appels ».
