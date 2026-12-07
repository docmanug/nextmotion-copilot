# Texte légal : décret n° 2026-1043 et bloc à insérer

> Source : Décret n° 2026-1043 du 12 novembre 2026 (JORF n°0266 du 14/11/2026, texte n°18, NOR SFHH2628760D), article 1er, extrait.
> Copié le 07/12/2026 de la reproduction intégrale du JO (kohenavocats.com, source DILA), recoupé par extraits avec Légifrance (JORFTEXT000055087571) le même jour.
> Portail désigné par D. 1413-58 : portail de signalement des événements sanitaires indésirables, https://signalement.social-sante.gouv.fr (répond le 07/12/2026).
>
> Le texte ci-dessous est recopié mot pour mot : ne le reformule jamais, ne le raccourcis pas, ne change ni les
> guillemets ni les accents. Il sert à deux choses : savoir ce que le devis doit porter, et fournir le bloc à insérer.

## 1. Article D. 1152-8, III (le devis)

III. - Le médecin remet un devis détaillé à la personne conformément à l'arrêté pris en application de l'article L. 112-1 du code de la consommation. Ce devis mentionne également :
1° Les modalités de déclaration des évènements indésirables graves associés aux soins, au moyen notamment du site internet mentionné à l'article D. 1413-58 du présent code ;
2° Le fait que les actes à visée esthétique sont réalisés dans un cadre non thérapeutique, donc non obligatoire et relèvent du choix personnel de la personne.

## 2. Article D. 1152-9 (le délai de cinq jours), quatre paragraphes

Un délai minimum de cinq jours doit être respecté après la remise du devis détaillé, daté et signé par le médecin avant la réalisation de l'acte pour lequel le devis a été effectué.
Il est possible de déroger à ce délai à la demande de la personne et s'il s'agit d'un mineur, avec l'accord des titulaires de l'autorité parentale et, s'il s'agit d'une personne majeure protégée, avec l'accord de la personne chargée de la mesure de protection juridique avec représentation relative à la personne, lorsque l'acte s'inscrit dans une série d'actes de même nature à laquelle la personne a préalablement consenti, réalisés selon la même technique et par le même médecin.
Le médecin, qui a rencontré la personne concernée, effectue lui-même les actes, procédés, techniques ou méthodes mentionnés sur le devis.
Les dispositions du présent article sont reproduites sur chaque devis.

Le quatrième paragraphe impose que ces dispositions soient reproduites sur **chaque devis** : c'est le rôle du bloc ci-dessous.

## 3. Bloc à insérer

À placer après les totaux et avant la zone de signatures du modèle, tel quel (paragraphes seulement, jamais de
`<table>`). Les sept premiers paragraphes (du titre jusqu'à « Les dispositions du présent article sont reproduites sur chaque
devis. ») forment les mentions ; « Devis émis le… » et tout ce qui suit forment la zone de signatures. Si le modèle a déjà une de ces lignes, complète-le au lieu de la doubler
(voir `checklist.md`, § Réutiliser l'existant).

```html
<p style="font-size: 8.5pt; margin-top: 12px;"><strong>Mentions obligatoires (décret n° 2026-1043 du 12 novembre 2026)</strong></p>
<p style="font-size: 8.5pt;">Les actes à visée esthétique sont réalisés dans un cadre non thérapeutique, donc non obligatoire et relèvent du choix personnel de la personne.</p>
<p style="font-size: 8.5pt;">Événements indésirables graves : tout événement indésirable grave associé aux soins peut être déclaré sur le portail de signalement des événements sanitaires indésirables, https://signalement.social-sante.gouv.fr.</p>
<p style="font-size: 8.5pt;"><strong>Article D. 1152-9 du code de la santé publique.</strong> Un délai minimum de cinq jours doit être respecté après la remise du devis détaillé, daté et signé par le médecin avant la réalisation de l'acte pour lequel le devis a été effectué.</p>
<p style="font-size: 8.5pt;">Il est possible de déroger à ce délai à la demande de la personne et s'il s'agit d'un mineur, avec l'accord des titulaires de l'autorité parentale et, s'il s'agit d'une personne majeure protégée, avec l'accord de la personne chargée de la mesure de protection juridique avec représentation relative à la personne, lorsque l'acte s'inscrit dans une série d'actes de même nature à laquelle la personne a préalablement consenti, réalisés selon la même technique et par le même médecin.</p>
<p style="font-size: 8.5pt;">Le médecin, qui a rencontré la personne concernée, effectue lui-même les actes, procédés, techniques ou méthodes mentionnés sur le devis.</p>
<p style="font-size: 8.5pt;">Les dispositions du présent article sont reproduites sur chaque devis.</p>
<p>Devis émis le <input class="embed-autocomplete issue_date--autocomplete" type="button" value="&lt;Date d'émission&gt;"> par <input class="embed-autocomplete issuer_name--autocomplete" type="button" value="&lt;Nom de l'émetteur&gt;">, <input class="embed-autocomplete issuer_speciality--autocomplete" type="button" value="&lt;Spécialité de l'émetteur&gt;">, RPPS <input class="embed-autocomplete issuer_id_no_1--autocomplete" type="button" value="&lt;N° RPPS de l'émetteur&gt;"></p>
<p>Signature du médecin : <input class="embed-autocomplete issuer_sign--autocomplete" type="button" value="&lt;Signature de l'émetteur&gt;"></p>
<p><input class="embed-autocomplete template_text--autocomplete" type="button" value="&lt;Texte prédéfini&gt;"></p>
<p>Remis au patient le <input class="embed-autocomplete draft_accepted_date--autocomplete" type="button" value="&lt;Date de signature (brouillon)&gt;"></p>
<p>Signature du patient à la remise du devis : <input class="embed-autocomplete draft_patient_accepted_sign--autocomplete" type="button" value="&lt;Signature du patient (brouillon)&gt;"></p>
<p>Bon pour accord le <input class="embed-autocomplete accepted_date--autocomplete" type="button" value="&lt;Date de signature&gt;"> (au moins cinq jours après la remise, sauf dérogation prévue à l'article D. 1152-9)</p>
<p>Signature du patient : <input class="embed-autocomplete patient_accepted_sign--autocomplete" type="button" value="&lt;Signature du patient&gt;"></p>
```

**Règle de la personne qui crée les devis** : quand quelqu'un d'autre que le médecin crée les devis (secrétaire,
coordinatrice), dans le bloc ci-dessus `issuer_name`, `issuer_speciality`, `issuer_id_no_1` et `issuer_sign` deviennent
`doctor_name`, `doctor_speciality`, `doctor_id_no_1` et `doctor_sign` (libellés « Nom du médecin », etc.), le reste
inchangé.

**Règle de la signature du médecin** : n'écris pas la ligne « Signature du médecin » tant que le praticien n'a pas
confirmé que chaque médecin qui émet des devis a enregistré sa signature (sinon Nextmotion refuse d'émettre le devis).
Sans cette ligne, garde le reste du bloc.

## 4. Texte de dérogation

Nom : « Dérogation au délai de réflexion »

Contenu :

```html
<p>À ma demande, cet acte s'inscrit dans une série d'actes de même nature à laquelle j'ai préalablement consenti, réalisés selon la même technique et par le même médecin. Je renonce au délai de réflexion de cinq jours prévu à l'article D. 1152-9 du code de la santé publique.</p>
```

Ce texte s'ajoute aux textes prédéfinis du modèle (voir `checklist.md`, § Dérogation).
