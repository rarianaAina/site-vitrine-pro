"""Contrôles automatiques du site généré. Lancer depuis la racine du dépôt :

    python outils/verifier.py

Vérifie chaque page : titre et description de bonne longueur, un seul h1,
adresse canonique, versions française et anglaise liées entre elles, liens
internes et ancres qui existent, images avec dimensions et texte alternatif,
pas de tiret cadratin ni de « ... ». Sort avec le code 1 au premier écart.
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
IGNORES = {".git", "outils", "node_modules", ".vercel"}


class Lecteur(HTMLParser):
    def __init__(self):
        super().__init__()
        self.balises = []
        self.ids = set()
        self.texte = []
        self.titre = ""
        self._dans_titre = False
        self._ignorer = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.balises.append((tag, a))
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "title":
            self._dans_titre = True
        if tag in ("script", "style"):
            self._ignorer += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._dans_titre = False
        if tag in ("script", "style"):
            self._ignorer -= 1

    def handle_data(self, data):
        if self._dans_titre:
            self.titre += data
        if not self._ignorer:
            self.texte.append(data)


def lire(fichier):
    lecteur = Lecteur()
    lecteur.feed(fichier.read_text(encoding="utf-8"))
    return lecteur


def cible_de(href, depuis):
    """Fichier visé par un lien interne, ou None s'il n'existe pas."""
    chemin = href.split("#")[0].split("?")[0]
    if chemin == "":
        return depuis
    p = RACINE / chemin.lstrip("/")
    if chemin.endswith("/"):
        p = p / "index.html"
    return p if p.is_file() else None


def main():
    pages = sorted(
        f for f in RACINE.rglob("*.html") if not IGNORES.intersection(f.relative_to(RACINE).parts)
    )
    lectures = {f: lire(f) for f in pages}
    erreurs = []

    for f, l in lectures.items():
        nom = f.relative_to(RACINE).as_posix()
        attrs = lambda tag: [a for t, a in l.balises if t == tag]  # noqa: E731
        texte = " ".join(l.texte)

        if "—" in texte or "—" in l.titre:
            erreurs.append(f"{nom} : tiret cadratin dans le texte")
        if "..." in texte:
            erreurs.append(f"{nom} : « ... » au lieu de « … »")
        if re.search(r"Logiciels Pro", texte):
            erreurs.append(f"{nom} : ancien nom « Logiciels Pro »")

        for img in attrs("img"):
            for champ in ("width", "height", "alt"):
                if champ not in img:
                    erreurs.append(f"{nom} : image {img.get('src')} sans {champ}")

        for a in attrs("a"):
            href = a.get("href", "")
            if href.startswith("/") or href.startswith("#"):
                cible = cible_de(href, f)
                if cible is None:
                    erreurs.append(f"{nom} : lien cassé {href}")
                elif "#" in href:
                    ancre = href.split("#", 1)[1]
                    if ancre and ancre not in lire(cible).ids:
                        erreurs.append(f"{nom} : ancre absente {href}")

        for tag, champ in (("link", "href"), ("img", "src"), ("source", "srcset")):
            for a in attrs(tag):
                v = a.get(champ, "")
                if v.startswith("/") and not (RACINE / v.lstrip("/")).is_file() and tag != "link":
                    erreurs.append(f"{nom} : fichier absent {v}")
                if tag == "link" and a.get("rel") in ("stylesheet", "icon", "apple-touch-icon"):
                    if not (RACINE / v.lstrip("/")).is_file():
                        erreurs.append(f"{nom} : fichier absent {v}")

        if nom == "404.html":
            continue

        h1 = [t for t, _ in l.balises if t == "h1"]
        if len(h1) != 1:
            erreurs.append(f"{nom} : {len(h1)} titre(s) h1 au lieu de 1")
        if not 20 <= len(l.titre) <= 65:
            erreurs.append(f"{nom} : titre de {len(l.titre)} signes (20 à 65)")
        desc = [a.get("content", "") for a in attrs("meta") if a.get("name") == "description"]
        if not desc or not 70 <= len(desc[0]) <= 165:
            erreurs.append(f"{nom} : description de {len(desc[0]) if desc else 0} signes (70 à 165)")
        if not any(a.get("rel") == "canonical" for a in attrs("link")):
            erreurs.append(f"{nom} : adresse canonique absente")
        langues = {a.get("hreflang") for a in attrs("link") if a.get("rel") == "alternate"}
        if not {"fr", "en", "x-default"} <= langues:
            erreurs.append(f"{nom} : liens hreflang incomplets {sorted(x for x in langues if x)}")
        for a in attrs("link"):
            if a.get("rel") == "alternate" and a.get("href", "").startswith("https://ara-logiciels.com"):
                chemin = a["href"][len("https://ara-logiciels.com"):]
                if cible_de(chemin, f) is None:
                    erreurs.append(f"{nom} : version {a.get('hreflang')} introuvable {chemin}")

    for e in erreurs:
        print("ÉCART  " + e)
    print(f"{len(pages)} pages contrôlées, {len(erreurs)} écart(s).")
    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()
