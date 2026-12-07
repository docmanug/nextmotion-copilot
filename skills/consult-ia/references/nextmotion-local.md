# Nextmotion Local : l'IA et les données sur un ordinateur du cabinet

> Règles de données : `shared/donnees-et-confidentialite.md`. Pannes de Nextmotion Local : `references/depannage-ia.md`.
> Tu **guides** (aucun outil ne pilote l'ordinateur). Seul le webhook « Nextmotion Local » peut être créé par toi (§ 5).
> Nextmotion Local fait **trois choses**, qu'il ne faut pas mélanger : l'**assistance à distance** (§ 6 et § 7), l'**IA
> du cabinet** (§ 1 à § 5) et la **copie de vos données** (§ 8). Elles s'installent par étapes : l'assistance et la copie
> n'exigent pas les fonctions IA.

## 1. À quoi ça sert
Au lieu de passer par les fournisseurs d'IA de Nextmotion (le « cloud »), l'IA tourne **sur un Mac de la clinique**.
- Ce qui tourne sur le Mac : la transcription de Consult IA et de la dictée, les résumés, les suggestions, les
  questionnaires, les modèles (texte et photos). La barre ⌘K et Jarvis (texte) suivent le même réglage.
- **Aucune minute Copilot IA n'est décomptée** (pastille « Sur l'ordinateur du cabinet » à la place du compteur).
- Ce que dit l'écran : « Les données patients restent dans vos locaux. Si l'ordinateur est hors ligne, les
  fonctionnalités d'IA s'arrêtent au lieu de basculer vers le cloud. »
- Pour toute question de confidentialité, réponds avec **ces phrases d'écran** et la phrase d'hébergement de
  `shared/donnees-et-confidentialite.md`. Ne promets rien d'autre sur la conformité ; pour un avis juridique :
  le responsable de la protection des données (DPO) de la clinique ou le support.

## 2. Prérequis
- Pour les **fonctions IA** : un **Mac Apple silicon**, sous **macOS 27 ou plus récent**, avec un **compte
  administrateur** du Mac et **au moins 30 Go d'espace libre**. Si le Mac ne convient pas, le menu de Nextmotion Local
  l'écrit (« Nécessite macOS 27 ou plus récent », « Il faut au moins 30 Go d'espace libre »).
- Pour le **seul** Nextmotion Local (assistance à distance, copie des données) : tout Mac Apple silicon sous macOS 13 ou
  plus récent, ou tout PC sous Windows 10 ou 11. Un PC Windows **ne fait pas tourner l'IA**.
- Le Mac de l'IA reste **allumé, sorti de veille et connecté à Internet** en permanence (l'installateur règle la mise en veille).
  Ne donne **aucune recommandation de mémoire vive** : si on te la demande, dis que Nextmotion la précise à la
  demande et renvoie vers le conseiller.
- Si le réseau du cabinet filtre le trafic : autoriser le trafic **UDP sortant sur le port 51820** (à demander à la
  personne qui gère le réseau).
- **Plusieurs ordinateurs** peuvent être reliés à une clinique, mais **un seul fait tourner l'IA** à la fois (§ 3,
  « Changer d'ordinateur d'IA »).
- Côté Nextmotion : l'utilisateur qui installe doit avoir le droit de **gérer l'IA locale** (compte administrateur).
  Sinon l'écran dit « Demandez à un administrateur l'accès à l'IA locale. »

## 3. Installer, pas à pas
Sur le **Mac du cabinet**, dans un navigateur, ouvrir app.nextmotion.net :
1. **Paramètres › IA › Où s'exécute l'IA**, choisir **Sur un ordinateur de la clinique**. L'écran rappelle que l'IA
   tourne sur un Mac Apple silicon sous macOS 27 ou plus récent, et propose **Télécharger pour Mac**. (Le même
   installateur est sur la page **Assistance à distance**, § 7.)
2. Ouvrir le fichier téléchargé.
3. Saisir le **mot de passe administrateur du Mac** quand il est demandé.
4. À la fin, un **onglet Nextmotion** s'ouvre : « Autoriser cet ordinateur pour *votre clinique* ? ».
5. Saisir le **code à 6 chiffres affiché par l'installateur** sur le Mac. Nextmotion ne l'envoie jamais par e-mail ni
   par message.
