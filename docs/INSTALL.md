# Installer Nextmotion Copilot, pas à pas

Une seule procédure, la même que dans Nextmotion (Paramètres › Centre d'intégration › Plugin Claude).

## Avant de commencer

Il vous faut un compte Claude payant (Pro, Max, Team ou Enterprise).

Il vous faut aussi un compte Nextmotion, et Claude Desktop à jour (Mac ou Windows) ou claude.ai dans votre navigateur.

## Claude Desktop et claude.ai

1. Copiez le lien du plugin : `https://github.com/docmanug/nextmotion-copilot`
2. Dans Claude (l'application ou claude.ai), ouvrez Personnaliser › Plugins, cliquez sur Parcourir puis sur le +, choisissez Ajouter une place de marché puis Ajouter un dépôt, et collez le lien.
3. Installez Nextmotion Copilot. Quand Claude vous le demande, connectez-vous avec votre compte Nextmotion et choisissez Toujours autoriser.
4. Ouvrez une nouvelle conversation et tapez : `configure mon compte Nextmotion`
5. Pour couper l'accès à tout moment : Personnaliser › Connecteurs › Nextmotion › Déconnecter.

La connexion à Nextmotion en détail : [`../CONNECTORS.md`](../CONNECTORS.md).

Le plugin demande à Claude de ne lire un dossier patient que si vous l'interrogez sur ce patient, et de n'écrire qu'à votre demande, après un récapitulatif, jamais dans le contenu médical du dossier d'un vrai patient (notes, comptes rendus, antécédents, ordonnances). Nextmotion ne bloque pas ces actions : Claude agit avec les droits de votre compte.

## Plan B : le zip

Si vous ne voyez ni « Ajouter une place de marché » ni « Ajouter un dépôt » :

1. Téléchargez `nextmotion-copilot-<version>.zip` sur la [dernière Release](https://github.com/docmanug/nextmotion-copilot/releases/latest).
2. Dans **Personnaliser › Plugins**, choisissez de téléverser un plugin et sélectionnez le zip.
3. Reprenez à l'étape 3 ci-dessus.

Ou passez par Claude Code (ci-dessous).

## Claude Code

```text
/plugin marketplace add docmanug/nextmotion-copilot
/plugin install nextmotion-copilot@nextmotion-copilot
```

Puis `/mcp` pour connecter Nextmotion, et tapez `configure mon compte Nextmotion`.

## Mettre à jour

- Claude Desktop / claude.ai : Personnaliser › Plugins, ouvrez la place de marché Nextmotion, **Vérifier les mises à jour**. Activez **Synchroniser automatiquement**.
- Claude Code : `/plugin marketplace update`.

## Pour toute l'équipe

Chaque collaborateur peut installer le plugin lui-même. Avec un plan Team ou Enterprise, l'administrateur peut l'ajouter pour tous depuis les réglages de l'organisation (section des plugins) : téléverser le zip de la Release, ou synchroniser depuis GitHub. Les libellés peuvent varier un peu selon votre version.

## Si ça ne marche pas

| Ce que vous voyez | Que faire |
|---|---|
| Le connecteur Nextmotion n'apparaît pas | Vérifiez que le plugin est bien installé et activé, ouvrez une nouvelle conversation. Sinon, ajout manuel : voir [`../CONNECTORS.md`](../CONNECTORS.md). |
| Claude ne réagit pas à « configure mon compte Nextmotion » | Ouvrez une nouvelle conversation après l'installation, ou appelez `/nextmotion-copilot:configurer-compte`. |
| La connexion Nextmotion échoue | Utilisez le même e-mail et mot de passe que sur le logiciel. Essayez de déconnecter puis reconnecter le connecteur. |
| Claude répond qu'il n'a pas accès à une fonction | Votre rôle Nextmotion ne le permet peut-être pas : demandez au propriétaire du compte. |
| Vous avez une ancienne version | Voir « Mettre à jour » ci-dessus. |

Toujours bloqué ? Écrivez à support@nextmotion.net en indiquant votre application (Desktop, claude.ai, Claude Code) et ce que vous voyez à l'écran.
