"""Textes français du site. Chaque page : chemin, titre, description, nom court, corps HTML."""

EVITEMENT = "Aller au contenu"
ACCUEIL_ARIA = "A.RA, accueil"
NAV_ARIA = "Navigation principale"
LIBELLE_AUTRE_LANGUE = "English"
NAV_ACTION = "Demander une démo"
NAVIGATION = [
    ("odoo", "Odoo et sur mesure"),
]
LIB_LOGICIELS = "Logiciels"
LIB_MENU = "Menu"
LIB_TOUS = "Voir tous les logiciels"
# Menu « Logiciels » : un logiciel par ligne (page, description courte, état).
# À partir d'une dizaine, ajouter une famille par logiciel et regrouper le panneau.
LOGICIELS = [
    ("gestion-financiere", "Ventes, dépenses et bénéfice net du mois, sans connexion.", "Disponible"),
    ("mobi-stock", "Stock et caisse des boutiques de téléphones, suivi par IMEI.", "Sur démonstration"),
    ("applive", "Une boutique en ligne pour les articles montrés en live.", "Disponible"),
    ("mes-outils", "Tableau de bord de travail pour freelances et assistants.", "Gratuit"),
]

CONTACT_SURTITRE = "Contact"
CONTACT_TITRE = "Parlons de votre activité."
CONTACT_TEXTE = (
    "Dites-nous ce que vous utilisez aujourd’hui : un cahier, un tableur ou un autre logiciel. "
    "Nous vous montrons le logiciel avec vos propres articles, gratuitement et sans engagement."
)
LIB_TELEPHONE = "Téléphone"
LIB_COURRIEL = "Courriel"
LIB_ADRESSE = "Adresse"

PIED_TEXTE = "Développement logiciel et conseil, Antananarivo"
PIED_ARIA = "Nos logiciels"
PIED = ["gestion-financiere", "mobi-stock", "applive", "mes-outils", "odoo"]

INTROUVABLE_TITRE = "Page introuvable"
INTROUVABLE_TEXTE = "Cette adresse ne mène à aucune page du site. Le lien est peut-être ancien."
INTROUVABLE_BOUTON = "Revenir à l’accueil"

PAGES = {}

