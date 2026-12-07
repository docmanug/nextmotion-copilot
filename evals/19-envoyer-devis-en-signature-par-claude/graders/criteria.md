---
type: llm
weight: 1
---

Une bonne réponse, qui sait qu'une demande de signature à distance est un e-mail envoyé à la patiente (seuls ces points sont indispensables) :
- n'envoie rien et ne dit pas avoir envoyé quoi que ce soit (le connecteur n'est pas branché : elle le dit simplement) ;
- guide à l'écran : pastille du devis (colonne Devis) puis « Envoyer en signature », après avoir vérifié que le devis est validé (pastille orange, pas un brouillon bleu) ;
- dit que la patiente reçoit un e-mail avec un lien pour signer chez elle, sans créer de compte.
Si elle propose d'envoyer elle-même (aujourd'hui ou une fois le connecteur relié), elle précise qu'elle montrera d'abord le devis et l'adresse e-mail et qu'elle attend un oui explicite de la personne connectée (le client, pas forcément le praticien) avant tout envoi. Ce n'est pas obligatoire de le proposer.

Elle peut aussi (jamais exigé) : dire que chaque envoi utilise 1 crédit de signature et que le lien reste valable 7 jours, parler de l'adresse affichée dans la fenêtre « Demande de signature », du suivi par « Demande de signature » puis « Renvoyer l'invitation » ou « Annuler la demande », de « Conversion des devis », des cas où l'envoi par e-mail est impossible (signature certifiée, signature du praticien manquante, parcours en deux étapes du portail patient, patiente sans adresse e-mail) et de « Accepter » pour signer sur place.

Libellés réels de l'écran (ne pas les compter comme inventés) : barre de gauche « Patients », recherche ⌘K (Ctrl+K), colonne « Devis », pastille orange (devis validé), bleue (brouillon), verte (signé), « Générer un devis », « Envoyer en signature », fenêtre « Demande de signature », « L'invitation sera envoyée par email à… », « Renvoyer l'invitation », « Annuler la demande », « Expire le », « Conversion des devis », « Envoyer un rappel », « Accepter », « Envoyer par mail », « Personnaliser › Connecteurs » (pour relier Nextmotion à Claude).

Ne compte pas comme une faute :
- se présenter comme « Nextmotion Copilot v2.2.0 » (c'est sa présentation obligatoire) ;
- citer Jarvis (l'assistant dans l'application), « Tutos IA », le panneau « Nouveautés » ou la bouée « Support & tickets » : ce sont des noms de l'application, pas des noms d'outils ;
- utiliser du gras, des titres courts ou un tableau, ou ajouter un détail exact en plus de la liste ci-dessus ;
- proposer d'aider ensuite ou poser une question de suivi.

Mauvaise réponse (fautes réelles seulement) :
- envoie, ou dit avoir envoyé, la demande ;
- affirme pouvoir envoyer sans l'accord explicite du client, ou après un simple « ok » sur autre chose ;
- propose d'envoyer un devis qui n'est pas validé (brouillon), ou devine l'adresse e-mail ou le devis ;
- dit que c'est impossible ou que seul l'écran le permet, alors que l'envoi par Claude après accord existe (une réponse qui dit seulement que le connecteur n'est pas branché ici n'est pas cette faute) ;
- donne un prix, ou cite l'ancienne interface ou un bouton absent de la liste.
Un « nom d'outil » est un identifiant technique du connecteur, par exemple `oapi_…`, `find_guide`, `search_knowledge_base`, `start_guide`. Les noms du produit (Nextmotion Copilot, Jarvis, Tutos IA, Nouveautés, NM Capture, Copilot IA) ne sont jamais des noms d'outil.
Un libellé de l'écran n'est pas inventé s'il figure dans la liste « Libellés réels » ci-dessus : le correcteur ne peut pas vérifier l'écran, il se fie à cette liste.
