# Glossaire — les mots du client, en clair

> Règle : zéro jargon dans tes réponses (`shared/regles-communes.md`). Pour chaque mot, reformule avec la colonne « En clair ».
> Si le client répond « je ne sais pas », prends le « Défaut sûr ». Les chemins d'écran sont dans `shared/chemins-doctor-portal.md`.
> Convention : on écrit toujours **Paramètres › Rubrique › Onglet** pour Nextmotion ; « Réglages » désigne ceux de Claude Desktop.

## 1. Se repérer dans Nextmotion
| Terme | En clair | Où le trouver / défaut sûr |
|---|---|---|
| **Paramètres** | Les réglages du compte. | La roue dentée tout en bas de la barre de gauche (pas en haut à droite). |
| **Doctor Portal** | Le nom de la nouvelle version de l'application web de Nextmotion (celle que vous utilisez sur app.nextmotion.net). Ne l'emploie que si le client le dit. | — |
| **Avatar** | Votre photo, en haut à droite : le menu avec Profil, Nouveautés, Tutos IA, factures d'abonnement, déconnexion. | Il affiche aussi le nom et l'ID de la clinique. |
| **⌘K** (Ctrl+K sous Windows) | La barre de recherche et d'action rapide : on y tape (ou on dicte) une phrase, comme « rédige une ordonnance de paracétamol pour ce patient », et elle ouvre ou crée la bonne chose. L'IA peut se tromper : vérifiez avant de valider. | En haut de l'écran : « Rechercher des informations ou lancer une action ». |
| **Jarvis** | L'assistant intégré à Nextmotion, la bulle en bas à droite. Il répond, vous montre le chemin pas à pas (« Je vous montre ? »), cherche un dossier. | Bouton « Ouvrir Jarvis ». |
| **Tutos IA** | Des tutoriels guidés qui s'affichent sur votre écran et avancent quand vous faites le geste ; sur ordinateur et sur iPhone. | Menu de l'avatar › Tutos IA ; onglet « Tutos IA » de l'app iPhone. |
| **Nouveautés** | Les notes de version : ce qui a changé dans l'application. | Menu de l'avatar › Nouveautés (pastille quand il y a du nouveau). |
| **Bouée Support & tickets** | Le bouton d'aide en haut à droite : écrire au support, suivre ses demandes, réserver un appel. | Barre du haut. |
| **Plugin / connecteur Nextmotion Copilot** | Ce qui permet à Claude (moi) d'agir sur votre compte et de vous aider. À ne pas confondre avec la fonction « Copilot IA » (voir § 3). | Paramètres › Centre d'intégration › Plugin Claude. |
| **Clinique / ID de la clinique** | Votre cabinet dans Nextmotion. L'ID est affiché dans le menu de l'avatar (bouton pour le copier). | Je le récupère moi-même ; vous n'avez rien à saisir. |
| **Assistance à distance** | La page où la clinique voit ses ordinateurs et ouvre une session pour que le support de Nextmotion l'aide à l'écran. | Menu de l'avatar › Assistance à distance. Le support n'entre que si un administrateur démarre la session. |
| **Facturation** (menu de l'avatar) | La page des moyens de paiement de la clinique (carte, prélèvement SEPA) et des factures que Nextmotion lui adresse. | Menu de l'avatar › Facturation. Pas la comptabilité de la clinique. |
| **Multi-clinique** | Une vue qui regroupe plusieurs cliniques d'un même propriétaire, avec des réglages communs. | Sélecteur de clinique, en bas de la barre de gauche. |

## 2. Le dossier patient et les soins
| Terme | En clair | Défaut sûr |
|---|---|---|
| **Groupe de traitements** | Un ensemble de soins d'un patient regroupés (par exemple « Visage – septembre »). Chaque soin y est une ligne, avec ses colonnes : devis, consentement, ordonnance, facture. | Un groupe par projet de soins. |
| **Ligne de traitement** | Un soin précis dans un groupe (type, tarif, date, praticien). | — |
| **Parcours patient** | Deux sens à distinguer. La **page** « Parcours patient » (barre de gauche) suit la journée de la clinique : pour chaque patient, la liste des étapes (informations, antécédents, devis, consentements, photos, observation médicale, produits, facture) à vérifier une à une. Le **suivi** d'un patient, lui, est son dossier. | Barre de gauche › Parcours patient ; étapes réglables par « Configurer les étapes ». |
| **Points d'injection** | La fenêtre où l'on place et dose les points d'injection d'un patient produit par produit, avec le lot ; on peut comparer les séances et exporter. | Dossier patient, bouton « Points d'injection » au-dessus des groupes de traitements. |
| **Marqueurs du patient** | Quatre petites icônes à cocher sur un patient : **Litige**, **Vigilance**, **Impayé**, **Patient difficile**. Elles servent de repère à l'équipe. | En-tête de l'historique des visites du dossier, et liste des patients. |
| **Journal** | La carte du dossier patient qui regroupe, dans l'ordre du temps, les visites, notes, documents et médias du patient. | Dossier patient. |
| **Consultation / visite** | Un rendez-vous médical enregistré dans le dossier, avec sa note. | — |
| **Motif de consultation** | La raison du rendez-vous, telle que le patient la voit en réservant. À l'écran : catégorie › sous-catégorie › **visite** (la visite est le motif réservable). | Des noms clairs et uniques. |
| **Type de traitement / tarif** | Le soin du catalogue (par exemple « Acide hyaluronique lèvres ») et son prix TTC ; un soin peut avoir plusieurs tarifs (variantes). | — |
| **Frais annexes** | Ce que le patient règle en plus d'un traitement (anesthésie, vêtement de compression…), à cocher dans le devis ou la facture. Chaque frais a son prix TTC, sa TVA et un « Coché par défaut ». | Paramètres › Mes traitements › Frais annexes. |
| **Distribué à** | La colonne qui dit **qui reçoit le paiement** d'une ligne de traitement : la clinique ou le praticien (ou une répartition des honoraires). | Fiche d'un traitement, lignes de tarifs ; lignes de devis et de facture. Une ligne sans choix revient à la clinique. |
| **Pack. (séances)** | Le nombre de séances d'un tarif simple. | Laisser vide pour un soin à l'unité. |
| **Protocole** (ou « pack ») | Un ensemble de plusieurs soins vendus ensemble avec un tarif global (« Pack rajeunissement 3 séances »). Paramètres › Mes traitements › Protocoles, 25 soins au maximum. | À ne faire que si vous vendez des forfaits. |
| **Traitements à mon nom** | Un interrupteur du profil : quand il est allumé, les traitements que vous ajoutez portent votre nom comme praticien, et non celui du médecin du patient. | Paramètres › Mon compte › Mon profil, section « Photo ». Éteint : ne le change que sur demande. |
| **Bolt note** | Un **modèle de compte rendu** : quand vous ouvrez une consultation d'un certain motif, la note est déjà pré-remplie avec votre trame (produit, zone, technique…) et quelques champs à compléter par le praticien, ou par Consult IA. Ce n'est pas un raccourci clavier. | Nextmotion fournit des bolt notes de base ; on peut les personnaliser. |
| **Consentement éclairé** | Le document que le patient signe avant un soin, après explication des risques. Il est lié à un tarif. | Un par type de soin. |
| **Consentement droit à l'image** | L'accord du patient pour utiliser ses photos (par exemple avant/après). | — |
| **Document administratif** | Un document type : fiche d'accueil, règlement intérieur, consignes… L'interrupteur « Création auto » l'envoie à chaque nouveau patient : n'active qu'avec l'accord du client. | — |
| **Modèle de document** | Le gabarit de vos devis, factures, ordonnances… avec des **champs automatiques** (des pastilles qui se remplissent toutes seules : nom du patient, numéro de devis…). | Ne supprime jamais les champs de numérotation. |
| **Antécédents** | Le questionnaire de santé que le patient remplit (en consultation ou depuis son portail). | Paramètres › Antécédents. |
| **Mot-clé** | Une étiquette pour classer vos **photos et vidéos** avant/après (pas vos patients). | — |
| **Portfolio** | Dans l'app iPhone/iPad, l'endroit où retrouver vos meilleurs avant/après, classés par type de soin. | Filtre « Droits d'image acceptés » avant toute publication. |
| **NM Capture** | L'application iPhone/iPad de prise de photos et vidéos standardisées, visibles ensuite sur le web. (Son nom dans l'App Store est « NM Capture » ; à l'écran elle s'appelle Nextmotion.) | Il faut iOS ou iPadOS 26 au minimum. |
| **Lead** | Une personne qui vous a contacté sans être encore patiente. | — |
| **Correspondant** | Un confrère avec qui vous partagez un devis, une facture ou un document. | — |
| **Numéro d'identification du praticien (RPPS)** | Le numéro à 11 chiffres du médecin. Il se met **sur la fiche du praticien** (Paramètres › Collaborateurs › Modifier), jamais sur la clinique. | Laisser vide si le client ne l'a pas sous la main ; le compléter avant d'envoyer des ordonnances. |
| **N° d'Ordre, ADELI, RCP** | Numéro d'inscription à l'Ordre ; ancien numéro d'identification ; assurance responsabilité civile professionnelle. | Laisser vide et compléter plus tard. |
| **Fitzpatrick** | L'échelle de classement de la peau, de 1 (très claire) à 6 (très foncée), utile pour certains lasers. | Garder tous les types. |

