# Téléphonie : l'agent vocal IA, la réception des appels, les appels à revoir

Tu **guides** : tu ne passes aucun appel, tu ne modifies aucun réglage de téléphonie et tu n'achètes aucune minute à la place du client. Aucun prix de ta part.
Tout se passe sur [ordinateur]. Pour le journal des appels, les relances et les leads : `references/messages-sms-whatsapp.md`.

## Ce que fait l'agent vocal
Un agent vocal IA répond au téléphone de la clinique : il décroche quand l'accueil ne peut pas (soirs, week-ends, heures de soins), accueille l'appelant avec la phrase choisie,
répond selon les instructions de la clinique, et peut passer la main à une personne selon des conditions. Après chaque appel, l'IA lui donne un **statut** selon les règles de la clinique, et un résumé
et une transcription sont gardés sur la page Appels. L'agent est une **option** : sans elle, la page Téléphonie propose de l'ajouter (« Ajoutez l'agent vocal » ; « L'option agent vocal n'est pas active sur votre abonnement »)
et le propriétaire doit la débloquer.

## Réglages › Téléphonie
Paramètres → **Téléphonie**. En haut, la **carte d'état** :
- le numéro de l'agent et son état (« Actif » ou « En pause », boutons **Pause** / **Activer**) ;
- « Actuellement, un appelant joint : » (qui répond à cet instant, d'après les réglages enregistrés) ;
- « Minutes restantes » avec « Recharger » ;
- « Appels à revoir » avec « Voir les appels à revoir » (ou « Rien à revoir pour le moment »).
- **Appel test** : parler à l'agent depuis le navigateur. Un appel test ne consomme pas de minutes.

Cinq onglets, dans cet ordre. Un point « À vérifier » sur un onglet signale quelque chose à régler.
1. **Agent** : nom, langue parlée, voix, comportement d'accueil (attendre que l'appelant parle, ou démarrer la conversation), phrase d'accueil, durée maximale d'appel, et **Instructions**
   (comment accueillir et ce que l'agent peut faire ; « Rédiger avec Jarvis » propose un brouillon à partir d'une description du cabinet). Relire les détails (horaires, étage…) avant d'enregistrer.
2. **Réception des appels** : qui décroche et quand. Quatre modes : « L'agent répond à tous les appels » ; « Faire sonner une ligne d'abord » (l'agent prend les appels sans réponse, avec une durée de sonnerie) ;
   « Clinique pendant ses horaires, IA en dehors » ; « Télésecrétariat pendant ses horaires, IA en dehors ». Avec des horaires, on ajoute des plages par jour (un horaire qui passe minuit se répartit sur deux jours)
   et des **fermetures** ou **ouvertures exceptionnelles** (la fermeture l'emporte toujours). Le panneau « Qui répond, et quand ? » montre la semaine type et permet de **« Vérifier la réception »** pour une date et une heure :
   il lit les réglages enregistrés, n'appelle personne. Plus bas, « Renvoi de votre ligne vers l'agent » donne les codes à composer (*21 pour tout renvoyer une fois pour toutes, #21# pour l'annuler) et les étapes par opérateur ;
   la case de confirmation est à cocher une fois le renvoi fait. Enfin « Enregistrement des appels décrochés par un humain » (désactivé par défaut ; en France, le laisser ainsi sauf base légale).
   L'enregistrement de l'audio concerne aussi les appels de l'agent : ne pas le recommander à la légère.
3. **Qualification** : les statuts donnés à chaque appel et leur « règle d'attribution par l'IA » (« Appliquer ce statut quand… »). Un statut sans règle ne se fie qu'à son nom. Des statuts de départ sont fournis.
4. **Transferts** : « Ajouter une condition de transfert » (quand l'appelant demande un humain, dit un mot-clé, ou après n minutes), vers quel numéro (format international), avec une consigne et éventuellement des créneaux.
   Sans condition, l'agent garde tous les appels.
5. **Forfait** : minutes restantes (celles du forfait et celles achetées à la demande), date de renouvellement, « Acheter des minutes » (paiement en ligne ; un prélèvement SEPA reste en attente quelques jours),
   et la **recharge automatique** : « Quand il reste moins de… minutes, ajouter… », « Activer ». Elle est prélevée sur le moyen de paiement par défaut (avatar → **Facturation**), une fois par semaine au plus ;
   seul un administrateur de la clinique la règle. Quand il reste peu de minutes et que la recharge est éteinte, un bandeau le dit sur cet onglet et la carte d'état propose « Recharger ».

**Première mise en service** : l'assistant « Configurez votre standard téléphonique » demande le nom et les instructions, puis **« Obtenir mon numéro »** : un numéro français est attribué et **la facturation mensuelle de l'agent démarre**
(préviens le client avant qu'il clique, sans citer de montant). L'agent est alors en service ; on teste, on règle les statuts, puis la réception des appels et le renvoi de la ligne.

## L'onglet « À revoir » de la page Appels
Barre de gauche → **Appels** → onglet **« À revoir »** (à côté de « Tous les appels »). Un bandeau « Points à revoir dans les appels de votre agent : n » et un badge sur l'icône Appels signalent qu'il y a des cartes.
L'IA analyse les appels des 30 derniers jours et repère ceux où l'appelant n'a pas eu ce qu'il voulait ; chaque **carte** donne ce qui s'est passé, un conseil (qui peut se tromper) et des boutons. Listes : « À traiter », « Vos consignes », « Vos réglages », « De notre côté », « Traités ».
- **Conseil : complétez vos consignes** : « Ajouter à mes consignes » ouvre l'onglet Agent avec le texte proposé à la fin des instructions ; relire, corriger les crochets à compléter. Puis « C'est fait ».
- **Conseil : vérifiez vos réglages** : « Ouvrir les réglages de téléphonie ». Cartes de panne : forfait épuisé (« Recharger des minutes »), agent en pause (« Réactiver l'agent »), option non active (« Voir le forfait »).
- **Le problème est de notre côté** (par exemple un rendez-vous annoncé mais absent de l'agenda, ou un appelant non entendu) : « Rappeler » la personne pour la prévenir, puis **« Signaler à l'équipe Nextmotion »** ; la carte passe à « Signalé », et la réponse arrive dans « Support & tickets ». Ne dis pas que c'est corrigé tant que la carte ne dit pas « Corrigé par Nextmotion ».
- **« Écouter l'appel »** pour entendre l'échange ; **« C'est fait »** classe la carte en « Corrigé, on surveille » ; **« Ce conseil est faux »** l'écarte avec une raison (ce n'était pas un vrai appel, l'agent a bien répondu, le conseil ne correspond pas, autre).
  Si le même problème revient, la carte rouvre en le disant.

## Webhooks de fin d'appel
Pour envoyer les appels vers un autre outil (Zapier, Make, une adresse web) : Paramètres → **Centre d'intégration** → **Webhooks**, ajouter un webhook sur l'événement **« Appel terminé »** (envoyé à la fin de chaque appel de l'agent,
y compris sans réponse ou occupé) ou sur celui du **résumé** de l'appel (envoyé quand le résumé et la transcription sont prêts, un peu plus tard). Zapier et Make demandent l'option « API et automatisations » (`shared/options-et-credits.md`).

## Quand les appels se passent mal
Dans cet ordre, en demandant ce que dit la carte d'état et l'onglet « À revoir » :
1. **L'agent ne décroche pas** : état « En pause » (bouton Activer) ; minutes à zéro (sans minute, l'appel sonne sur la ligne de réception si elle est saisie, sinon l'appelant entend un message et l'appel se termine) ;
   option non active ; renvoi de la ligne jamais fait ou défait (onglet Réception des appels, codes de renvoi, case de confirmation).
2. **Un autre téléphone sonne au mauvais moment** : « Vérifier la réception » avec la date et l'heure ; horaires, fermetures exceptionnelles, fuseau horaire de la clinique, durée de sonnerie.
3. **L'agent se trompe, ne sait pas répondre, ne passe pas la main** : cartes « À revoir », instructions de l'onglet Agent, conditions de l'onglet Transferts (numéro au format +33…).
4. **Des appels sans statut ou avec un mauvais statut** : onglet Qualification, écrire la règle de chaque statut.
5. **Un rendez-vous annoncé n'existe pas dans l'agenda, ou l'appelant n'a pas été entendu** : problème de notre côté ; rappeler la personne, puis « Signaler à l'équipe Nextmotion ».
6. Toujours rien : le support (`references/support-et-assistance.md`), avec l'heure approximative de l'appel et le numéro de l'appelant.
