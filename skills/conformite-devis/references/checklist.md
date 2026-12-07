# Checklist : ce que porte un modèle de devis conforme

> Clés de remplissage automatique : dans le HTML du modèle, chacune s'écrit
> `<input class="embed-autocomplete CLE--autocomplete" type="button" value="&lt;Libellé&gt;">`. Seule la clé compte.
> Le texte exact à insérer est dans `texte-legal.md`. Ne supprime jamais `quote_number` ni `patient_accepted_sign`
> (obligatoires à l'enregistrement).

## Qui crée les devis : quelles clés, quelle signature

Les clés `issuer_*` impriment la personne qui crée le devis dans Nextmotion ; les clés `doctor_*`, le médecin indiqué sur
la fiche du patient, figé à la création du devis. La réponse du praticien (SKILL.md, étape 2) fixe une seule famille pour
toute la conversation :

| Réponse du praticien | Famille | Clés de l'autre famille déjà dans le modèle | Signature du médecin : qui doit l'avoir enregistrée |
|---|---|---|---|
| Les médecins créent leurs devis | `issuer_*` | Chaque `doctor_*` devient son équivalent `issuer_*` (table ci-dessous) | `issuer_sign` : chaque médecin qui crée des devis |
| Quelqu'un d'autre les crée (secrétaire, coordinatrice) | `doctor_*` | Chaque `issuer_*` devient son équivalent `doctor_*` (même table, sens inverse), jamais gardé comme « présent » ; les `doctor_*` déjà là restent telles quelles | `doctor_sign` : chaque médecin indiqué sur la fiche d'un patient |
| Mixte ou incertain, et il confirme que le médecin de la fiche du patient est toujours celui qui fait l'acte | `doctor_*` | Comme la ligne précédente | Comme la ligne précédente |
| Mixte ou incertain, sans cette confirmation | `issuer_*` | Comme la première ligne | Aucune : pas de signature du médecin tant que la réponse n'est pas claire |

**Règle de la signature.** Une clé de signature du médecin (`issuer_sign` ou `doctor_sign`) n'est dans le modèle que si
le praticien a confirmé que **chaque** personne de la dernière colonne a une signature enregistrée, marquée « Par
défaut » : si l'une d'elles n'en a pas, Nextmotion refuse de créer avec ce modèle tout devis où sa signature doit
s'imprimer. Sinon, aucune clé de signature du médecin : ne l'ajoute pas, et retire celle qui est déjà là (dans la première
ligne, un `doctor_sign` resté là imprimerait d'ailleurs la signature du médecin de la fiche, pas celle de qui crée le
devis). Le médecin signe alors le devis imprimé à la main avant de le remettre, jusqu'à ce que les signatures soient
enregistrées et que le praticien demande d'ajouter la ligne.

| `doctor_*` (médecin de la fiche du patient) | `issuer_*` (personne qui crée le devis) |
|---|---|
| `doctor_name` | `issuer_name` |
| `doctor_first_name` | `issuer_first_name` |
| `doctor_last_name` | `issuer_last_name` |
| `doctor_speciality` | `issuer_speciality` |
| `doctor_id_no_1` | `issuer_id_no_1` |
| `doctor_id_no_2` | `issuer_id_no_2` |
| `doctor_sign` | `issuer_sign` (sous la règle de la signature) |

Garde le libellé et la mise en forme autour de la clé ; ne change que le nom de la clé dans `class` (et le libellé du
`value` s'il nomme l'autre personne : « médecin référent », « émetteur »).

## Les huit points

| # | Point | Comment le détecter | Correction |
|---|---|---|---|
| 1 | Actes et prix | Au moins une de ces clés : `treatments`, `treatments_plus`, `total_price`, `sub_total_vat_incl_price`, `total_net_price`, `clinic_total_price`, `provider_total_price`, `total_price_without_extras` | Signaler seulement, ne jamais reconstruire le tableau des actes |
| 2 | Date du devis | `issue_date` présent | L'ajouter près du bloc du praticien |
| 3 | Praticien qui fait l'acte | Nom, spécialité et RPPS de la famille choisie (`issuer_name`, `issuer_speciality`, `issuer_id_no_1`, ou leurs équivalents `doctor_*`) | Clés de l'autre famille remplacées (§ Qui crée les devis) ; ce qui manque vient du bloc |
| 4 | Signature du médecin | `issuer_sign` ou `doctor_sign` présent | Règle de la signature (§ Qui crée les devis) : la clé de la famille choisie si chacun a sa signature « Par défaut » ; sinon aucune, celle qui est là est retirée, et le devis imprimé se signe à la main |
| 5 | Mention « non thérapeutique » (D. 1152-8, III, 2°) | La phrase du bloc, mot pour mot (repère : « cadre non thérapeutique ») | Bloc légal (§ Mot pour mot) |
| 6 | Événements indésirables graves (D. 1152-8, III, 1°) | La phrase du bloc, mot pour mot (repère : « indésirables graves ») | Bloc légal (§ Mot pour mot) |
| 7 | Article D. 1152-9 reproduit | Ses quatre paragraphes, mot pour mot (repère : « Un délai minimum de cinq jours doit être respecté » ; pas « D. 1152-9 », que porte aussi la ligne « Bon pour accord ») | Bloc légal (§ Mot pour mot) |
| 8 | Deux signatures du patient avec leurs dates (le décret ne les impose pas : dans Nextmotion, elles prouvent la date de remise et le délai) | `draft_patient_accepted_sign` + `draft_accepted_date` (provisoire, le jour de la remise) et `patient_accepted_sign` + `accepted_date` (définitive, cinq jours après au plus tôt) | Zone de signatures du bloc |

## Mot pour mot (points 5, 6 et 7)

Un de ces points n'est présent que si ses phrases sont celles du bloc de `texte-legal.md`, mot pour mot (compare le
texte sans les balises). Une paraphrase, un résumé ou une copie partielle compte comme absente. Si l'un des trois points
n'est pas mot pour mot, retire du modèle toutes les phrases des points 5 à 7 déjà présentes, justes ou non, avec leur
éventuel titre (« Mentions obligatoires »…), et insère les mentions du bloc entières (ses sept premiers paragraphes), à
la place prévue par `texte-legal.md`, § 3. Ne garde jamais une paraphrase, ne complète jamais une copie partielle.

