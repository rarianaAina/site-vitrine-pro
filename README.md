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

## À remplir avant mise en ligne

Le numéro de téléphone et l'adresse de la page Facebook sont des repères à
remplacer. Ils apparaissent à quatre endroits :

- `261XXXXXXXXX` — deux liens WhatsApp (bouton du héros, bloc contact)
- `+261 XX XX XXX XX` — le numéro affiché
- `facebook.com/VOTRE-PAGE` — le lien vers la page

```bash
sed -i 's/261XXXXXXXXX/261340000000/g; s/+261 XX XX XXX XX/+261 34 00 000 00/' index.html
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
