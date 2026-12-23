# Ondéa — dossier de reprise

## Point d’arrêt

Le premier push sur main (4ae4dea) a été vérifié avec 38 fichiers. À la demande du propriétaire, le dépôt suit désormais aussi [outputs/Apercu/index.html](outputs/Apercu/index.html), accessible depuis le README. Les 22 ressources nécessaires sont suivies. La page locale correspond au générateur, sans changement fonctionnel. Pour les prochaines modifications, régénérer et versionner le HTML avec les sources. Sur un autre poste, préserver toute copie locale modifiée du HTML avant le premier pull de cette mise à jour.

Git a été initialisé sur le Mac sur la branche `main` sans historique local antérieur. Le distant `origin` est configuré pour `https://github.com/moyotAAA/bubule.git`. Le premier commit regroupe la documentation, les sources, les tests et les ressources vérifiées. Aucun changement de fonctionnalité, de prix ou de catalogue.

**À la reprise**, vérifier `git status -sb`, `git branch -vv` et, après authentification, `git ls-remote --symref origin HEAD refs/heads/main`. Comparer les identifiants avec `git rev-parse HEAD`. La configuration d’origin seule ne prouve pas qu’un push a réussi. Le connecteur GitHub dans Codex et Git en ligne de commande s’authentifient séparément. Si un historique distant existe, l’examiner avant toute intégration, sans forcer le push. Suivre ensuite le démarrage du README.

## Ce qui fonctionne dans le code

- Navigation française, menu mobile, bannière, filtres Tout / Canapés / Poufs, fiches dans une boîte de dialogue, photos réelles, deux vidéos d’atelier, FAQ, pied de page. CSS adaptatif avec seuils de 740 et 850 px.
- La bannière utilise `salon.png`, les cartes et le détail de maille utilisent les six zones de `studio.png`. Les galeries de fiches utilisent les JPEG fournisseur. L’affectation exacte de certaines photos de groupe par taille reste à vérifier.
- Nuancier accessible directement ou sur une fiche. Par défaut, le nuancier commence sur le deux places en Mandarine RB-08. Chaque fiche peut avoir son propre coloris initial. Le passage du nuancier à la fiche conserve la sélection. Après une vraie photo, choisir un coloris réaffiche la simulation.
- `paint` et `preview` utilisent une planche IA orange de 1 774 × 887 px, cinq zones de 584 × 436 px, des ombres conservées et une approximation des mailles bicolores. La pastille est issue de la photo `467f.jpg`. Les teintes simulées ne sont pas calibrées. Le moteur ne nécessite ni clé ni facturation IA.
- Le panier regroupe par modèle et couleur, gère les quantités, la suppression par décrément, le total et l’aperçu coloré. Il conserve des objets `{i,c,q}` dans `localStorage.ondea`. Les données restent locales au navigateur.
- `page(False)` génère l’aperçu avec V et D à null. `pay()` affiche un avertissement sans envoyer de commande. `page(True)` produit le thème. V contient pour chaque produit les tuples [code RB, identifiant de variante, prix en centimes, disponibilité]. D ouvre la fiche correspondant au handle Shopify. Le thème bloque normalement l’ajout si la variante est absente ou indisponible. La commande construit `/cart/id:quantité,...`. Pas d’intégration de paiement indépendante.
- Le thème s’appuie sur un layout global et des templates principalement vides. Aucun éditeur de sections complet. Les pages, la page 404 et le formulaire de mot de passe ont un contenu spécifique. Le footer Liquid référence les politiques de la boutique et son adresse e-mail.

## Catalogue réellement présent

`work/build.py` définit chaque ligne de p dans l’ordre [titre, suffixe du handle, prix en euros, dimensions, description, numéro RB initial à partir de 1, noms des images]. Les index JavaScript commencent à zéro. Le CSV contient 32 variantes par produit, des SKU internes uniques et des produits en brouillon. Les médias sont dans le thème, sans association média dans le CSV.

| Handle | Prix actuel | Dimensions en cm | Teinte initiale |
| --- | ---: | --- | --- |
| ondea-solo | 899 € | 112 × 105 × 72 | RB-30 |
| ondea-duo | 1 190 € | 190 × 108 × 76 | RB-07 |
| ondea-trio | 1 350 € | 240 × 108 × 76 | RB-01 |
| ondea-petit-pouf | 329 € | 80 × 80 × 36 | RB-26 |
| ondea-pouf-long | 849 € | Longueur 180, autres mesures à confirmer | RB-03 |

