# Site vitrine ARA

Site de présentation de nos logiciels, publié sur **https://ara-logiciels.com**,
en français (racine) et en anglais (`/en/`).

| Page                | Français               | Anglais                          |
| ------------------- | ---------------------- | -------------------------------- |
| Accueil             | `/`                    | `/en/`                           |
| Gestion financière  | `/gestion-financiere/` | `/en/financial-management/`      |
| MOBI STOCK          | `/mobi-stock/`         | `/en/mobi-stock/`                |
| APPLIVE             | `/applive/`            | `/en/applive/`                   |
| Bureo               | `/bureo/`              | `/en/bureo/`                     |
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
- `assets/style.css` : une seule feuille, mode clair et mode sombre suivant le
  réglage de l'appareil. Accent bleu `#2563eb` (`#4f86f7` en sombre).

## Coordonnées

- Téléphone et WhatsApp : +261 34 06 261 29
- Courriel : logicielsurmesures@gmail.com
- Antananarivo, Madagascar
