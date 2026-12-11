# Site vitrine ARA

Site de présentation de nos logiciels, publié sur **https://ara-logiciels.com**,
en français (racine) et en anglais (`/en/`).

| Page                | Français               | Anglais                          |
| ------------------- | ---------------------- | -------------------------------- |
| Accueil             | `/`                    | `/en/`                           |
| Gestion financière  | `/gestion-financiere/` | `/en/financial-management/`      |
| Mobi Stock          | `/mobi-stock/`         | `/en/mobi-stock/`                |
| AppLive             | `/applive/`            | `/en/applive/`                   |
| Mes outils          | `/mes-outils/`         | `/en/mes-outils/`                |
| Odoo et sur mesure  | `/odoo-sur-mesure/`    | `/en/odoo-custom-development/`   |

## Modifier le site

Les pages HTML sont générées : ne pas les modifier à la main.

1. Changer le texte dans `outils/contenu_fr.py` et `outils/contenu_en.py`
   (les deux fichiers doivent garder les mêmes pages).
2. Régénérer : `python outils/generer.py` (écrit les `index.html`, `404.html`
   et `sitemap.xml`).
3. Contrôler : `python outils/verifier.py` (liens, ancres, images, titres,
   descriptions, balises hreflang). Il doit afficher 0 écart.
4. Pousser sur `main` : Vercel redéploie.

Coordonnées et domaine : constantes en tête de `outils/generer.py`.

## Aperçu en local

```bash
python -m http.server 8000
```

puis ouvrir http://127.0.0.1:8000/.

## Déploiement

Site statique, sans étape de construction. Sur Vercel : Framework Preset
« Other », Build Command et Install Command vides, Output Directory `.`.
`vercel.json` ajoute la barre oblique finale aux adresses, `robots.txt`
indique le plan du site.

## Identité visuelle

- `assets/logo-ara.png` et `assets/logo-ara-sombre.png` : logo 10b, version
  claire et version pour le mode sombre.
- `assets/icone-32.png`, `icone-180.png`, `icone-512.png` : icônes d'onglet et
  d'écran d'accueil.
- `assets/captures/` : captures des logiciels en WebP. Gestion financière et
  Odoo sont prises sur des données fictives (« Glacier Analakely », « Société
  Exemple SA ») ; aucun nom de client ne doit y apparaître.
- `assets/style.css` : une seule feuille, mode clair et mode sombre suivant le
  réglage de l'appareil. Menu flottant, boutons noirs arrondis, titres fins avec
  un mot en italique, liens bleus `#2563eb` (`#6b9cf8` en sombre).

## Coordonnées

- Téléphone et WhatsApp : +261 34 06 261 29
- Courriel : contact@ara-logiciels.com
- Antananarivo, Madagascar