Sur Shopify les prix et disponibilités lus en direct priment sur les prix intégrés. Les cartes utilisent la première variante ou le prix de repli. Les descriptions et les dimensions restent codées dans le thème. Modifier un produit uniquement dans Shopify peut donc laisser une présentation incohérente.

## Décisions commerciales à conserver séparément

Le propriétaire vend en France sous le nom de travail Ondéa, collection Bulle. La livraison en France métropolitaine est présentée comme incluse. Confirmer les destinations, taxes, frais d’importation, stock et délais avant lancement. L’objectif est de passer par Shopify pour les paiements et Alibaba pour le fournisseur. Aucun automatisme de règlement, de stock, de transmission de commande ou de suivi n’est implémenté.

La dernière proposition de message client donnait les valeurs suivantes. Elles ne constituent pas une demande de remplacement des prix du site.

| Version | Offre unitaire | Dimensions en cm | Origine |
| --- | ---: | --- | --- |
| 3 places droit | 1 249 € | 240 × 108 × 76 | Données utilisateur du trois places |
| 4 places droit | 1 390 € | 252 × 114 × 72 | Dimensions attribuées au droit dans la conversation |
| 3 places incurvé | 1 349 € | Environ 240 × 128 × 76 | Estimation par comparaison uniquement |
| 4 places incurvé | 1 490 € | Environ 252 × 134 × 72 | Estimation par comparaison uniquement |

Seul le trois places générique existe dans le code. Ni les quatre places ni les variantes de forme distinctes ne sont implémentés. La tolérance de 3 à 4 cm évoquée pour la compression n’est pas validée. Ne pas l’utiliser comme garantie. Le pouf long a été décrit avec des unités ambiguës. Ne pas convertir arbitrairement ses deux dernières mesures.

Référence visuelle du droit : canapé orange sur `020f.jpg`. Référence de l’incurvé : canapé bleu avec légère courbure, sans forme de croissant prononcée. Les 32 références textiles doivent être confirmées par modèle. Les prix de revient et simulations de rentabilité doivent rester en dehors du dépôt.

## Ce qui reste uniquement sur le Mac

- `outputs/Ondea-Comparatif.png` et `outputs/Ondea-Fiche-client.png` sont des propositions IA antérieures. La première exagérait la courbure. La seconde reprend les couleurs corrigées. Les prix des deux images sont dépassés. Le propriétaire a ensuite demandé un message texte.
- `outputs/Ondea-Canape-bleu-incurve.mp4` et `outputs/Ondea-Bleu-envoi.mp4` sont les versions recadrées du clip bleu, avec audio. Elles ne font pas partie des deux vidéos du site. Les dossiers Photos et Photos-2 et leurs deux ZIP contiennent huit images pour la messagerie. Transférer séparément ces éléments de référence si nécessaire.
- Dans work, les JPEG de contrôle, captures, planches et `cuts` sont intermédiaires. Le dossier `video_lib` contient imageio-ffmpeg 0.8.2, FFmpeg pour Mac ARM et des caches Python. Ils ne servent pas à construire le site. Utiliser une distribution native pour tout futur montage sur Windows.
- Les sources du projet et le PNG requis par les tests sont conservés. Aucun chemin Downloads ou historique de chat n’est nécessaire pour reconstruire le site. Ne pas compter sur Git pour sauvegarder les contenus ignorés.

## Vérifications et anomalies

Contrôles effectués sur une copie isolée sous macOS avec Python 3.9.6 et Node 24.24.0, sans rebâtir les originaux.