6. Cocher « J'ai compris et je suis habilité(e) à autoriser cet ordinateur pour la clinique », puis **Autoriser** :
   « Ordinateur autorisé ».
7. **Se déconnecter** ensuite de Nextmotion sur ce Mac (« Se déconnecter de cet ordinateur »).
8. Attendre : la connexion se fait « généralement dans les deux minutes ».
9. **Installer les fonctions IA** (second paquet, facultatif) : dans la barre des menus du Mac, cliquer sur l'icône
   **Nextmotion**, puis sur la **roue dentée**, puis **Installer les fonctions IA…**. Ce paquet ajoute le moteur d'IA, la
   dictée et les automatisations n8n ; les modèles d'IA (environ 18 Go) se téléchargent ensuite (« Téléchargement du
   modèle d'IA : N % »). Après cela, **le Mac ne se met plus en veille** et redémarre seul après une coupure de courant.
   Seul un administrateur du Mac peut l'installer ou le retirer (« Retirer les fonctions IA… » : l'assistance à
   distance continue de fonctionner).

**Changer d'ordinateur d'IA.** Quand plusieurs ordinateurs ont les fonctions IA, **Paramètres › IA** montre celui qui
fait tourner l'IA (badge « Fait tourner l'IA de la clinique ») et un bouton **Utiliser pour l'IA** sur les autres. Après
confirmation, les demandes d'IA et de dictée vont au nouvel ordinateur ; les automatisations n8n créées sur l'ancien
**restent sur l'ancien**. Il n'y a **toujours qu'un seul « serveur IA »** pour la clinique.

**Sécurité :** seul un administrateur de la clinique autorise un ordinateur, **jamais à partir d'un lien ou d'un code
reçu d'un tiers**. Les liens sont à usage unique et expirent.

Erreurs possibles : « Ce lien est invalide ou a déjà été utilisé » ou « Ce lien a expiré » (relancer l'installateur) ·
« Ce code ne correspond pas à celui affiché sur l'ordinateur » (ressaisir le code du Mac) · « Seuls les utilisateurs
autorisés à gérer les ordinateurs de la clinique peuvent autoriser un ordinateur » (un administrateur doit le faire) ·
« L'installateur n'est pas encore disponible » (réessayer plus tard, support si cela dure).
Si l'ordinateur reste « En attente de la première connexion », le réseau du cabinet bloque peut-être le trafic UDP
sortant sur le port 51820 (voir `references/depannage-ia.md` § 6).

## 4. Les états et le choix cloud / local
États dans Paramètres › IA : **Connecté** · **En attente de la première connexion** · **Hors ligne**, avec des lignes
« Le moteur d'IA est prêt / démarre / est arrêté », « La dictée est prête / en cours d'utilisation / démarre /
est arrêtée », « Version … ».

| Choix | Ce que dit l'écran | À savoir |
|---|---|---|
| **Dans le cloud** | « Traité par les fournisseurs d'IA de Nextmotion » | Des minutes sont décomptées ; rien à installer |
| **Sur un ordinateur de la clinique** | « Les données patients restent dans vos locaux… » | Pas de minutes ; **pas de repli automatique** vers le cloud |

- La bascule est **instantanée** et **sans perte de données**, dans les deux sens.
- On ne peut passer en local **que si l'ordinateur est « Connecté »**. Retour au cloud : toujours possible.
- **Conseil :** gardez le cloud tant que le Mac n'est pas installé et vérifié ; ne passez en local qu'une fois « Connecté ».
- Si le Mac est hors ligne, l'IA est arrêtée (Consult IA, dictée, Jarvis, ⌘K) : proposez de repasser provisoirement
  sur **Dans le cloud**.

## 5. Automatisations (n8n) sur le Mac
Le Mac fait aussi tourner **n8n**, un éditeur d'automatisations (« quand il se passe ceci, fais cela »).
1. Sur le Mac : application de barre de menus **Nextmotion Local** › **Ouvrir n8n**.
2. Créer un workflow avec un déclencheur **Webhook** ; copier l'**URL de production** (de la forme
   `http://localhost:5678/webhook/…`). L'URL « test » ne répond que si l'éditeur est ouvert.
3. **Paramètres › Centre d'intégration › Webhooks** : créer un webhook, choisir l'événement (par exemple Patient créé,
   Devis accepté, Facture validée, Rendez-vous mis à jour, Visite créée), puis **Envoyer vers : Nextmotion Local** et
   coller l'URL de production. Seules les adresses **localhost** ou **127.0.0.1** sont acceptées.
