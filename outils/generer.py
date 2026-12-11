"""Construit les pages statiques du site ara-logiciels.com.

Les textes vivent dans contenu_fr.py et contenu_en.py ; ce script les place
dans le gabarit commun (en-tête, contact, pied de page) et écrit un fichier
index.html par page, plus sitemap.xml. Lancer depuis la racine du dépôt :

    python outils/generer.py

Les fichiers produits sont versionnés : Vercel les sert tels quels, sans
étape de construction.
"""

import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import contenu_en  # noqa: E402
import contenu_fr  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
DOMAINE = "https://ara-logiciels.com"
LANGUES = {"fr": contenu_fr, "en": contenu_en}

TELEPHONE_AFFICHE = "+261 34 06 261 29"
TELEPHONE_LIEN = "+261340626129"
WHATSAPP = "261340626129"
COURRIEL = "contact@ara-logiciels.com"


def echapper(texte):
    return html.escape(texte, quote=True)


def chemin_de(langue, page_id):
    return LANGUES[langue].PAGES[page_id]["chemin"]


def entete(langue, page_id):
    c = LANGUES[langue]
    autre = "en" if langue == "fr" else "fr"
    liens = []
    for cible, libelle in c.NAVIGATION:
        courant = ' aria-current="page"' if cible == page_id else ""
        href = cible if cible.startswith("#") else chemin_de(langue, cible)
        liens.append(f'<a href="{href}"{courant}>{echapper(libelle)}</a>')
    liens.append(
        f'<a class="langue" href="{chemin_de(autre, page_id)}" hreflang="{autre}" lang="{autre}">'
        f"{echapper(c.LIBELLE_AUTRE_LANGUE)}</a>"
    )
    return f"""<a class="evitement" href="#contenu">{echapper(c.EVITEMENT)}</a>
<header class="entete">
  <div class="conteneur">
    <a class="marque" href="{chemin_de(langue, 'accueil')}" aria-label="{echapper(c.ACCUEIL_ARIA)}">
      <picture>
        <source srcset="/assets/logo-ara-sombre.png" media="(prefers-color-scheme: dark)">
        <img src="/assets/logo-ara.png" width="126" height="40" alt="A.RA">
      </picture>
    </a>
    <nav class="navigation" aria-label="{echapper(c.NAV_ARIA)}">
      {chr(10).join('      ' + l for l in liens).strip()}
    </nav>
    <a class="bouton petit" href="#contact">{echapper(c.NAV_ACTION)}</a>
  </div>
</header>"""


def contact(langue):
    c = LANGUES[langue]
    return f"""<section id="contact" class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">{echapper(c.CONTACT_SURTITRE)}</span>
    <h2>{echapper(c.CONTACT_TITRE)}</h2>
    <p class="chapeau">{echapper(c.CONTACT_TEXTE)}</p>
    <address class="coordonnees">
      <div><span>{echapper(c.LIB_TELEPHONE)}</span><a href="tel:{TELEPHONE_LIEN}">{TELEPHONE_AFFICHE}</a></div>
      <div><span>WhatsApp</span><a href="https://wa.me/{WHATSAPP}">{TELEPHONE_AFFICHE}</a></div>
      <div><span>{echapper(c.LIB_COURRIEL)}</span><a href="mailto:{COURRIEL}">{COURRIEL}</a></div>
      <div><span>{echapper(c.LIB_ADRESSE)}</span><strong>Antananarivo, Madagascar</strong></div>
    </address>
  </div>
</section>"""


def pied(langue):
    c = LANGUES[langue]
    liens = " ".join(
        f'<a href="{chemin_de(langue, pid)}">{echapper(c.PAGES[pid]["court"])}</a>' for pid in c.PIED
    )
    return f"""<footer class="pied">
  <div class="conteneur">
    <span>© 2026 A.RA · {echapper(c.PIED_TEXTE)}</span>
    <nav aria-label="{echapper(c.PIED_ARIA)}">{liens}</nav>
  </div>
</footer>"""


def donnees_structurees(langue):
    c = LANGUES[langue]
    return json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "A.RA",
            "alternateName": "ARA Logiciels",
            "url": DOMAINE + "/",
            "logo": DOMAINE + "/assets/icone-512.png",
            "description": c.PAGES["accueil"]["description"],
            "email": COURRIEL,
            "telephone": TELEPHONE_LIEN,
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Antananarivo",
                "addressCountry": "MG",
            },
        },
        ensure_ascii=False,
    )


