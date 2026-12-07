# Nouveautés de Nextmotion, à jour au 7 décembre 2026

<!-- a-jour-au: 2026-12-07 -->

> Ce qui est en production depuis octobre 2026. Une ligne par nouveauté, la plus récente en premier : ce qu'elle apporte à la
> clinique et où la trouver. À lire quand le client dit « c'est nouveau ? », « je ne vois plus… » ou « vous pouvez faire… ».
> Les chemins d'écran complets sont dans `shared/chemins-doctor-portal.md`. Mêmes règles de copie que partout : vouvoiement,
> jamais de prix, nouvelle interface seulement. Si la clinique ne voit pas une nouveauté, elle n'a peut-être pas la bonne
> option, le bon droit, ou la dernière version de l'application : ne promettez rien, guidez.
> **Pilotes** (Synchronisation vers Doctolib, « Bilan de vos consultations ») : à nommer comme des pilotes si le client en parle, jamais à proposer.
> **Photos qui ne partent pas depuis l'iPhone ou l'iPad** : un chantier est ouvert, ne dites jamais que c'est réglé.

## Décembre 2026

- **Rendez-vous suspendus par une absence** : un rendez-vous couvert par une absence apparaît grisé, nom barré, avec la mention
  « Suspendu », et le patient ne reçoit plus de rappel pour lui. Il redevient normal quand l'absence est retirée. Une absence
  ne remet pas « présent » un rendez-vous déjà noté absent. Au survol d'une absence : détails et notes. Où : Agenda.
- **Supprimer une seule date d'une absence récurrente** : à la suppression, choisir « Cette date uniquement » (proposé par
  défaut) ou toutes les dates. Où : Agenda, clic sur l'absence.
- **Recherche de patient dans l'agenda** : elle affiche la date de naissance, le téléphone et l'e-mail, pour éviter les homonymes.
- **Consult IA : choisir la visite où classer l'enregistrement** : dans la fenêtre Copilot IA du dossier patient, on choisit une
  visite existante ou une nouvelle visite. Utile quand l'enregistrement est tombé dans la mauvaise visite.
- **Acomptes** : le modèle de facture se choisit avant le paiement d'un acompte, et « Valider » fonctionne sur un brouillon
  qui contient des acomptes.
- **Remises** : la remise globale saisie en facturant un devis accepté est bien appliquée, la remise unitaire aussi. Le prix
  d'une ligne de soin montre le prix après remise globale et code promo.
