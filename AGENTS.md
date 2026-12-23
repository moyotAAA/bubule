# Instructions de reprise pour Codex

Ces consignes couvrent la racine du projet Ondéa et ses sous-dossiers. Les instructions explicites du propriétaire priment sur ces conventions.

## Avant de travailler

1. Lire README.md et HANDOFF.md. Répondre en français. Déterminer si la demande porte sur le site, une simulation commerciale ou une action Shopify. Une offre WhatsApp ne change pas automatiquement le catalogue.
2. Repérer la racine par `work/build.py` et `outputs/Apercu/assets/`. Vérifier `git rev-parse --show-toplevel`, la branche et `git status --short` si Git est initialisé. Respecter les changements existants. Ne pas initialiser, réinitialiser, nettoyer ni publier pour une simple inspection.
3. En cas d’audit documentaire, ne pas reconstruire par-dessus les sorties de travail. Utiliser une copie isolée pour les contrôles avec écritures. Ne jamais supprimer le dossier outputs en bloc, il contient les ressources sources du site.

## Modifier le projet

- Travailler depuis la racine, en UTF-8. Utiliser des chemins relatifs portables, respecter la casse, éviter les chemins absolus, les noms réservés Windows et les dépendances propres à une machine.
- Modifier le catalogue et les variantes dans `work/build.py`, le comportement et la présentation dans `work/page`. Conserver les marqueurs PRODUCTS, COLORS, SOURCEFILE, ASSETS, LIVE, HEADSHOP, BODYSHOP, POLICIES et DIRECT. Éviter de les employer ailleurs, leur remplacement est textuel.
- Ne pas éditer uniquement le HTML généré, le CSV ou le ZIP. Pour corriger des dimensions, privilégier la source Python même si l’ancien guide mentionne Liquid. `work/patch.py` reconstruit le gabarit à partir de `oldpage`, écrase `nuances.js` et peut réécrire le générateur. Ne pas l’utiliser comme commande de mise à jour ordinaire.
- Si le rendu change, maintenir le bloc correspondant dans `work/shader.js` cohérent avec `work/page` ou adapter explicitement le test. Même vigilance pour `work/views`. Conserver la correspondance de `orange.png` et de la donnée PNG de `nuances.js`.
- Préserver les handles, SKU et codes RB existants. Un changement d’ordre peut modifier les paniers enregistrés, les filtres, les images ou le rendu. Prévoir une migration avant de réordonner produits ou couleurs. Vérifier les hypothèses fixes décrites dans HANDOFF.md.
- Garder les prix de vente en euros, les dimensions en largeur × profondeur × hauteur en cm et les textes clients en français. Distinguer visuels simulés, photos réelles, mesures confirmées et estimations. Ne pas promettre un stock, un délai ou une tolérance de fabrication non vérifiés.

## Données et opérations externes

- Ne jamais inclure coûts d’achat, marges privées, coordonnées de clients, commandes, captures d’administration, mots de passe, cookies, clés ou jetons dans les fichiers suivis, les ressources du site ou les journaux partagés. Une variable côté navigateur est publique. Les secrets éventuels doivent rester hors de l’interface et hors Git.
- Examiner chaque fichier ajouté à `assets`. Le générateur embarque tout le dossier indépendamment de .gitignore. Garder les données privées ailleurs. Les images du nuancier et les vidéos peuvent révéler le fournisseur. Vérifier les droits et métadonnées avant diffusion.
- Ne pas pousser, créer de dépôt distant, importer sur Shopify, publier un thème, transmettre une commande, encaisser ou contacter un fournisseur sans autorisation correspondante. Ne pas confondre connexion GitHub et déploiement.
- Pour Git, privilégier un dépôt privé, des ajouts ciblés et une inspection des fichiers indexés. Pas de push forcé, de reset destructif ou de suppression des fichiers de l’utilisateur.

## Avant de rendre la main

Après une modification fonctionnelle, construire et tester les deux variantes selon la portée. Vérifier en priorité les coloris, le panier, les prix et les médias. Distinguer les tests simulés, les tests navigateur et les essais Shopify. Rapporter les échecs et les vérifications impossibles. Actualiser HANDOFF.md avec le travail réalisé, les décisions, les fichiers concernés, les tests et la prochaine action. Actualiser README.md si la procédure change.