4. **Par outil, tu ne peux créer que les webhooks patient, devis, facture et paiement** (`oapi_clinic_webhook_create`,
   destination `nextmotion_local`, après récapitulatif et accord). Pour « Visite créée », « Rendez-vous mis à jour » ou
   « Demande d'avis envoyée », guide le client à l'écran (étape 3). Si l'écran répond que l'adresse n'est pas celle de
   l'ordinateur, dis : « Nextmotion Local ne livre qu'à un service de ce Mac : utilisez localhost. »
5. Alternative : le **serveur privé** (Paramètres › Serveur privé).
**Rappel :** un webhook « Visite créée » reçoit le texte des consultations enregistrées par l'IA : c'est une donnée de
santé, d'où l'intérêt de la livrer à ce Mac plutôt qu'à un service externe.

## 6. Assistance à distance, retrait, mises à jour
- **Assistance à distance.** Si le support Nextmotion doit voir ou prendre la main sur l'ordinateur, c'est possible
  **seulement quand quelqu'un sur place a démarré une session** : sur un Mac, icône Nextmotion dans la barre des menus ›
  **Assistance à distance › Démarrer une session** ; sous Windows, icône près de l'horloge (cliquez sur ^ si vous ne la
  voyez pas) › **Démarrer une session…**. Seul un administrateur de l'ordinateur peut la démarrer ou l'arrêter. Pendant
  la session, l'assistance peut voir et contrôler l'écran, **sans redemander l'accord**, et la session reste active, même
  après un redémarrage, **jusqu'à ce que quelqu'un clique sur Arrêter** dans le même menu. **Ne propose jamais de la
  démarrer** si le client ne l'a pas décidé. Elle est visible dans Paramètres › IA (« L'assistance Nextmotion peut se
  connecter jusqu'à … »), sur la page Assistance à distance (« Session d'assistance en cours », § 7) et dans
  « Historique de l'assistance… ». N'en dis pas plus sur les outils internes.
- **Changer d'ordinateur ou arrêter, dans cet ordre :** (1) repasser sur **Dans le cloud** ; (2) **Retirer
  l'ordinateur** (Paramètres › IA, ou menu de l'avatar › **Assistance à distance** › bouton **Retirer l'ordinateur**) ;
  (3) désinstaller sur le Mac (menu Nextmotion Local › « Désinstaller Nextmotion Local… », refusé tant que des photos
  ou vidéos de patients sont stockées sur ce Mac ; la copie des données est supprimée avec lui) ; (4) **sauvegarder
  avant** les workflows n8n, ils sont supprimés. Un ordinateur retiré est définitivement déconnecté : pour le
  réutiliser, relancer l'installateur. Pour finir une désinstallation, l'écran dit : « retirez cet ordinateur dans
  Nextmotion : menu de votre profil → Assistance à distance ».
- **Mises à jour** : automatiques ; la version s'affiche dans Paramètres › IA et dans la liste des ordinateurs. Quand
  une nouvelle version est disponible, le menu de Nextmotion Local indique « Mise à jour disponible » avec un bouton
  **Mettre à jour** (il répond « L'IA est en cours d'utilisation. Réessayez dans un instant » si une consultation est
  en cours). Les mises à jour automatiques se coupent ou se rallument dans ce même menu.

