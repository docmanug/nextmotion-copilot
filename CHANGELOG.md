# Journal des modifications

Toutes les évolutions notables de **Nextmotion Copilot** sont consignées ici.
Ce projet suit le [versionnage sémantique](https://semver.org).

## Non publié

Documentation seulement, le plugin ne change pas.

- Installation : l'introduction, le prérequis et les cinq étapes, mot pour mot, comme dans Nextmotion (fin de l'assistant de démarrage, Paramètres › Centre d'intégration › Plugin Claude) et dans les e-mails d'accueil, dans `README.md` et `docs/INSTALL.md` ; la connexion à Nextmotion fait partie de l'étape d'installation (`CONNECTORS.md`).
- Données : la même phrase dans Nextmotion, les e-mails d'accueil, `README.md`, `docs/INSTALL.md` et `CONNECTORS.md` : « Le plugin demande à Claude de ne lire un dossier patient que si vous l'interrogez sur ce patient, et de n'écrire qu'à votre demande, après un récapitulatif, jamais dans le contenu médical du dossier d'un vrai patient (notes, comptes rendus, antécédents, ordonnances). Nextmotion ne bloque pas ces actions : Claude agit avec les droits de votre compte. » Le détail de ce que Claude peut envoyer à un patient (un devis ou un consentement en signature à distance) reste dans les règles complètes, `shared/donnees-et-confidentialite.md`.
- `scripts/test_textes_communs.py`, lancé à chaque modification, vérifie que ces phrases n'ont pas changé d'un mot.
- « Pour couper l'accès à tout moment » : Personnaliser › Connecteurs › Nextmotion › Déconnecter.

## 2.2.0 — 2026-12-07

Le plugin rattrape le logiciel : tout ce qui est en production au 7 décembre 2026, et une version par mois à partir de maintenant.

**Ce que Claude sait de nouveau**
- Nouvelle fiche partagée `shared/nouveautes.md` : une ligne par nouveauté sortie depuis octobre 2026, avec l'endroit où la trouver. Claude la lit quand le client demande « c'est nouveau ? » ou « je ne vois plus… ».
- Nouvelle fiche téléphonie (`aide-quotidien`, `references/telephonie.md`) : agent vocal, les cinq onglets de Paramètres › Téléphonie, onglet « À revoir », minutes et recharge, appel test, transferts.
- Fiches mises à jour dans les cinq skills historiques : facture en quatre boutons et paiements scellés, rendez-vous suspendus par une absence, frais annexes, carte « Envoi d'e-mails » (nom de l'expéditeur et adresse de réponse, sans passer par le support), boîtes mail connectées et e-mails dans le dossier, codes promo, rubriques du portail patient et liens d'invitation derrière l'icône du portail, verrouillage par code PIN, rapports, groupes de cliniques.
- Corrections de ce que le plugin disait faux : signature à distance sans compte patient, Consult IA ouvert à tous, liens du portail, chemins de la facturation de l'abonnement et des rubriques du portail.

**Connecteur**
- Claude peut envoyer lui-même **un** devis validé ou **un** consentement en signature à distance, après un récapitulatif (le document, le patient, l'adresse qui recevra le lien) et un « oui » explicite. Il ne signe jamais à la place de quelqu'un.
- Outils du connecteur à jour : demandes de signature, documents du patient, liste des avoirs.

**Pilotes**
- « Bilan de vos consultations » et la synchronisation Doctolib sont décrits comme des pilotes : Claude ne les propose pas et renvoie vers le conseiller si le client en parle.

**Évaluations**
- Huit cas nouveaux (18 à 25) : facture finale et paiement, envoi d'un devis en signature par Claude, rendez-vous suspendus, photos bloquées sur l'iPad, réponses des patients non reçues, appels à revoir, un modèle de devis pour toutes les cliniques d'un groupe, Consult IA sur la mauvaise visite. Critères des cas 03 et 12 revus pour l'envoi par Claude.

**Une version par mois**
- `scripts/nouveautes.py` prépare le brouillon du mois à partir des notes de nouveautés ; la procédure est dans `docs/VERSION-MENSUELLE.md`. Prochaine version : 2.3.0, début janvier 2027.

## 2.1.0 — 2026-12-07

Sixième skill : la conformité des devis au décret n° 2026-1043.

- Nouveau skill `conformite-devis` : met le modèle de devis d'une clinique française en conformité avec le décret n° 2026-1043 (mentions obligatoires, délai de cinq jours, signatures) et propose le texte de dérogation.
- Le même skill prépare l'affiche de la salle d'attente exigée par l'article D. 1152-6 (phrase imposée, diplôme ou droit d'exercice de chaque médecin) : un PDF A4 prêt à imprimer (`skills/conformite-devis/scripts/affiche_salle_attente.py`), une page HTML A4 sans reportlab, ou, sans exécution de code, l'affiche en page à part et son texte à coller.
- Modèle de devis du plugin (`templates/fr/documents/devis.html`) mis à jour : bloc du décret, praticien émetteur (`issuer_*`), signatures à la remise et à l'accord ; texte de dérogation dans `templates/fr/documents/devis-textes-predefinis.md`, source unique pour les deux skills.
- Notes du connecteur : outils `document_template_html_read` / `document_template_html_write` (images conservées), repli, repérage d'une copie de groupe.
- Règle de `configurer-compte` (documents) : en France, le devis porte le bloc du décret ; avant de le créer, le pays, qui crée les devis et la signature du médecin.