## Hors périmètre

Un modèle qui porte `social_security_treatments`, `social_security_treatments_surgeon` ou
`social_security_treatments_anaesthetist`, ou dont le nom contient « chirurgie », « CCAM » ou « bloc », est
« non concerné par ce décret » : tu le listes ainsi et tu n'y touches pas. Si son usage n'est pas clair, pose une seule
question au praticien (« À quoi sert le modèle "X" : des actes esthétiques, ou de la chirurgie ? »).

## Réutiliser l'existant

Une zone de signatures déjà présente est réutilisée, jamais doublée : ajoute seulement les lignes qui manquent (depuis la
zone de signatures du bloc), à la place où le modèle les met déjà. Pour comparer, cherche la clé, pas la mise en page.
Une ligne « Bon pour accord, le » déjà présente est gardée telle quelle, avec à sa suite la parenthèse du bloc « (au moins
cinq jours après la remise, sauf dérogation prévue à l'article D. 1152-9) » (`texte-legal.md`) si elle n'y est pas.
Les mentions légales, elles, ne se complètent jamais (§ Mot pour mot).

## Dérogation au délai de réflexion

Le modèle porte une liste `template_texts` (textes prédéfinis, choisis à la création d'un devis). La mise à jour
remplace toute la liste : envoie donc **les textes existants plus le nouveau** (nom et contenu dans
`devis-textes-predefinis.md`, à côté de ce fichier). Si un texte de ce nom existe déjà, n'en ajoute pas. Le modèle doit
aussi porter l'élément `template_text`, où s'imprime le texte choisi : s'il y est déjà, réutilise-le là où il est (les
textes de la clinique s'y impriment déjà) ; s'il manque, ajoute-le juste au-dessus des signatures du patient.