## 7. La page « Assistance à distance » : les ordinateurs de la clinique
**Où :** menu de votre **avatar** (en haut à droite) › **Assistance à distance**, ou, dans le panneau **Support &
tickets**, la phrase « Besoin qu'on intervienne sur un de vos ordinateurs ? » › **Assistance à distance**.
La page contient, de haut en bas :
- **Démarrer une session** : le rappel des gestes ci-dessus (icône Nextmotion sur l'ordinateur, Démarrer une session).
- **Les ordinateurs de votre clinique** (visible avec le droit de gérer les ordinateurs) : pour chacun, son nom, sa
  version et des badges : **IA installée**, **Fait tourner l'IA de la clinique**, **Contient la copie des données**,
  **Session d'assistance en cours**. Un bouton **Retirer l'ordinateur** (droit de modification requis). Si la liste ne
  charge pas : « Impossible de charger les ordinateurs de votre clinique. »
- **Vos données pour votre IA** (§ 8).
- **Ajouter un ordinateur** : Mac Apple silicon sous macOS 13 ou plus récent, ou PC sous Windows 10 ou 11. Sur le PC,
  si le navigateur dit que le fichier est peu téléchargé, choisir de le **conserver** ; si Windows dit avoir protégé le
  PC : **Informations complémentaires**, puis **Exécuter quand même**. Ouvrir la page **sur l'ordinateur à ajouter**,
  télécharger, ouvrir, puis approuver l'ordinateur avec le code affiché (même règle de sécurité qu'au § 3 : jamais un
  code reçu d'un tiers).
Tu **guides** : tu ne démarres pas de session et tu n'ajoutes pas d'ordinateur toi-même.

**Un groupe de cliniques.** Dans la vue de groupe, la même page liste **Les ordinateurs du groupe**. Un administrateur du
groupe y approuve un ordinateur en choisissant **Tout le groupe** : cet ordinateur peut alors garder la copie des données
des cliniques du groupe (la première copie peut prendre plusieurs heures) et faire tourner l'IA de celles qui n'ont pas
leur propre ordinateur. Tant que l'ordinateur du groupe fait tourner l'IA, la clinique n'en propose pas un autre
(« L'ordinateur de votre groupe : les administrateurs de votre groupe le gèrent »). Le retirer arrête l'IA des
cliniques qui en dépendent, jusqu'à un autre ordinateur ou un retour au cloud.

## 8. La copie de vos données, Jarvis et votre propre IA
**La copie.** Sur l'ordinateur, icône Nextmotion › ligne **Données** › **Activer…** (Mac : un administrateur du Mac ;
sous Windows, nom et mot de passe d'un administrateur). Une copie des données de la clinique (patients, rendez-vous,
soins, factures, notes, documents) est gardée dans un dossier de l'ordinateur et mise à jour toutes les quelques
minutes. Ajoutez la synchronisation des **Photos** et des **Vidéos** si le client le veut, une fois la copie active (si la place
manque sur l'ordinateur, l'écran le dit et les téléchargements attendent). États : « Désactivées », « Synchronisation N % », « À jour à … », « En attente de
connexion », « Mise à jour de Nextmotion Local requise ». **Désactiver…** supprime la copie de cet ordinateur, rien ne
change dans Nextmotion, et on peut la réactiver. **Toute personne qui utilise l'ordinateur peut ouvrir ce dossier** : dis
au client d'activer FileVault (Réglages Système) pour protéger la copie en cas de perte ou de vol du Mac. Donnée de
santé : applique `shared/donnees-et-confidentialite.md`, sans rien promettre de plus.

**Jarvis sur la copie.** Quand la copie est active sur l'ordinateur qui fait tourner l'IA de la clinique, **Jarvis peut
répondre à partir de ces données** (patients, rendez-vous, chiffres, fichiers), en lecture seule. Ce n'est offert qu'aux
personnes qui ont l'autorisation **« Peut lire les données de l'ordinateur IA »** (Paramètres › Collaborateurs ›
fiche › autorisations, section **Jarvis**) ; pour un cadre de groupe, elle porte sur toutes les cliniques du groupe. Si
Jarvis ne répond pas sur les patients ou les chiffres : copie non activée, IA de la clinique dans le cloud, ordinateur
hors ligne, ou autorisation manquante. Ne présente pas ces réponses comme définitives : le client **vérifie** avant d'agir.

**Votre propre IA (OpenCode, Codex, Claude Code).** Sur la page **Assistance à distance**, section **Vos données pour
votre IA**, une fois la copie active sur un **Mac** : le client ouvre son outil d'IA sur ce Mac, y **colle la phrase**
affichée (bouton **Copier la phrase**) qui installe « Nextmotion IA », avec une courte vidéo à côté. Pour qui préfère le
Terminal : **Copier la commande**. Un emplacement « Nextmotion IA » apparaît ensuite dans le Finder : il l'ouvre dans son
outil d'IA et pose sa question. L'outil **lit la copie et ne modifie rien** ; les questions et les réponses passent par
l'abonnement du client à cet outil, **rien n'est envoyé à Nextmotion**. Pour le moment, **sur Mac seulement** : si la
copie est sur un PC Windows, l'écran le dit et demande d'activer Données sur un Mac. Aucune copie nulle part : « Aucun de
vos ordinateurs ne garde encore une copie de vos données. », avec les gestes pour l'activer.