## 3. L'intelligence artificielle
| Terme | En clair | Défaut sûr |
|---|---|---|
| **Consult IA / Copilot IA** | La fonction où l'IA **écoute la consultation et remplit le dossier** (compte rendu, traitements suggérés, antécédents, rendez-vous). Le même nom revient sous deux formes : « Copilot IA » sur ordinateur, « Consult IA » sur iPhone. | Laisser toutes les zones cochées au début. |
| **Minutes Copilot IA** | Le temps d'écoute disponible chaque mois. Le compteur est près du bouton « Ouvrir Copilot IA ». À zéro : contacter Nextmotion pour recharger. | — |
| **Transcription** | Le texte écrit à partir de la voix. | — |
| **Dictée** | Parler au lieu de taper (note de consultation, barre ⌘K). Elle consomme aussi des minutes. | — |
| **Nextmotion Local** | L'IA qui tourne sur un **Mac du cabinet** au lieu du cloud : les données de patients restent dans vos locaux, et aucune minute n'est décomptée. Le Mac doit rester allumé et connecté. | Paramètres › IA › Où s'exécute l'IA. |
| **Agent vocal / Téléphonie IA** | Un répondeur intelligent qui répond au téléphone du cabinet. Option à part. | Faire un appel test avant de rediriger la ligne. |
| **Bilan de vos consultations** | Un rapport mensuel fait par l'IA à partir de vos consultations : à faire, opportunités, conseils. Il peut se tromper : vérifiez avant d'agir. **Pilote**, ouvert à certaines cliniques seulement : à ne pas proposer. | Dans le Tableau de bord, s'il est ouvert sur le compte. |
| **Tableau de bord : vues Manager / Docteur / Assistant** | Trois façons de voir les chiffres, que **vous** choisissez ; ce ne sont pas des rôles. | — |

