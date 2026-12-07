# Checklist : ce que porte un modèle de devis conforme

> Clés de remplissage automatique : dans le HTML du modèle, chacune s'écrit
> `<input class="embed-autocomplete CLE--autocomplete" type="button" value="&lt;Libellé&gt;">`. Seule la clé compte.
> Le texte exact à insérer est dans `texte-legal.md`. Ne supprime jamais `quote_number` ni `patient_accepted_sign`
> (obligatoires à l'enregistrement).

## Les huit points

| # | Point | Comment le détecter | Correction |
|---|---|---|---|
| 1 | Actes et prix | `treatments` (ou `treatments_plus`) et un total (`total_price` ou `total_vat_price`) présents | Signaler seulement, ne jamais reconstruire le tableau des actes |
| 2 | Date du devis | `issue_date` présent | L'ajouter près du bloc du praticien |
| 3 | Praticien qui fait l'acte | `issuer_name`, avec `issuer_id_no_1` (RPPS) et `issuer_speciality`. Les clés `doctor_*` impriment le médecin référent du patient, figé à la création, et non le praticien de la ligne | Si les médecins créent eux-mêmes leurs devis : remplacer les clés `doctor_*` par leurs équivalents `issuer_*` (liste ci-dessous). Si quelqu'un d'autre les crée (secrétaire, coordinatrice) : ne pas remplacer, garder ou utiliser `doctor_*` (voir SKILL.md, étape 2) |
| 4 | Signature du médecin | `issuer_sign` ou `doctor_sign` présent | Médecins qui créent leurs devis : `issuer_sign` (remplace `doctor_sign`), seulement quand chaque médecin émetteur a une signature enregistrée. Quelqu'un d'autre crée les devis : `doctor_sign`, sans remplacement, seulement quand le médecin du patient a une signature enregistrée |
| 5 | Mention « non thérapeutique » (D. 1152-8, III, 2°) | Le texte contient « cadre non thérapeutique » | Bloc légal |
| 6 | Événements indésirables graves (D. 1152-8, III, 1°) | Le texte contient « indésirables graves » | Bloc légal |
| 7 | Article D. 1152-9 reproduit | Le texte contient « D. 1152-9 » et ses quatre paragraphes | Bloc légal |
| 8 | Deux signatures du patient avec leurs dates | `draft_patient_accepted_sign` + `draft_accepted_date` (provisoire, le jour de la remise) et `patient_accepted_sign` + `accepted_date` (définitive, cinq jours après au plus tôt) | Zone de signatures du bloc |

## Remplacements `doctor_*` vers `issuer_*`

À appliquer seulement quand les médecins créent eux-mêmes leurs devis ; sinon aucun remplacement.

| Ancienne clé | Nouvelle clé |
|---|---|
| `doctor_name` | `issuer_name` |
| `doctor_first_name` | `issuer_first_name` |
| `doctor_last_name` | `issuer_last_name` |
| `doctor_speciality` | `issuer_speciality` |
| `doctor_id_no_1` | `issuer_id_no_1` |
| `doctor_id_no_2` | `issuer_id_no_2` |
| `doctor_sign` | `issuer_sign` (sous la règle du point 4) |

Garde le libellé et la mise en forme autour de la clé ; ne change que le nom de la clé dans `class` (et le libellé
du `value` si celui-ci dit « médecin référent »).

## Hors périmètre

Un modèle qui porte `social_security_treatments`, `social_security_treatments_surgeon` ou
`social_security_treatments_anaesthetist`, ou dont le nom contient « chirurgie », « CCAM » ou « bloc », est
« non concerné par ce décret » : tu le listes ainsi et tu n'y touches pas. Si son usage n'est pas clair, pose une seule
question au praticien (« À quoi sert le modèle "X" : des actes esthétiques, ou de la chirurgie ? »).

## Réutiliser l'existant

Une zone de signatures, un `template_text` ou une phrase légale déjà présents dans le modèle sont complétés, jamais
dupliqués : ajoute seulement ce qui manque, à la place où le modèle les met déjà. Pour comparer, cherche la clé ou
les mots repères du tableau ci-dessus, pas la mise en page.

## Dérogation au délai de réflexion

Le modèle porte une liste `template_texts` (textes prédéfinis, choisis à la création d'un devis). La mise à jour
remplace toute la liste : envoie donc **les textes existants plus le nouveau** (nom et contenu dans `texte-legal.md`,
§ Texte de dérogation). Si un texte de ce nom existe déjà, n'en ajoute pas. Vérifie aussi que le modèle porte
l'élément `template_text`, juste au-dessus des signatures du patient : ajoute-le s'il manque, réutilise-le s'il est là.
