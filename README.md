# Site vitrine — Logiciels Pro & Sur Mesure

Page unique présentant nos logiciels de gestion : caisse, prise de rendez-vous,
gestion d'école et développement sur mesure.

## Déploiement

Site statique, sans étape de construction. Sur Vercel, importer le dépôt et
laisser les réglages par défaut :

| Réglage             | Valeur    |
| ------------------- | --------- |
| Framework Preset    | Other     |
| Build Command       | *(vide)*  |
| Output Directory    | `.`       |
| Install Command     | *(vide)*  |

Chaque poussée sur `main` redéploie.

## Aperçu en local

Aucune dépendance : ouvrir `index.html` dans un navigateur suffit. Pour servir
la page comme en production :

```bash
python3 -m http.server 8000
```

## Identité visuelle

`assets/logo.png` — logo d'entreprise, détouré depuis le fichier d'origine et
réduit à 360 px de haut. `assets/favicon.png` — le même, carré, 180 px, sert
d'icône d'onglet et d'icône d'écran d'accueil sur mobile.

La palette du site est relevée **du logo lui-même**, au pixel :

| Rôle                  | Valeur    | Emploi                                        |
| --------------------- | --------- | --------------------------------------------- |
| Marine                | `#071B49` | Bandeau, boutons, titres                      |
| Vert de marque        | `#70AB2E` | Pastilles, marques de liste, filets           |
| Vert lisible          | `#4B721E` | Partout où le vert porte du texte             |

Le vert du logo ne contraste qu'à 2,8 contre un fond blanc, là où il en faut
4,5 : il ne porte donc jamais de texte. Sa version foncée s'en charge.

La barre de navigation est **claire** et non marine : le logo est bleu sur
blanc, il disparaîtrait sur un bandeau de sa propre couleur.

## Coordonnées

- Téléphone et WhatsApp : **+261 34 06 261 29** (`261340626129` dans les liens)
- Courriel : **logicielsurmesures@gmail.com**
- Antananarivo, Madagascar

Le lien vers la page Facebook a été **retiré du bloc contact** en attendant son
adresse exacte. Un lien de recherche Facebook aurait envoyé un prospect vers
une page de résultats où figurent aussi des concurrents : mieux vaut deux
canaux sûrs que trois dont un incertain.

Pour le rétablir, récupérer l'adresse dans la barre du navigateur en ouvrant la
page sur ordinateur, puis rajouter dans `.coordonnees` :

```html
<div class="coordonnee">
  <span class="etiquette">Facebook</span>
  <a href="https://facebook.com/IDENTIFIANT">Notre page</a>
</div>
```

## Ce que la page ne dit pas, volontairement

Aucun témoignage, aucun logo de client, aucun chiffre de commerces équipés :
inventer des références se retourne contre nous au premier client qui en
demande une.

Les statuts des logiciels sont exacts. La caisse porte « Disponible » ; la prise
de rendez-vous et la gestion d'école portent « En développement » tant qu'il n'y
a rien à montrer. Un visiteur qui voit un chantier annoncé franchement croit
davantage ce qui est marqué disponible.

L'impression du ticket n'est pas mise en avant : le code existe, aucune
imprimante ne l'a encore éprouvé.