## 4. Argent et documents légaux
| Terme | En clair | Défaut sûr |
|---|---|---|
| **Devis** | La proposition de soins chiffrée. Couleurs : bleu = brouillon, orange = généré, en attente de la réponse du patient, vert = accepté, rouge = refusé. | — |
| **Facture provisoire** | Une facture en brouillon (bleue) : elle n'entre pas encore en comptabilité et peut être supprimée. Le médecin la **valide** ensuite. | Pour les essais : toujours provisoire. |
| **Facture validée / réglée** | Validée = définitive, à encaisser (orange) ; réglée = payée (verte). Une facture validée ne se supprime plus : on corrige par un avoir. | — |
| **Facture d'acompte** | Un paiement partiel avant la fin du soin (violette). | — |
| **Avoir** | Le document qui annule ou rembourse tout ou partie d'une facture. | — |
| **Répartition des honoraires** | Comment les recettes d'un soin sont partagées entre la clinique et le praticien (deux lignes qui font 100 %). | Seulement si plusieurs praticiens. |
| **Moyens de paiement** | Carte, espèces, virement, chèque existent déjà ; on ne crée que des moyens supplémentaires. | — |
| **Code promo / bon cadeau** | Une remise saisie au moment du paiement ; un bon cadeau offert à un patient. | — |
| **Prépaiement** | Un montant demandé en ligne pour confirmer une réservation (connexion Stripe nécessaire). | Éteint tant que le client ne le décide pas. |
| **NF525 / scellement** | La certification de la numérotation des factures : une fois activé, **impossible à désactiver** et plus aucune modification. | Jamais activé par Claude. |
| **Entité de facturation** | Les informations légales qui figurent sur vos documents : raison sociale, forme juridique, adresse, TVA, **SIREN** (9 chiffres), RCS, capital. | À remplir avec le comptable en cas de doute. |
| **Mentions légales** | Ce qui est obligatoire sur devis et factures ; elles viennent de l'entité de facturation. | Ne les réécris pas à la main si l'entité est remplie. |