- **Exports comptables** : ils tournent en arrière-plan (avancement dans un coin de l'écran) et les exports de factures et
  d'avoirs peuvent masquer l'identité des patients.
- **Documents** : « Télécharger le PDF » enregistre bien le fichier. Le numéro de page (« Page X / Y ») peut s'insérer dans le
  pied de page des modèles.
- **Visites et notes masquables** : on peut les cacher aux collègues qui n'ont pas la permission, et aux comptes assistant.
  Où : Paramètres › Collaborateurs, permissions.
- **Historique des visites** : il ne compte que les vraies visites, et les champs facultatifs créés par la clinique se remplissent
  dans le dossier.
- **Points d'injection** : l'unité (U ou ml) se choisit sur la ligne de chaque produit.
- **Rapports** : visites par type de visite (« Sans type de consultation » pour les autres), avec export Excel. Où : Paramètres › Rapports.
- **Verrouillage par code PIN** : une session restée inactive une heure se verrouille et se rouvre avec le code PIN. Le code
  se crée dans Paramètres › Mon compte › Mon profil.
- **Réglages de téléphonie plus clairs** : une carte d'état (qui répond, minutes restantes, appels à revoir), la gestion de la
  réception des appels (qui décroche, horaires, fermetures, enregistrement), une alerte quand les minutes baissent, et une
  première configuration prête à l'emploi. Où : Paramètres › Téléphonie. Il n'y a pas de bandeau « plus de minutes » en haut
  de l'application : ne l'annoncez pas.
- **WhatsApp** : les modèles n'ont plus la limite de caractères des SMS ni d'objet. Un message reçu d'un numéro sans dossier
  patient crée un contact à rappeler (lead).
- **Nextmotion Local, vos données pour votre propre IA** : sur la page Assistance à distance, l'installation se fait en donnant
  une phrase à l'outil d'IA de la clinique (OpenCode, Codex, Claude Code), avec une vidéo. Réservé aux administrateurs.
- **Ordinateurs de groupe** : pour une chaîne, un responsable du groupe autorise un ordinateur pour toutes les cliniques. Quand
  une mise à jour est disponible, le bouton « Mettre à jour » est dans le menu de Nextmotion Local, sur l'ordinateur.
- **Tableau de bord** : « Cette semaine », « Ce mois » et « Cette année » courent depuis leur début jusqu'à aujourd'hui.
- **Connecteur Claude, devis d'un patient** : la liste des devis se filtre par patient.
- **Jarvis** : il reste utilisable fenêtre ouverte et se décale pour ne pas cacher les boutons. Un onglet Jarvis existe dans
  les permissions.

## Novembre 2026

- **Photos qui ne partent pas depuis l'iPhone ou l'iPad** : l'application envoie maintenant chaque jour un bilan de ses envois,
  ce qui aide à comprendre les blocages. Le problème n'est pas résolu : guidez, ne dites jamais « c'est réglé ».
- **Visites filtrables par praticien** : le filtre « Médecins » des visites retient le praticien qui a enregistré la visite (aussi dans l'application iPhone et iPad).
- **E-mails entrants et formulaires du site** : ils peuvent créer des contacts à rappeler (leads). Réglage à activer sur chaque
  boîte, désactivé par défaut. Où : Paramètres › Centre d'intégration › carte « Email », réglages de la boîte (« Créer un lead quand une personne sans dossier patient écrit »).
- **Fenêtre de facture, quatre boutons** : le « + » de la colonne Facture ouvre directement « Créer une facture ». En bas :
  « Enregistrer en brouillon », « Entrer un règlement provisoire », « Créer la facture finale » (rien n'est encaissé) et
  « Créer la facture finale et encaisser ». Un acompte, c'est encaisser une partie seulement.
- **Numérotation par société de facturation** : la clinique et chaque praticien ont leurs propres formats pour factures, devis,
  acomptes et avoirs, avec un aperçu. Deux praticiens ne produisent plus les mêmes numéros. Où : Paramètres › Comptabilité,
  fiche de la société. En lecture seule pour une société certifiée anti-fraude.
- **Agenda sur tablette, plus lisible** : nom du patient en premier sur chaque carte, note visible dès 30 minutes, un toucher sur un
  créneau vide ouvre la prise de rendez-vous, déplacer au doigt demande confirmation, les heures restent visibles quand on fait
  défiler. Réglage « Couleurs vives des rendez-vous » dans les réglages de l'agenda.
- **Fiche patient plus compacte** : quatre marqueurs dans l'en-tête de l'historique des visites (Litige, Vigilance, Impayé, Patient
  difficile), activables depuis la fiche et la liste, utilisables en filtre. L'espace patient devient une icône, barrée tant que le
  patient ne l'a pas activé ; un clic renvoie l'invitation ou le lien de connexion. L'adresse et l'e-mail restent dans les
  informations administratives.
- **E-mail dans le dossier patient** : « Se connecter avec Google » connecte Gmail ou Google Workspace en un clic, sans mot de
  passe d'application. La conversation d'un patient a un onglet « Emails », on peut répondre ou écrire un premier e-mail depuis
  Messages, et l'icône Messages affiche le nombre de messages non lus.
- **Journal du patient** : filtre « E-mails », aperçus de photos plus rapides, original en plein écran, « Télécharger » donne les vrais
  fichiers. On peut supprimer un document administratif (après confirmation).
- **Codes promo réutilisables et modifiables** : « Appliquer à » se modifie, interrupteur « Utilisable plusieurs fois » (badge
  « Réutilisable »), la colonne des utilisateurs liste les patients, un code s'applique sur la facture finale d'un devis signé (cure).
  Un devis ne prend qu'un code. Où : Paramètres › Comptabilité › Codes promo.
- **Signature à distance par un lien** : le patient reçoit un e-mail, ouvre une page de signature (devis ou consentement) sans créer
  de compte.
- **WhatsApp, état de la liaison** : si la liaison est coupée, « À traiter » et un bouton Connecter apparaissent, ou « à vérifier »
  pendant une reconnexion ; il faut parfois rescanner le QR code.
- **Le patient déplace son rendez-vous et choisit le praticien** : le choix démarre sur le praticien habituel ; le rendez-vous prend
  le praticien, la salle et l'appareil du créneau choisi.
- **Groupes de traitements numérotés automatiquement** : numéro dans la langue de la clinique, jamais réutilisé.
- **Avoirs** : « Modifier le remboursement » (on peut baisser le montant, jamais l'augmenter ; le reste passe par « Rembourser »). Un avoir validé par erreur peut être annulé par un administrateur. Une carte cadeau ou un acompte facturés ne se
  suppriment plus : on émet un avoir. Où : Paramètres › Comptabilité › Factures, menu de l'avoir.
- **Paiements scellés (NF525)** : pour les établissements concernés, un paiement sur un brouillon est refusé ; il faut valider la
  facture d'abord.
- **Traitements à mon nom** : un interrupteur dans Mon profil fait porter au praticien, et non au médecin du patient, les traitements qu'il ajoute.
- **Mes consultations** : on peut renommer ou supprimer une catégorie. Où : Paramètres › Mes consultations (page « Studio de visite »), menu « Options de la catégorie ».
- **Permissions** : « Voir tous les devis » s'ajoute à « Voir toutes les factures » ; sans elles, on ne voit que les documents de
  l'employé. Créer ou signer une ordonnance exige le droit. Les menus des Paramètres suivent les droits.
- **Devis chirurgicaux (actes CCAM)** : le code de ligne ouvre une recherche d'actes ; tableaux séparés chirurgien et anesthésiste ;
  en-têtes « Base Sécu » et « Dépassements et frais ».
- **Séance de forfait sur un rendez-vous existant** : on choisit le rendez-vous dans la liste ; on peut retirer la séance du
  rendez-vous.
- **Parcours patient** : chaque étape ouvre la vraie action (fiche, questionnaire médical, devis, consentement, facture) ; un
  document signé ou validé complète l'étape ; on peut passer une étape. Étapes « Photos avant » et « Photos après ».
- **Néerlandais** : logiciel, portail patient, e-mails, PDF.
- **Rubriques du portail patient** : la clinique choisit celles que le patient voit ; masquer une rubrique la retire aussi des
  notifications et de l'accueil. Où : Paramètres › Mon compte › onglet « Portail patient ».
- **Demande d'avis Google** : la fiche indique si une demande a été envoyée et si le patient a cliqué ; confirmation avant un nouvel envoi.
- **Frais annexes sur devis et factures** (anesthésie, vêtements de compression…) : on les coche, ils comptent dans le total. Où :
  Paramètres › Mes traitements › Frais annexes. Un champ du modèle de devis permet d'imprimer le total avec les frais cochés.
  Ils sont aussi dans l'application iPhone et iPad.
- **Consult IA** : si l'IA est saturée, le résumé est relancé automatiquement.
- **Clé d'API** : les appels directs à l'API (clé d'API) exigent l'option « API & automatisations ». Le connecteur Claude n'est pas
  concerné : il n'a pas besoin de cette option.
- **Téléchargement des médias préparés** : liste des fichiers (taille, état), téléchargement un à un ou suppression. Où : Paramètres › Mon compte › Ma clinique, section « Sauvegarde de vos données (médias) ».
- **E-mails et intégrations** : modèles d'e-mail Nextmotion, Brevo ou SendGrid au choix ; les fenêtres de connexion de Brevo,
  SendGrid et des autres intégrations demandent les bons identifiants.
- **Achat en ligne** : le propriétaire peut acheter lui-même une option, des sièges, un forfait supérieur ou du stockage. Une
  bannière prévient quand le stockage est presque plein. Aucun prix à citer.
- **Modèles de documents** : une clinique sans modèle (ordonnance, devis, facture, avoir) peut en obtenir un standard.
- **Mode selfie** (iPhone et iPad) : bouton « Mode selfie » pour utiliser la caméra frontale, aperçu en miroir. Nécessite la
  dernière version de l'application.
- **Copie locale des données et Jarvis** : Nextmotion Local peut garder une copie des documents, enregistrements, photos et vidéos
  de la clinique, que Jarvis peut interroger. Désinstaller supprime la copie. Carte « Données » de Nextmotion Local.
- **Protocoles et traitements** : page Protocoles groupée par catégorie, PDF d'information par sous-traitement, jusqu'à 20 sous-prix
  par ligne de prix.

## Octobre 2026

- **Absence envoyée par un logiciel connecté sans fuseau** : elle prend l'heure de la clinique, plus de décalage d'une heure.
- **Envoi d'e-mails** : une carte de réglage avec l'interrupteur d'envoi aux patients, le nom d'expéditeur et l'adresse de
  réponse. Sans adresse de réponse, la réponse d'un patient n'arrive pas à la clinique. Où : Paramètres › Communication › onglet Emails, carte « Envoi d'e-mails ».
- **Demandes de signature par le connecteur Claude** : le connecteur peut envoyer, lister et annuler des demandes de signature pour
  un devis ou un consentement. C'est un e-mail envoyé à un patient : montrez d'abord le patient, le document et l'adresse exacte, dites qu'un crédit de
  signature est utilisé et que le lien vaut 7 jours, n'envoyez qu'après le oui explicite de la personne connectée (le client), un seul
  document et un seul patient à la fois, jamais en lot, et jamais pour un devis qui n'est pas validé. Règle complète :
  `shared/outils-connecteur.md`, « Envoi d'une demande de signature à distance ».
- **Documents du dossier patient par le connecteur** : lister, ajouter, renommer et supprimer. Pour remplacer un fichier : supprimer
  puis ajouter.
- **Liste des avoirs par le connecteur** : avec la facture d'origine et la répartition.
- **Agent vocal** : achat direct, recharge automatique et onglet « À revoir » dans la page Appels pour les appels mal passés (avec
  un conseil, un lien pour signaler et un bouton pour marquer réglé). Où : Appels, onglet « À revoir » ; Paramètres › Téléphonie.
- **Webhooks de l'agent vocal** : envoi vers Zapier, Make ou une adresse web à la fin de l'appel, puis quand le résumé est prêt.
- **SMS** : solde et durée restante, alerte avant la fin, onglets d'usage et de messages envoyés (export), recharge automatique.
  Un SMS compte 160 caractères, puis 153 par tranche. Où : Paramètres › Communication › onglet SMS.
- **Statut « Confirmé » et demande de confirmation par e-mail** : chaque clinique a un statut « Confirmé » (non renommable). Le
  réglage « Demander aux patients de confirmer leur rendez-vous » est désactivé par défaut ; il demande que l'envoi des e-mails
  soit actif. Où : Paramètres › Agenda › « Paramètres ».
- **Statuts de rendez-vous et webhooks** : un webhook peut être limité à un statut de rendez-vous. Où : Paramètres › Centre
  d'intégration › Webhooks.
- **Synchronisation vers Doctolib** : pilote, ouvert à certaines cliniques. Ne la proposez pas.
- **Consignes « Avant votre rendez-vous »** : elles s'affichent après la réservation en ligne et dans la carte du prochain
  rendez-vous du portail patient.
- **Bilan de consultation** : pilote, réservé à quelques cliniques. Ne le proposez pas.
- **Jarvis** : historique des conversations, guide « Je vous montre ? » après une réponse, réponses appuyées sur les articles
  complets du centre d'aide.
- **Tutos IA** (menu de l'avatar) : tutoriels interactifs sur l'ordinateur et parcours sur l'iPhone, qui remplacent l'ancienne
  Academy ; visites « Découvrir cette page » depuis Jarvis.
- **Page Assistance à distance** : la clinique voit ses ordinateurs (état, version, session d'assistance), en ajoute ou en retire. Le
  support n'entre que si un administrateur a démarré une session, arrêtable à tout moment. Où : menu du profil.
- **IA locale** : un seul ordinateur fait office de serveur IA ; elle peut être indisponible une ou deux minutes après un redémarrage.
  Où : Paramètres › IA.
- **Dupliquer une facture payée** (soins récurrents) : menu du badge de facture de la ligne ; ouvre « Créer la facture finale » sur une
  copie datée du jour.
- **Corriger le PDF d'un devis ou d'un document** : « Modifier le PDF » dans le dossier patient ; le PDF corrigé est celui qui est
  affiché, imprimé et envoyé.
- **Remise globale à la facturation d'un devis** : appliquée à la facturation d'un devis accepté.
- **Répartition par ligne** : colonne « Distribué à » (aucun, clinique, praticien) dans la fiche d'un traitement.
- **Reprise depuis un ancien logiciel** : plus complète (devis, factures avec paiements, antécédents, notes, photos). L'import d'un
  export Doctolib se fait avec le support, pas en libre-service.
- **Groupes de cliniques** : modèles de documents envoyés aux cliniques (bouton « Envoyer aux cliniques », Paramètres ›
  Documents), consommables et codes promo au niveau du groupe, collègue ajouté d'un coup dans toutes les cliniques.
- **Tableau de bord** : statistique « nouveaux patients » avec comparaison à la période précédente ou à l'an dernier, une carte par
  question personnalisée à choix unique.
- **Facturation de votre abonnement** (menu de votre photo › « Facturation ») : carte ou compte SEPA, moyen par défaut, factures Nextmotion à voir, télécharger ou payer.
- **Nouvelle fiche patient** : le champ « Praticien » suit la liste de propriété des patients ; une secrétaire n'y devient plus praticien.
- **Portail patient** : renvoi du lien de connexion depuis le dossier ; questionnaires avec questions Oui/Non et question complémentaire.
- **Export de la liste des patients** : colonnes traduites, rapide même au-delà de 10 000 patients.
- **Kit de démarrage** (iPhone et iPad) : sur un compte vide, le premier tutoriel prépare une clinique de démonstration, supprimable
  ensuite. Jamais dans un compte déjà établi.
- **iPhone pliable et produits à entrées multiples** (iPhone et iPad) : mise en page adaptée, et un même produit peut être ajouté
  plusieurs fois à un soin, chaque ajout avec sa date, son lot, sa péremption et sa photo d'étiquette.
- **Recherche rapide (⌘K ou Ctrl+K)** : plus rapide, indifférente aux accents et à l'ordre des mots, trois caractères minimum.