## 2.0.0 — 2026-10-11

Réécriture complète : le copilote passe de un à cinq skills, sur la nouvelle interface de Nextmotion.

**Nouvelle interface**
- Tous les chemins, boutons et libellés décrivent la nouvelle interface (Doctor Portal). Les réglages se trouvent dans « Paramètres », en bas de la barre de gauche.
- L'ancienne interface n'est plus citée nulle part.

**Cinq skills au lieu d'un**
- `configurer-compte`, `aide-quotidien`, `former-equipe`, `consult-ia`, `multi-sites`. Chacun est appelable à la main (`/nextmotion-copilot:configurer-compte`, etc.).
- Fichiers communs (règles, glossaire, outils du connecteur, chemins dans l'app) en source unique, copiés dans chaque skill.
- Descriptions rédigées avec les phrases réelles des clients pour un déclenchement fiable, dont « configure mon compte Nextmotion ».

**IA**
- Consult IA, Nextmotion Local, dictée, Jarvis et « Bilan de vos consultations » (pilote) ont leur propre skill.
- Le skill n'invente plus de réglage : il renvoie vers l'écran ou le guide de l'app quand il y en a un.

**Formation**
- Parcours d'accueil par rôle (propriétaire, médecin, secrétaire) ; Tutos IA et visites « Découvrir cette page » remplacent l'ancienne Academy.

**Usage**
- Aide au quotidien : agenda, dossier patient, devis, factures, encaissements, messages, tableaux de bord, application iPhone et iPad, portail patient.
- Envoi d'un devis en signature à distance et signature via le portail patient.
- Plusieurs cliniques : Claude demande laquelle avant d'agir.
- Claude répond dans la langue de l'utilisateur (français par défaut) ; modèles en français.

**Documents**
- Modèles de consentements, de motifs, de notes et de documents (8 types) mis à jour pour la nouvelle interface.

**Sécurité et confidentialité**
- Règles de données regroupées en un seul fichier : lecture d'un dossier patient seulement sur question à propos de ce patient ; écriture seulement sur demande explicite, après récapitulatif (fiche administrative, rendez-vous, appel, devis ou facture provisoire) ; jamais de suppression, de fusion ni de contenu médical écrit ; aucun message envoyé aux patients ; actes légaux laissés à l'utilisateur.
- Section « Données et confidentialité » dans le README, avec lien vers la politique de confidentialité.
- Plus aucune mention interne dans les fichiers publics.

**Installation et distribution**
- Une seule procédure d'installation, identique à celle de l'app (Personnaliser › Plugins › Parcourir › + › Ajouter une place de marché › Ajouter un dépôt), avec plan B (zip de la Release GitHub) et Claude Code.
- Connecteur fourni par le plugin ; connexion avec le compte Nextmotion habituel et « Toujours autoriser ». Ajout manuel en dernier recours. Plus de prérequis « option API » le premier mois.
- Sections « Mettre à jour » et « Pour toute l'équipe » ; guide `docs/INSTALL.md` avec dépannage.
- Version unique dans `plugin.json` ; zip versionné `nextmotion-copilot-<version>.zip` ; synchronisation et validation automatiques (`scripts/sync-shared.sh`, workflow de validation) ; cas d'évaluation dans `evals/`.
- La version du plugin s'annonce dans la première réponse de Claude.

## 1.3.3 — 2026-07-08

Regroupe les anciennes versions 1.2.16 à 1.2.19.

- **Découverte avant écriture** : sur un compte vierge, Claude s'informe d'abord de votre activité (questionnaire de
  santé, agenda, motifs, traitements et prix) avant de paramétrer quoi que ce soit.
- **Motifs à 3 niveaux** : catégorie, sous-catégorie, visite réservable.
- **TVA** : 20 % par défaut pour les actes esthétiques (France).
- **Consentements et mots-clés photos** : Claude vous demande d'abord si vous avez vos propres consentements à reprendre ;
  étape des mots-clés photos avant/après enrichie.

## 1.3.2 — 2026-06-29

- Métadonnées de publication ajoutées au manifeste `.claude-plugin/plugin.json` :
  `repository`, `license`, `author` enrichi (email + url) et `$schema`.
- Entrée marketplace enrichie dans `.claude-plugin/marketplace.json` : `keywords`,
  `category`, `author`, `homepage`, `repository`, `license`.
- Ajout de ce `CHANGELOG.md`.
- Validé avec `claude plugin validate`.

## 1.3.1

- Serveur MCP Nextmotion fourni par le plugin via `.mcp.json` : côté Claude Code,
  il suffit d'approuver le connecteur et de s'authentifier (plus d'ajout manuel).
- Retrait de références non publiques.

## 1.2.15

- Première version publique : Nextmotion Copilot en 3 modes — configuration,
  aide à l'usage, onboarding/formation.