## 5. Communication et crédits
| Terme | En clair | Défaut sûr |
|---|---|---|
| **Crédits SMS** | Le solde de SMS, comme une carte prépayée. Pour que les SMS partent il faut aussi l'interrupteur « Envoi de SMS » allumé. | Ne jamais allumer sans l'accord du client. |
| **Crédits de signature** | Le solde pour faire signer un devis ou un consentement par e-mail (« Envoyer en signature »). Une partie est incluse chaque mois. | — |
| **Portail patient** | L'espace en ligne de votre patient : signer ses devis et consentements, remplir son questionnaire, voir ses rendez-vous, ses photos, ses documents, vous écrire. | Créé par « Créer l'espace patient » ; le patient reçoit un e-mail d'activation. |
| **Passerelle Doctolib** | La liaison qui fait entrer dans Nextmotion les patients et rendez-vous pris sur Doctolib. Proposée à tous, activée par Nextmotion. (L'envoi vers Doctolib est un pilote, à ne pas proposer.) | À demander à votre conseiller. |
| **Webhook / clé API / automatisation** | Des moyens avancés pour relier Nextmotion à d'autres outils (Make, Zapier, n8n). | Seulement si le client en a besoin. |
| **Statut de rendez-vous** | L'état d'un rendez-vous (en salle d'attente, vu, absent…) ; la clinique peut créer les siens, à ses couleurs. Le statut **Confirmé** existe d'office et ne se renomme ni ne se supprime. | — |
| **Suspendu** | La mention d'un rendez-vous grisé, au nom barré, parce qu'une **absence** du praticien le couvre : il ne reçoit plus de rappel. | Agenda ; info-bulle au survol. |
| **À revoir** | Deux endroits : l'onglet « À revoir » de la page Appels (appels de l'agent vocal à contrôler : mal compris, sans suite…) et le compteur « Appels à revoir » de la carte d'état de Paramètres › Téléphonie. | Page Appels › À revoir. |
| **Réception des appels** | L'onglet qui règle **qui décroche et quand** : la ligne de la clinique d'abord, l'agent ensuite, ou seulement sur certains horaires. | Paramètres › Téléphonie › Réception des appels. |
| **Envoi d'e-mails** | La carte qui allume ou coupe les e-mails vers les patients et fixe le **nom de l'expéditeur** et l'**adresse pour les réponses**. | Paramètres › Communication › Emails. |
| **Nom d'expéditeur** | Le nom qui apparaît sur les e-mails et SMS envoyés aux patients. | E-mails : carte « Envoi d'e-mails » de Paramètres › Communication › Emails (« Nom de l'expéditeur », à côté de « Adresse e-mail pour les réponses »). SMS et WhatsApp : c'est l'« Objet » du modèle (11 caractères maximum). |

## 6. Rôles
| Terme | En clair |
|---|---|
| **Owner (propriétaire)** | La personne qui a ouvert le compte ; seule à pouvoir acheter en ligne. Il n'y en a qu'un. |
| **Manager** | Administrateur de confiance : voit et modifie les réglages sensibles. |
| **Praticien** | Médecin ou soignant qui consulte. |
| **Secrétaire / Assistant** | Équipe d'accueil et de soutien ; droits ajustés module par module (Paramètres › Collaborateurs › Modifier › Autorisations). |

## 7. Mots à ne jamais employer avec le client
Ne dis pas : « Extras » (c'est « Frais annexes »), « Réparti à » (c'est « Distribué à »), « Routage des appels » (c'est
« Réception des appels »), « Envoi des e-mails » (c'est « Envoi d'e-mails »), « Soins à mon nom » (c'est « Traitements à mon
nom »), « Factures d'abonnement » (c'est « Facturation »), endpoint, API, JSON, payload, feature, clic « Enregistrer » (il n'y en a presque pas), « Academy » (n'existe plus →
Tutos IA), « roue dentée en haut à droite », « Ma clinique › Informations générales », « Ordonnancier », « Finance », « raccourci
/toxine ». Une clinique n'a **pas** de numéro RPPS (c'est celui du praticien) ni de « SIRET » à saisir à cet endroit : parle de
SIREN dans l'entité de facturation. Les documents n'utilisent pas de « {{variables}} » : ils utilisent des champs automatiques
insérés par le menu « Personnaliser ».