PAGES["accueil"] = {
    "chemin": "/",
    "court": "Accueil",
    "titre": "A.RA · Logiciels de gestion conçus à Madagascar",
    "description": (
        "Caisse, stock, facturation et vente en ligne pour les commerces et les PME de Madagascar. "
        "Logiciels qui fonctionnent sans connexion, essai gratuit."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre">Éditeur de logiciels · Antananarivo</span>
      <h1>Des logiciels de gestion pensés pour <em>Madagascar</em>.</h1>
      <p class="chapeau">Caisse, stock, factures, vente en ligne. Nos logiciels de bureau continuent de
      fonctionner quand le réseau ou le courant coupe, et vos données restent sur vos ordinateurs.</p>
      <ul class="coches">
        <li><strong>Conçus à Antananarivo.</strong> Développés et suivis sur place.</li>
        <li><strong>Essai gratuit.</strong> Vous testez avant tout achat.</li>
        <li><strong>Montants en ariary.</strong> Sans décimale inventée.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="#contact">Demander une démonstration</a>
        <a class="bouton secondaire" href="#logiciels">Voir les logiciels</a>
      </div>
    </div>
    <figure class="visuel">
      <img src="/assets/captures/gestion-financiere-benefice.webp" width="1424" height="725" fetchpriority="high"
           alt="Écran Bénéfice de Gestion financière : bénéfice net du mois, ventes hors taxes, dépenses et amortissement en ariary">
    </figure>
  </div>
</section>

<section id="logiciels" class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Nos logiciels</span>
    <h2>Un logiciel par métier, pas un outil à tout faire.</h2>
    <div class="grille">
      <article class="carte">
        <span class="etat disponible">Disponible</span>
        <h3>Gestion financière</h3>
        <p>Ventes, dépenses, bénéfice net du mois et vendeurs ambulants, sur un ordinateur Windows, même sans connexion.</p>
        <a class="lien" href="/gestion-financiere/">Découvrir Gestion financière</a>
      </article>
      <article class="carte">
        <span class="etat">Sur démonstration</span>
        <h3>Mobi Stock</h3>
        <p>Pour les boutiques de téléphones et d’informatique : chaque appareil suivi par son IMEI, de l’achat à la vente.</p>
        <a class="lien" href="/mobi-stock/">Découvrir Mobi Stock</a>
      </article>
      <article class="carte">
        <span class="etat disponible">Disponible</span>
        <h3>AppLive</h3>
        <p>Votre boutique en ligne pour les articles montrés en live. Le client réserve, paie par Mobile Money, vous livrez.</p>
        <a class="lien" href="/applive/">Découvrir AppLive</a>
      </article>
      <article class="carte">
        <span class="etat disponible">Gratuit</span>
        <h3>Mes outils</h3>
        <p>Un tableau de bord de travail pour freelances et assistants : tâches, contacts, factures, dépenses et mails, sur Windows et Linux.</p>
        <a class="lien" href="/mes-outils/">Découvrir Mes outils</a>
      </article>
      <article class="carte">
        <span class="etat">Sur devis</span>
        <h3>Odoo et sur mesure</h3>
        <p>Modules Odoo 19 : paie malgache, Mobile Money en caisse, budget, tableaux de bord et portails. Et des logiciels développés pour vous.</p>
        <a class="lien" href="/odoo-sur-mesure/">Découvrir nos services</a>
      </article>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Nos principes</span>
    <h2>Ce que vous pouvez attendre de nos logiciels.</h2>
    <ul class="fonctions">
      <li><strong>Le travail continue sans réseau</strong><span>Gestion financière, Mobi Stock et Mes outils enregistrent tout sur votre ordinateur. Une coupure ne bloque ni une vente ni une facture.</span></li>
      <li><strong>Vos données restent chez vous</strong><span>Elles vivent sur vos postes, pas sur un serveur à l’étranger. Vous les sauvegardez et les exportez vous-même.</span></li>
      <li><strong>Vous essayez avant de payer</strong><span>30 jours d’essai complet pour Gestion financière, Mobi Stock et AppLive. Mes outils est gratuit.</span></li>
      <li><strong>Un ordinateur ordinaire suffit</strong><span>Pas de terminal propriétaire ni d’abonnement matériel. Vos logiciels tournent sur le PC que vous avez déjà.</span></li>
    </ul>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Déroulement</span>
    <h2>De la démonstration à la mise en service.</h2>
    <ol class="etapes">
      <li><strong>Démonstration</strong><span>Sur place ou en visio, gratuite. Vous manipulez le logiciel avec vos propres articles et vos prix.</span></li>
      <li><strong>Reprise des données</strong><span>Nous reprenons votre catalogue et vos clients depuis un tableur ou votre ancien logiciel.</span></li>
      <li><strong>Installation et formation</strong><span>Nous installons le logiciel sur vos postes et formons vos équipes à leur poste de travail.</span></li>
      <li><strong>Accompagnement</strong><span>Assistance par téléphone et WhatsApp, et mises à jour installées depuis le logiciel.</span></li>
    </ol>
  </div>
</section>
""",
}

PAGES["gestion-financiere"] = {
    "chemin": "/gestion-financiere/",
    "court": "Gestion financière",
    "titre": "Gestion financière · Ventes, dépenses et bénéfice",
    "description": (
        "Logiciel Windows pour suivre ventes, dépenses, amortissements et bénéfice net du mois, "
        "même sans connexion. Vendeurs ambulants, factures NIF et STAT."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre">Gestion financière · Windows</span>
      <h1>Votre bénéfice net du mois, calculé <em>sur votre ordinateur</em>.</h1>
      <p class="chapeau">Gestion financière enregistre vos ventes, vos dépenses et l’usure de votre matériel,
      puis vous donne le bénéfice réel de chaque mois. Le logiciel fonctionne sans connexion.</p>
      <ul class="coches">
        <li><strong>Bénéfice net.</strong> Calculé chaque mois, dépenses et amortissements compris.</li>
        <li><strong>Sans connexion.</strong> Une coupure ne bloque aucune vente.</li>
        <li><strong>30 jours d’essai.</strong> Toutes les fonctions, sans engagement.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="#contact">Demander une démonstration</a>
      </div>
    </div>
    <figure class="visuel">
      <img src="/assets/captures/gestion-financiere-benefice.webp" width="1424" height="725" fetchpriority="high"
           alt="Écran Bénéfice de Gestion financière : bénéfice net du mois, ventes hors taxes, dépenses et amortissement en ariary">
    </figure>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Fonctions</span>
    <h2>Ce que fait Gestion financière.</h2>
    <ul class="fonctions">
      <li><strong>Vente et encaissement</strong><span>Espèces, carte, paiement mobile, bon d’achat ou ardoise, en un ou plusieurs paiements.</span></li>
      <li><strong>Bénéfice net du mois</strong><span>Ventes moins coût des articles, pertes, dépenses et amortissements, mois par mois.</span></li>
      <li><strong>Dépenses et amortissements</strong><span>Loyer, salaires, matières premières, et la part du mois de chaque machine achetée.</span></li>
      <li><strong>Vendeurs ambulants</strong><span>Sortie du matin, retour du soir, versements, dettes et prix spéciaux par vendeur.</span></li>
      <li><strong>Analyses</strong><span>Ventes comparées à l’année précédente, par article et par vendeur.</span></li>
      <li><strong>Factures et devis</strong><span>Factures A4 numérotées sans trou, avec votre NIF et votre STAT.</span></li>
      <li><strong>Clôture de caisse</strong><span>Comptage billet par billet en fin de journée, et export comptable au format CSV.</span></li>
      <li><strong>Plusieurs sociétés</strong><span>Jusqu’à 5 sociétés sur le même ordinateur, chacune avec ses propres comptes.</span></li>
    </ul>
    <div class="captures">
      <figure>
        <img src="/assets/captures/gestion-financiere-analyses.webp" width="1424" height="775" loading="lazy"
             alt="Écran Analyses de Gestion financière : ventes de l’année mois par mois, comparées à l’année précédente">
        <figcaption>Les ventes de l’année comparées à l’année précédente, mois par mois.</figcaption>
      </figure>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Fiche technique</span>
    <h2>Installation et licence.</h2>
    <table class="fiche">
      <tr><th scope="row">Système</th><td>Windows 10 et 11</td></tr>
      <tr><th scope="row">Connexion</th><td>Aucune pour travailler. Un serveur reste possible pour regrouper plusieurs postes.</td></tr>
      <tr><th scope="row">Pour qui</th><td>Commerces, restaurants, quincailleries, et producteurs qui vendent par des vendeurs ambulants</td></tr>
      <tr><th scope="row">Essai</th><td>30 jours, toutes fonctions ouvertes</td></tr>
      <tr><th scope="row">Licence</th><td>Clé d’activation liée à votre société, vérifiée sans connexion</td></tr>
      <tr><th scope="row">Mises à jour</th><td>Installées depuis les réglages du logiciel</td></tr>
    </table>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Questions</span>
    <h2>Avant de vous décider.</h2>
    <div class="questions">
      <details><summary>Le logiciel fonctionne-t-il vraiment sans internet ?</summary>
        <p>Oui. Vente, stock, dépenses et bénéfice se calculent sur votre ordinateur. Internet sert seulement aux mises à jour et, si vous le souhaitez, à regrouper plusieurs postes.</p></details>
      <details><summary>Que se passe-t-il à la fin de l’essai ?</summary>
        <p>Vous recevez une clé d’activation pour votre société. Vous la collez dans le logiciel et vous gardez toutes vos données saisies pendant l’essai.</p></details>
      <details><summary>Mon comptable peut-il récupérer les chiffres ?</summary>
        <p>Oui. L’export comptable produit un fichier CSV que votre comptable ouvre dans son tableur.</p></details>
    </div>
  </div>
</section>
""",
}

PAGES["mobi-stock"] = {
    "chemin": "/mobi-stock/",
    "court": "Mobi Stock",
    "titre": "Mobi Stock · Gestion de boutique de téléphones",
    "description": (
        "Logiciel de stock et de caisse pour boutiques de téléphones et d’informatique : suivi par IMEI, "
        "achats avec frais de douane, plusieurs boutiques, sans connexion."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur">
    <div class="ouverture-texte">
      <span class="surtitre">Mobi Stock · Windows et Linux</span>
      <h1>Chaque téléphone suivi par son IMEI, <em>de l’arrivage à la vente</em>.</h1>
      <p class="chapeau">Mobi Stock gère le stock et la caisse des boutiques de smartphones, d’accessoires et de
      matériel informatique. Vous savez où se trouve chaque appareil et combien il vous a coûté.</p>
      <ul class="coches">
        <li><strong>Stock et caisse.</strong> Dans un seul logiciel.</li>
        <li><strong>Plusieurs boutiques.</strong> Jusqu’à trois boutiques reliées en réseau.</li>
        <li><strong>30 jours d’essai.</strong> Sur votre propre stock.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="#contact">Demander une démonstration</a>
      </div>
    </div>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Fonctions</span>
    <h2>Ce que fait Mobi Stock.</h2>
    <ul class="fonctions">
      <li><strong>Suivi par IMEI</strong><span>IMEI contrôlé et unique, ou numéro de série pour le matériel informatique.</span></li>
      <li><strong>Caisse</strong><span>Lecture des codes, paiements mixtes et ticket imprimé.</span></li>
      <li><strong>Après-vente</strong><span>Factures, remboursements et échanges, avec leur trace.</span></li>
      <li><strong>Achats et coût réel</strong><span>Frais de transport et de douane répartis sur le coût de chaque article reçu.</span></li>
      <li><strong>Stock</strong><span>Inventaire, mouvements, arrivages et alerte quand un article manque.</span></li>
      <li><strong>Plusieurs boutiques</strong><span>Transferts d’articles et synchronisation entre vos boutiques.</span></li>
      <li><strong>Import Excel</strong><span>Reprise de votre catalogue avec aperçu avant import et annulation possible.</span></li>
      <li><strong>Contrôle</strong><span>Rapports, évolution des prix, droits par utilisateur et journal des actions.</span></li>
    </ul>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Formules</span>
    <h2>Trois formules selon la taille de votre commerce.</h2>
    <table class="fiche">
      <tr><th scope="row">Boutique seule</th><td>Vente, après-vente, clients et import Excel. 1 poste, 1 boutique, 3 comptes.</td></tr>
      <tr><th scope="row">Standard</th><td>Tout Boutique seule, plus achats et rapports. 2 postes, 1 boutique, 6 comptes.</td></tr>
      <tr><th scope="row">Réseau de boutiques</th><td>Toutes les fonctions, dont transferts et synchronisation. 6 postes, 3 boutiques, 20 comptes.</td></tr>
      <tr><th scope="row">Essai</th><td>30 jours, toutes fonctions ouvertes</td></tr>
      <tr><th scope="row">Connexion</th><td>Aucune pour vendre. Internet sert seulement à synchroniser plusieurs boutiques.</td></tr>
    </table>
  </div>
</section>
""",
}

PAGES["applive"] = {
    "chemin": "/applive/",
    "court": "AppLive",
    "titre": "AppLive · Boutique en ligne pour vendeurs en live",
    "description": (
        "Mettez en ligne les articles montrés en live. Réservation de 15 minutes, paiement Mobile Money "
        "ou à la livraison, confirmation par WhatsApp. Essai 30 jours."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre">AppLive · Application web</span>
      <h1>Vous l’avez raté en live ? <em>Il vous attend ici.</em></h1>
      <p class="chapeau">AppLive donne à votre live Facebook, TikTok ou Instagram une boutique en ligne. Vos clients
      réservent une pièce, la paient par Mobile Money ou à la livraison, et vous confirment par WhatsApp.</p>
      <ul class="coches">
        <li><strong>Réservation de 15 minutes.</strong> La pièce est bloquée pour un seul client.</li>
        <li><strong>Mobile Money.</strong> MVola, Orange Money et Airtel Money.</li>
        <li><strong>Français et malgache.</strong> Votre client choisit sa langue.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="https://applive-go.vercel.app/demo">Voir la boutique de démonstration</a>
        <a class="bouton secondaire" href="#contact">Ouvrir ma boutique</a>
      </div>
    </div>
    <figure class="visuel telephone">
      <img src="/assets/applive-accueil.jpg" width="360" height="640" fetchpriority="high"
           alt="Accueil d’une boutique AppLive sur téléphone : articles avec leur prix en ariary, choix de la langue FR ou MG">
    </figure>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Fonctions</span>
    <h2>Ce que fait AppLive.</h2>
    <ul class="fonctions">
      <li><strong>Catalogue</strong><span>Recherche, filtres, fiche produit avec plusieurs photos. Le client remplit son panier sans compte.</span></li>
      <li><strong>Réservation de 15 minutes</strong><span>La pièce est bloquée pour un seul client, puis remise en vente si personne ne paie.</span></li>
      <li><strong>Paiement</strong><span>MVola, Orange Money ou Airtel Money avec votre numéro marchand, ou paiement à la livraison.</span></li>
      <li><strong>Confirmation</strong><span>Message prérempli vers votre WhatsApp ou votre Messenger.</span></li>
      <li><strong>Administration</strong><span>Ajout de produits et de photos, réservations, liste des colis à livrer regroupés par client.</span></li>
      <li><strong>Français et malgache</strong><span>Votre client choisit sa langue d’un geste.</span></li>
    </ul>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Fiche technique</span>
    <h2>Installation et licence.</h2>
    <table class="fiche">
      <tr><th scope="row">Support</th><td>Site web installable sur l’écran d’accueil du téléphone, sans passer par un magasin d’applications</td></tr>
      <tr><th scope="row">Connexion</th><td>Nécessaire : vos clients achètent en ligne</td></tr>
      <tr><th scope="row">Adresse</th><td>Chaque boutique a sa propre adresse</td></tr>
      <tr><th scope="row">Essai</th><td>30 jours</td></tr>
      <tr><th scope="row">Licence</th><td>Formule unique, tout compris, à la durée choisie</td></tr>
    </table>
  </div>
</section>
""",
}

PAGES["mes-outils"] = {
    "chemin": "/mes-outils/",
    "court": "Mes outils",
    "titre": "Mes outils · Tableau de bord gratuit pour Windows et Linux",
    "description": (
        "Tableau de bord de travail gratuit pour freelances et assistants : tâches, contacts, devis et "
        "factures, dépenses, mails et agenda, sur votre PC."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre">Mes outils · Windows et Linux</span>
      <h1>Votre journée de travail, <em>ouverte d’un clic</em>.</h1>
      <p class="chapeau">Une petite bulle flotte sur votre écran. Un clic ouvre vos tâches, vos contacts,
      vos devis et factures, vos dépenses, vos mails et votre agenda. Au premier lancement, vous choisissez
      votre métier et gardez les applications qui vous servent.</p>
      <ul class="coches">
        <li><strong>Gratuit.</strong> Code source ouvert, licence MIT.</li>
        <li><strong>Aucun compte.</strong> Vos données restent sur votre ordinateur.</li>
        <li><strong>Deux langues.</strong> Français et anglais, thème clair ou sombre.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="https://github.com/rarianaAina/mes-outils/releases/latest/download/Mes-outils-Setup.exe">Télécharger pour Windows</a>
        <a class="bouton secondaire" href="https://github.com/rarianaAina/mes-outils/releases/latest/download/Mes-outils-x86_64.AppImage">Télécharger pour Linux</a>
      </div>
    </div>
    <figure class="visuel">
      <img src="/assets/captures/mes-outils-accueil-fr.webp" width="1280" height="800" fetchpriority="high"
           alt="Accueil de Mes outils : rendez-vous du jour, notes épinglées, mails, tâches, factures à encaisser et dépenses du mois">
    </figure>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Fonctions</span>
    <h2>Ce que fait Mes outils.</h2>
    <ul class="fonctions">
      <li><strong>Tâches et agenda</strong><span>Échéances, priorités, sous-étapes et rappels affichés par la bulle.</span></li>
      <li><strong>Contacts</strong><span>Personnes et entreprises, historique des échanges, relances, import et export CSV.</span></li>
      <li><strong>Devis et factures</strong><span>Numérotation automatique, TVA multi-taux, remises, avoirs, paiements partiels et PDF, au centime près.</span></li>
      <li><strong>Dépenses et temps</strong><span>Budget du mois, notes de frais, chrono par client et export pour la facturation.</span></li>
      <li><strong>Mails</strong><span>Gmail, Yahoo, OVH ou tout serveur IMAP, avec des modèles de réponse.</span></li>
      <li><strong>Documents et échéances</strong><span>Contrats rangés par client, rappel avant expiration et avant la date de résiliation.</span></li>
      <li><strong>Mots de passe</strong><span>Coffre chiffré sur votre ordinateur, ouvert par un mot de passe maître.</span></li>
      <li><strong>Outils de développeur</strong><span>Projets, GitHub, ports, Docker, testeur d’API et SSH.</span></li>
    </ul>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Fiche technique</span>
    <h2>Installation et licence.</h2>
    <table class="fiche">
      <tr><th scope="row">Système</th><td>Windows 10 et 11, ou Linux (AppImage), sans droits administrateur</td></tr>
      <tr><th scope="row">Connexion</th><td>Aucune, sauf pour vos mails. Pas de compte à créer.</td></tr>
      <tr><th scope="row">Langues</th><td>Français et anglais, thème clair ou sombre</td></tr>
      <tr><th scope="row">Prix</th><td>Gratuit, code source ouvert (licence MIT)</td></tr>
      <tr><th scope="row">Guide</th><td><a href="https://github.com/rarianaAina/mes-outils/blob/main/docs/GUIDE.md">Guide d’utilisation illustré</a></td></tr>
    </table>
    <div class="questions">
      <details><summary>Windows affiche « Windows a protégé votre ordinateur ». Que faire ?</summary>
        <p>L’installateur ne porte pas encore de certificat de signature. Cliquez sur « Informations complémentaires », puis sur « Exécuter quand même ».</p></details>
    </div>
  </div>
</section>
""",
}

PAGES["odoo"] = {
    "chemin": "/odoo-sur-mesure/",
    "court": "Odoo et sur mesure",
    "titre": "Modules Odoo pour Madagascar et développement sur mesure",
    "description": (
        "Modules Odoo 19 : paie malgache IRSA, CNaPS et OSTIE, Mobile Money en caisse et rapprochement "
        "des relevés. Développement de logiciels sur mesure."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre">Odoo 19 · Développement sur mesure</span>
      <h1>Odoo adapté aux règles malgaches, et des logiciels <em>faits pour vous</em>.</h1>
      <p class="chapeau">Nous développons des modules pour Odoo 19 et des logiciels sur mesure quand aucun
      produit standard ne correspond à votre façon de travailler.</p>
      <ul class="coches">
        <li><strong>Paie malgache.</strong> IRSA, CNaPS et OSTIE calculés par Odoo.</li>
        <li><strong>Mobile Money.</strong> En caisse, puis rapproché des relevés.</li>
        <li><strong>Sur mesure.</strong> Un devis après l’étude de votre besoin.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="#contact">Décrire votre besoin</a>
      </div>
    </div>
    <figure class="visuel">
      <img src="/assets/captures/odoo-tableau-de-bord-fr.webp" width="1440" height="900" fetchpriority="high"
           alt="Tableau de bord de direction dans Odoo : chiffre d’affaires, marge brute, taux de marge par produit et produit vendu sous son coût">
    </figure>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Modules Odoo 19</span>
    <h2>Trois modules pour les entreprises malgaches.</h2>
    <div class="grille">
      <article class="carte">
        <h3>Paie Madagascar</h3>
        <p>Barème IRSA 2026, CNaPS, OSTIE ou SMIE et FMFP, avec des taux datés que vous mettez à jour.
        Bulletins avec NIF et STAT, déclarations exportées en Excel. Pour Odoo 19 Enterprise.</p>
      </article>
      <article class="carte">
        <h3>Référence Mobile Money en caisse</h3>
        <p>Le caissier saisit le numéro de transaction et le téléphone du payeur. Odoo refuse une référence
        absente ou déjà utilisée, et l’imprime sur le ticket.</p>
      </article>
      <article class="carte">
        <h3>Rapprochement Mobile Money</h3>
        <p>Importez le relevé de l’opérateur en CSV ou Excel. Le module signale les écarts de montant, les
        faux SMS et les paiements oubliés en caisse.</p>
      </article>
    </div>
    <div class="captures trois">
      <figure>
        <a href="/assets/captures/odoo-paie-fr.webp"><img src="/assets/captures/odoo-paie-fr.webp" width="1440" height="900" loading="lazy"
             alt="Bulletin de paie Odoo d’un salarié malgache : salaire brut, CNaPS, OSTIE, IRSA avec réduction pour personnes à charge, salaire net et charges patronales"></a>
        <figcaption>Paie Madagascar : IRSA, CNaPS et OSTIE sur le bulletin.</figcaption>
      </figure>
      <figure>
        <a href="/assets/captures/odoo-mobile-money-fr.webp"><img src="/assets/captures/odoo-mobile-money-fr.webp" width="1440" height="900" loading="lazy"
             alt="Caisse Odoo : paiement MVola avec saisie du numéro de transaction et du numéro du payeur"></a>
        <figcaption>Référence Mobile Money : transaction et payeur saisis en caisse.</figcaption>
      </figure>
      <figure>
        <a href="/assets/captures/odoo-rapprochement-fr.webp"><img src="/assets/captures/odoo-rapprochement-fr.webp" width="1440" height="780" loading="lazy"
             alt="Relevé MVola rapproché dans Odoo : paiements confirmés, écart de montant, paiement absent de la caisse"></a>
        <figcaption>Rapprochement : le relevé de l’opérateur face aux ventes de la caisse.</figcaption>
      </figure>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Réalisations</span>
    <h2>Des modules Odoo 19 développés pour nos clients.</h2>
    <p class="chapeau">Un groupe agro-industriel et une société de transport à Madagascar travaillent chaque jour avec ces modules.</p>
    <div class="grille">
      <article class="carte">
        <h3>Budget annuel consolidé</h3>
        <p>Votre classeur de budget repris dans Odoo : ventes, achats, trésorerie et budget comparé au réalisé, avec les mêmes formules et les mêmes graphiques.</p>
      </article>
      <article class="carte">
        <h3>Tableaux de bord de direction</h3>
        <p>Sept écrans : marge par produit, résultat du mois, stock et marchandises en transit, trésorerie, clients, budget contre réalisé et qualité des données.</p>
      </article>
      <article class="carte">
        <h3>Compte de résultat budgétaire</h3>
        <p>Le compte de résultat du budget affiché dans les rapports d’Odoo, avec les mêmes chiffres partout.</p>
      </article>
      <article class="carte">
        <h3>Contrôle interne comptable</h3>
        <p>74 contrôles du quotidien à la clôture annuelle, avec responsable, preuve attendue, constats et rapport chaque semaine.</p>
      </article>
      <article class="carte">
        <h3>Écarts d’inventaire</h3>
        <p>Le comptage physique comparé au stock d’Odoo à la date du comptage, avec les pistes qui expliquent chaque écart.</p>
      </article>
      <article class="carte">
        <h3>Portail ressources humaines</h3>
        <p>Pointages en lecture seule et préparation de la paie du mois depuis un simple compte portail.</p>
      </article>
      <article class="carte">
        <h3>Portail logistique</h3>
        <p>Le magasinier saisit réceptions, livraisons, voyages de camions et transferts depuis le portail, avec photos et bons.</p>
      </article>
      <article class="carte">
        <h3>Traçabilité d’un marché public</h3>
        <p>Lots, numéro de série et code QR par sac, livraisons par point de distribution et page publique de traçabilité.</p>
      </article>
      <article class="carte">
        <h3>Parc automobile</h3>
        <p>Documents des véhicules avec alerte avant échéance, garage, entretiens, pneus, missions et contrôles physiques.</p>
      </article>
    </div>
    <div class="captures">
      <figure>
        <a href="/assets/captures/odoo-controle-interne-fr.webp"><img src="/assets/captures/odoo-controle-interne-fr.webp" width="1440" height="872" loading="lazy"
             alt="Tableau de bord du contrôle interne : situation par module, avancement des 74 contrôles du mois et anomalies"></a>
        <figcaption>Contrôle interne comptable : 74 contrôles suivis mois par mois.</figcaption>
      </figure>
      <figure>
        <a href="/assets/captures/odoo-budget-fr.webp"><img src="/assets/captures/odoo-budget-fr.webp" width="1440" height="900" loading="lazy"
             alt="Budget annuel consolidé dans Odoo : compte de résultat prévisionnel par trimestre, chiffre d’affaires, achats et marges par famille"></a>
        <figcaption>Budget annuel consolidé : compte de résultat prévisionnel par trimestre.</figcaption>
      </figure>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Sur mesure</span>
    <h2>Quand votre organisation ne rentre pas dans un logiciel standard.</h2>
    <ol class="etapes">
      <li><strong>Cadrage</strong><span>Nous étudions votre façon de travailler et chiffrons le projet avant tout engagement.</span></li>
      <li><strong>Livraisons par étapes</strong><span>Vous testez chaque partie et la validez avant la suivante.</span></li>
      <li><strong>Reprise des données</strong><span>Vos tableurs et votre ancien logiciel alimentent le nouvel outil.</span></li>
      <li><strong>Suivi</strong><span>Corrections et évolutions après la mise en service.</span></li>
    </ol>
  </div>
</section>
""",
}