def page(langue, page_id):
    c = LANGUES[langue]
    p = c.PAGES[page_id]
    url = DOMAINE + p["chemin"]
    alternes = "\n".join(
        f'  <link rel="alternate" hreflang="{l}" href="{DOMAINE}{chemin_de(l, page_id)}">' for l in LANGUES
    )
    jsonld = (
        f'\n  <script type="application/ld+json">{donnees_structurees(langue)}</script>'
        if page_id == "accueil"
        else ""
    )
    return f"""<!doctype html>
<html lang="{langue}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{echapper(p["titre"])}</title>
  <meta name="description" content="{echapper(p["description"])}">
  <link rel="canonical" href="{url}">
{alternes}
  <link rel="alternate" hreflang="x-default" href="{DOMAINE}{chemin_de('fr', page_id)}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="A.RA">
  <meta property="og:title" content="{echapper(p["titre"])}">
  <meta property="og:description" content="{echapper(p["description"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{DOMAINE}/assets/icone-512.png">
  <meta property="og:locale" content="{'fr_FR' if langue == 'fr' else 'en_US'}">
  <meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#16191d" media="(prefers-color-scheme: dark)">
  <link rel="icon" href="/assets/icone-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="/assets/icone-180.png">
  <link rel="stylesheet" href="/assets/style.css">{jsonld}
</head>
<body>
{entete(langue, page_id)}
<main id="contenu">
{p["corps"].strip()}
{contact(langue)}
</main>
{pied(langue)}
</body>
</html>
"""


def page_404():
    """Page d'erreur bilingue, servie par Vercel pour toute adresse inconnue."""
    fr, en = contenu_fr, contenu_en
    return f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{echapper(fr.INTROUVABLE_TITRE)} · A.RA</title>
  <meta name="robots" content="noindex">
  <link rel="icon" href="/assets/icone-32.png" sizes="32x32" type="image/png">
  <link rel="stylesheet" href="/assets/style.css">
</head>
<body>
{entete('fr', 'accueil').replace(' aria-current="page"', '')}
<main id="contenu">
<section class="ouverture">
  <div class="conteneur">
    <h1>{echapper(fr.INTROUVABLE_TITRE)}</h1>
    <p class="chapeau">{echapper(fr.INTROUVABLE_TEXTE)}</p>
    <p class="chapeau" lang="en">{echapper(en.INTROUVABLE_TEXTE)}</p>
    <div class="actions">
      <a class="bouton" href="/">{echapper(fr.INTROUVABLE_BOUTON)}</a>
      <a class="bouton secondaire" href="/en/" lang="en">{echapper(en.INTROUVABLE_BOUTON)}</a>
    </div>
  </div>
</section>
{contact('fr')}
</main>
{pied('fr')}
</body>
</html>
"""


def sitemap():
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
              'xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for langue, c in LANGUES.items():
        for pid in c.PAGES:
            lignes.append("  <url>")
            lignes.append(f"    <loc>{DOMAINE}{chemin_de(langue, pid)}</loc>")
            for l in LANGUES:
                lignes.append(
                    f'    <xhtml:link rel="alternate" hreflang="{l}" href="{DOMAINE}{chemin_de(l, pid)}"/>'
                )
            lignes.append("  </url>")
    lignes.append("</urlset>")
    return "\n".join(lignes) + "\n"


def ecrire(chemin_relatif, contenu):
    cible = RACINE / chemin_relatif.lstrip("/")
    cible.parent.mkdir(parents=True, exist_ok=True)
    cible.write_text(contenu, encoding="utf-8", newline="\n")
    return cible


def main():
    if set(contenu_fr.PAGES) != set(contenu_en.PAGES):
        raise SystemExit("Les pages françaises et anglaises ne correspondent pas.")
    ecrits = []
    for langue, c in LANGUES.items():
        for pid, p in c.PAGES.items():
            ecrits.append(ecrire(p["chemin"] + "index.html", page(langue, pid)))
    ecrits.append(ecrire("/404.html", page_404()))
    ecrits.append(ecrire("/sitemap.xml", sitemap()))
    for f in ecrits:
        print(f.relative_to(RACINE).as_posix())


if __name__ == "__main__":
    main()
