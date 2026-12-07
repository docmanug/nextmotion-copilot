# Version mensuelle du plugin

Une version mineure par mois (2.2.0 en décembre 2026, 2.3.0 en janvier 2027, puis 2.4.0…). Objectif : le plugin parle de ce
qui est en production dans Nextmotion, pas de ce qui l'était il y a trois mois. Mêmes règles de copie que pour la 2.2.0 :
vouvoiement, jamais de prix, aucun nom de client ni de membre de l'équipe, rien du CRM-IA ni des agents internes, aucun numéro
de ticket ou de PR, pas de tiret long, nouvelle interface seulement.

## Procédure, dans l'ordre

1. **Mettre le Mono à jour** (lecture seule, ne jamais le modifier ni changer sa branche) :
   `git -C ~/Projets/Nextmotion-Mono fetch -q`. La référence est `origin/main`.
2. **Produire le brouillon** depuis la racine du dépôt :
   `python3 scripts/nouveautes.py`. Il lit les notes du Cerveau Nextmotion (`2 Domaines/Produit/Nouveautes/`) plus récentes que la
   ligne `a-jour-au` de `shared/nouveautes.md`, ne garde que « Pour les cliniques » et « Corrections », et écrit le brouillon
   hors du dépôt (`~/Projets/Autres/nm-tools/copilot-<version>/brouillon-nouveautes.md`). Options : `--depuis AAAA-MM-JJ`,
   `--cerveau DIR`, `--sortie FICHIER`. Le brouillon nomme des clients : ne jamais le copier dans le dépôt.
3. **Réécrire** les nouveautés dans `shared/nouveautes.md` (une ligne par nouveauté, mois en cours en tête, nouvelle ligne
   `a-jour-au` et nouvel en-tête « à jour au… ») et, quand une nouveauté change un chemin, une règle ou une réponse, dans les
   fichiers des skills concernés. Écrire pour une clinique : ce que ça lui apporte, où le trouver.
4. **Vérifier dans le code** avant d'écrire : chaque chemin d'écran doit correspondre à un libellé français de `Webapp/`
   (`git -C ~/Projets/Nextmotion-Mono grep -n "<terme>" origin/main -- Webapp Backend`, libellés dans
   `Webapp/libs/i18n/src/locales/fr.json`). Une fonction « à vérifier » reste hors du plugin tant qu'elle n'est pas confirmée.
   Ne jamais écrire : un pilote comme disponible, une fonction non encore en production, une correction annoncée tant que le
   chantier est ouvert (par exemple l'envoi de photos depuis l'iPhone).
5. **Monter la version mineure** (manifestes, `README.md`, `CHANGELOG.md`, texte de présentation de `shared/regles-communes.md`),
   puis `scripts/sync-shared.sh` et `scripts/sync-shared.sh --check`.
6. **Evals** : `claude plugin eval` (les scénarios sont dans `evals/`), les corriger ou en ajouter selon les nouveautés.
7. **Pull request**, puis la CI (`validate.yml`) doit passer.
8. **Publier** : fusion, tag, release GitHub avec le zip du plugin.
9. **Préparer le mois suivant** : déposer la tâche dans
   `~/Emmanuel ELARD/Second Cerveau/0 INBOX/AAAA-MM-JJ-tache-copilot-<version>.md` avec `type: tache` en tête, par exemple :

   ```
   ---
   type: tache
   ---
   - [ ] Préparer Nextmotion Copilot 2.3.0 (procédure : docs/VERSION-MENSUELLE.md) 📅 2027-01-05
   ```

## À retenir

- Le script ne produit qu'un brouillon : il n'écrit jamais dans le dépôt ni dans le Cerveau Nextmotion.
- Prochaine version : 2.3.0, en janvier 2027.
