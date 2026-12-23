# Ondéa — Collection Bulle

Boutique en français destinée au marché français, avec un aperçu local et un thème Shopify à importer. Le client peut filtrer cinq modèles, examiner les photos, simuler 32 tissus et préparer son panier. Le paiement local est désactivé. Aucune mise en production ni liaison fournisseur n’est attestée.

**Nouvelle session Codex** — lire [AGENTS.md](AGENTS.md) puis [HANDOFF.md](HANDOFF.md) avant de modifier des fichiers. Les tarifs proposés en conversation diffèrent du catalogue généré.

## [Voir le fichier index.html sur GitHub](outputs/Apercu/index.html)

Pour afficher le site sur Mac ou Windows, clonez le dépôt ou téléchargez-le avec **Code → Download ZIP** et extrayez l’archive. Ouvrez ensuite **outputs → Apercu → index.html** dans un navigateur. Gardez le dossier `assets` à côté du fichier. Aucune installation nécessaire pour cet aperçu.

## Reconstruire après une modification des sources

Prérequis de construction : Python 3.9 ou plus récent avec la bibliothèque standard et un navigateur moderne. Aucun serveur applicatif, outil npm ou compte Shopify nécessaire pour l’aperçu. Exécuter les commandes depuis la racine qui contient ce fichier.

**macOS, Terminal**

```sh
python3 -X utf8 work/build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory outputs/Apercu
```

**Windows, PowerShell**

```powershell
py -3 -X utf8 work/build.py
py -3 -m http.server 8000 --bind 127.0.0.1 --directory outputs/Apercu
```

Si le lanceur Windows `py` manque, utiliser `python` après avoir vérifié sa version. Ouvrir [l’aperçu local](http://127.0.0.1:8000/) puis arrêter le serveur avec Ctrl+C. Le fichier `outputs/Apercu/index.html` peut aussi s’ouvrir directement après construction. Utiliser de préférence HTTP pour tester la persistance du panier. Le panier est propre au navigateur et à l’origine du site.

**Avant toute reconstruction sur un dossier existant**, conserver les modifications manuelles éventuelles des trois sorties ci-dessous. Le générateur les remplace. Vérifier également le contenu de `outputs/Apercu/assets/` car chaque entrée est reprise dans le thème, même si Git l’ignore.

## Sources et sorties

| Chemin | Rôle |
| --- | --- |
| `work/build.py` | Python standard, catalogue, noms et coordonnées des tissus, génération HTML, CSV et Liquid |
| `work/page` | Gabarit actuel sans extension, HTML, CSS responsive et JavaScript natif |
| `outputs/Apercu/assets/` | Entrées indispensables conservées dans Git, 17 JPEG dont le nuancier, deux PNG, deux MP4 et `nuances.js` |
| `work/orange.png` | Planche source du rendu des coloris, également embarquée en base64 dans `nuances.js` |
| `work/oldpage`, `work/shader.js`, `work/views`, `work/patch.py` | Ancienne méthode d’assemblage et sources auxiliaires. Ne pas lancer le patch pour construire |
| `work/*.cjs` | Contrôles de développement facultatifs sous Node.js |
| `outputs/Installation.txt` | Guide existant pour Shopify, à compléter avec les précautions du HANDOFF |
| `outputs/Apercu/index.html` | Aperçu généré avec chemins locaux |
| `outputs/Catalogue.csv` | Import généré en UTF-8 avec BOM, cinq produits en brouillon, 160 variantes |
| `outputs/Ondea.zip` | Thème généré, 22 ressources, layout Liquid, 11 templates, configuration et locale française |

Le HTML est versionné avec ses ressources. Après une modification des sources, reconstruire et inclure le HTML mis à jour dans le même commit. Le CSV et le ZIP du thème restent exclus de Git. Les photos et vidéos de présentation destinées aux clients, hors dossier du site, restent locales. Elles ne seront pas récupérées par un clone.

## Fonctionnement

1. Le générateur remplace les marqueurs du gabarit pour créer deux versions. La version Shopify utilise `all_products` et les handles du CSV pour obtenir les variantes. Le thème est principalement contenu dans `layout/theme.liquid`.
2. Les pastilles découpent visuellement la photo `467f.jpg`. Canvas 2D applique une simulation de teinte à un visuel IA préexistant. Il n’y a aucun appel à un service d’IA pendant la navigation.
3. Le panier persiste dans `localStorage.ondea`. Les variantes Shopify sont rapprochées par préfixe RB. Le bouton de paiement du thème construit une URL de panier Shopify. Aucun backend, base de données, webhook ni automatisation Alibaba dans ce dossier.

## Vérifier

Contrôle de l’archive après construction avec `python3 -m zipfile -t outputs/Ondea.zip` sur Mac ou `py -3 -m zipfile -t outputs/Ondea.zip` sous Windows. Tester en local le parcours fiche → coloris → ajout → quantité → rechargement → paiement désactivé.

Pour les tests de rendu facultatifs dans un clone de confiance, installer Node.js avec npm. Les versions observées sont Node 24.24.0 et `@napi-rs/canvas` 0.1.100. Il n’existe pas de manifeste npm ni de verrou de dépendances.

```sh
npm install --prefix work --no-save --package-lock=false @napi-rs/canvas@0.1.100
node work/final.cjs
node work/verify.cjs
```

Le second test réécrit la planche locale `work/check.jpg`. Les deux tests utilisent `eval` sur le code local. Les limites des tests, le test navigateur Playwright et le test historique en échec sont détaillés dans [HANDOFF.md](HANDOFF.md).

## Passer du Mac au PC

Une fois un dépôt privé créé et alimenté avec autorisation, cloner sur chaque nouvelle machine avec `git clone URL_DU_DEPOT`, ouvrir sa racine dans Codex, puis suivre le démarrage ci-dessus. Ne jamais copier les dépendances natives du Mac sur Windows.

Sur les clones existants, vérifier `git status --short --branch` avant de travailler, puis `git pull --ff-only` si la branche suivie est propre. En cas de divergence, examiner l’historique avant toute intégration. Reconstruire si les sources ont changé sans mise à jour du HTML. En fin de session, documenter les changements, contrôler le diff et, si autorisé, valider puis pousser la branche avant de changer de poste. GitHub ne synchronise ni le panier, ni les fichiers ignorés, ni l’administration Shopify, ni les conversations Codex.