| Contrôle | Constat |
| --- | --- |
| Construction depuis les sources et assets | HTML et CSV identiques octet par octet. Mêmes 37 entrées du ZIP et contenus identiques. L’ordre et les dates du conteneur peuvent varier |
| Catalogue et ressources | 5 handles, 160 SKU distincts. Les 3 ZIP existants ont passé le contrôle d’intégrité |
| Ancien assemblage sur copie seulement | Gabarit et nuances.js identiques à cette date. Le patch reste destructif pour de futures modifications |
| `node work/final.cjs` | OK, test simulé du nuancier, aller-retour photo, RB-08, panier et quantités sur 5 modèles. Remplace le chargement image par un PNG local et simule le DOM |
| `node work/verify.cjs` | 160 OK, 32 rendus distincts par modèle. Lit shader.js, pas le bloc du gabarit. Ne valide ni fidélité textile ni affichage navigateur |
| `node work/unit.cjs` | Échec reproduit, Image is not defined. Ancien faux DOM incomplet depuis l’ajout du Canvas. Corriger le test ou le fusionner avec final.cjs |
| `work/test.cjs` | Test Playwright, Chrome installé attendu, version Playwright observée 1.62.1. Essai antérieur bloqué au lancement de Chrome. Parcours réel non confirmé. Chemin file:// construit manuellement, fragile sous Windows. Préférer un serveur HTTP local lors de la prochaine correction |

Aucun essai réel du thème importé, des paiements ou de la livraison. Aucun test sur PC Windows. Les deux scripts Canvas utilisent des dépendances natives externes. Le dépôt ne fournit ni package.json, ni verrou npm, ni CI.

## Priorités techniques proposées

1. Réparer les tests et faire un vrai contrôle à 390 et 1 366 px, puis sur téléphone. Vérifier le bouton fermer, les filtres, le sélecteur de modèle, le retour aux photos réelles, le panier après rechargement et les deux vidéos. `film2.mp4` est en HEVC, lecture incertaine selon le navigateur. `film1.mp4` est en H.264.
2. Fiabiliser la construction. Forcer UTF-8 en particulier sur Windows, ordonner les entrées et sélectionner les ressources du thème explicitement. Le script inclut actuellement tout `assets/`, y compris un éventuel fichier caché. Éliminer la duplication entre gabarit et fragments lors d’une tâche autorisée. Prévoir des tests des deux modes.
3. Confirmer la gamme et les références fournisseur avant d’ajouter des modèles. Les filtres utilisent `i < 3`, les cartes et Canvas dépendent de cinq emplacements fixes, le sixième est une texture. Le test suppose cinq modèles. Adapter aussi la FAQ, les coordonnées du nuancier si nécessaire, les SKU, les paniers indexés et le CSV. Un ajout dans p seul ne suffit pas.
4. Tester sur une boutique protégée avec commandes de test, sans déclenchement fournisseur. Vérifier arrondis, variantes manquantes, produits en brouillon, liens directs, stock, retour de paiement et persistance du panier. Le code local ne synchronise pas le panier Shopify et ne le vide pas après achat. Une valeur JSON invalide est interceptée, une structure valide mais obsolète peut casser le panier. Tester aussi le formulaire de mot de passe et les pages de politiques.
5. Avant lancement, vérifier les droits sur la marque et les médias, les politiques et coordonnées du vendeur, la fiscalité applicable et les conditions de retour. Confirmer séparément le traitement fournisseur. Consulter `outputs/Installation.txt` pour la procédure de test.

## Synchronisation GitHub

Pour reprendre depuis un autre ordinateur, après vérification du premier push, cloner le dépôt privé dans un nouveau dossier avec `git clone https://github.com/moyotAAA/bubule.git`. Ouvrir la racine dans Codex et suivre README.md. Vérifier la branche et le dernier commit avant de travailler. Ne pas réinitialiser Git. La synchronisation du code ne publie rien dans Shopify.

## Repère pour contrôler le premier clone

Lors de la préparation, Git a été testé uniquement dans une arborescence temporaire distincte. La sélection obtenue avec .gitignore contenait 38 fichiers, environ 39,7 Mio, dont 22 ressources du site, 11 fichiers sous work, le guide d’installation et les quatre fichiers racine. Une copie de cette seule sélection a reproduit le HTML, le CSV et les 37 entrées du thème à contenu identique. Ce test n’inclut ni transfert réseau ni exécution sous Windows.

Le contrôle par motifs n’a identifié aucun secret exploitable dans les sources examinées. Une alerte dans nuances.js correspondait à la donnée base64 du PNG, vérifiée octet par octet. La photo du nuancier montre des références du fournisseur. Les droits de diffusion et les informations visibles dans les médias restent à examiner avant partage. Le ZIP documentaire remis séparément est un instantané ignoré par Git. Les documents à maintenir sont ceux de la racine.
