"""Textes anglais du site : mêmes pages et même ordre que contenu_fr.py."""

EVITEMENT = "Skip to content"
ACCUEIL_ARIA = "A.RA, home"
NAV_ARIA = "Main navigation"
LIBELLE_AUTRE_LANGUE = "Français"
NAV_ACTION = "Book a Demo"
NAVIGATION = [
    ("odoo", "Odoo & Custom"),
]
LIB_LOGICIELS = "Software"
LIB_MENU = "Menu"
LIB_TOUS = "See all software"
# "Software" menu: one program per line (page, short description, status).
LOGICIELS = [
    ("gestion-financiere", "Sales, expenses and monthly net profit, offline.", "Available"),
    ("mobi-stock", "Stock and till for phone shops, tracked by IMEI.", "Demo on request"),
    ("applive", "An online shop for the items you show in live videos.", "Available"),
    ("mes-outils", "A work dashboard for freelancers and assistants.", "Free"),
]

CONTACT_SURTITRE = "Contact"
CONTACT_TITRE = "Tell us about your business."
CONTACT_TEXTE = (
    "Tell us what you use today: a notebook, a spreadsheet or another program. "
    "We show you the software with your own products, free of charge and with no commitment."
)
LIB_TELEPHONE = "Phone"
LIB_COURRIEL = "Email"
LIB_ADRESSE = "Address"

PIED_TEXTE = "Software development and consulting, Antananarivo"
PIED_ARIA = "Our software"
PIED = ["gestion-financiere", "mobi-stock", "applive", "mes-outils", "odoo"]

INTROUVABLE_TITRE = "Page not found"
INTROUVABLE_TEXTE = "This address does not lead to any page of the site. The link may be out of date."
INTROUVABLE_BOUTON = "Go to the English home page"

PAGES = {}

PAGES["accueil"] = {
    "chemin": "/en/",
    "court": "Home",
    "titre": "A.RA · Business Software Built in Madagascar",
    "description": (
        "Point of sale, stock, invoicing and online selling for shops and small businesses in Madagascar. "
        "Software that keeps working offline, free trial."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre">Software publisher · Antananarivo</span>
      <h1>Business software designed for <em>Madagascar</em>.</h1>
      <p class="chapeau">Point of sale, stock, invoices, online selling. Our desktop software keeps working
      when the network or the power goes down, and your data stays on your computers.</p>
      <ul class="coches">
        <li><strong>Built in Antananarivo.</strong> Developed and supported locally.</li>
        <li><strong>Free trial.</strong> You test before you buy.</li>
        <li><strong>Amounts in ariary.</strong> With no made-up decimals.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="#contact">Request a Demo</a>
        <a class="bouton secondaire" href="#logiciels">See Our Software</a>
      </div>
    </div>
    <figure class="visuel">
      <img src="/assets/captures/gestion-financiere-benefice.webp" width="1424" height="725" fetchpriority="high"
           alt="Gestion financière profit screen: monthly net profit, sales excluding tax, expenses and depreciation in ariary">
    </figure>
  </div>
</section>

<section id="logiciels" class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Our software</span>
    <h2>One program per trade, not a tool that does everything.</h2>
    <div class="grille">
      <article class="carte">
        <span class="etat disponible">Available</span>
        <h3 translate="no">Gestion financière</h3>
        <p>Sales, expenses, monthly net profit and street vendors, on a Windows computer, even offline.</p>
        <a class="lien" href="/en/financial-management/">Discover Gestion financière</a>
      </article>
      <article class="carte">
        <span class="etat">Demo on request</span>
        <h3 translate="no">Mobi Stock</h3>
        <p>For phone and computer shops: every device tracked by its IMEI, from purchase to sale.</p>
        <a class="lien" href="/en/mobi-stock/">Discover Mobi Stock</a>
      </article>
      <article class="carte">
        <span class="etat disponible">Available</span>
        <h3 translate="no">AppLive</h3>
        <p>Your online shop for the items you show in live videos. Customers reserve, pay by Mobile Money, you deliver.</p>
        <a class="lien" href="/en/applive/">Discover AppLive</a>
      </article>
      <article class="carte">
        <span class="etat disponible">Free</span>
        <h3 translate="no">Mes outils</h3>
        <p>A work dashboard for freelancers and assistants: tasks, contacts, invoices, expenses and email, on Windows and Linux.</p>
        <a class="lien" href="/en/mes-outils/">Discover <span translate="no">Mes outils</span></a>
      </article>
      <article class="carte">
        <span class="etat">Quote on request</span>
        <h3>Odoo &amp; custom software</h3>
        <p>Odoo 19 modules: Malagasy payroll, Mobile Money at the till, budgets, dashboards and portals. And software built for you.</p>
        <a class="lien" href="/en/odoo-custom-development/">Discover our services</a>
      </article>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Our principles</span>
    <h2>What you can expect from our software.</h2>
    <ul class="fonctions">
      <li><strong>Work goes on without a network</strong><span>Gestion financière, Mobi Stock and <span translate="no">Mes outils</span> store everything on your computer. An outage blocks neither a sale nor an invoice.</span></li>
      <li><strong>Your data stays with you</strong><span>It lives on your computers, not on a server abroad. You back it up and export it yourself.</span></li>
      <li><strong>You try before you pay</strong><span>A 30-day full trial for Gestion financière, Mobi Stock and AppLive. <span translate="no">Mes outils</span> is free.</span></li>
      <li><strong>An ordinary computer is enough</strong><span>No proprietary terminal and no hardware subscription. Your software runs on the PC you already own.</span></li>
    </ul>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">How it works</span>
    <h2>From the demo to going live.</h2>
    <ol class="etapes">
      <li><strong>Demo</strong><span>On site or by video call, free. You use the software with your own products and prices.</span></li>
      <li><strong>Data migration</strong><span>We bring in your catalogue and customers from a spreadsheet or your previous software.</span></li>
      <li><strong>Installation and training</strong><span>We install the software on your computers and train your staff at their workstations.</span></li>
      <li><strong>Support</strong><span>Help by phone and WhatsApp, and updates installed from within the software.</span></li>
    </ol>
  </div>
</section>
""",
}

PAGES["gestion-financiere"] = {
    "chemin": "/en/financial-management/",
    "court": "Gestion financière",
    "titre": "Gestion financière · Sales, Expenses and Net Profit",
    "description": (
        "Windows software to track sales, expenses, depreciation and monthly net profit, even offline. "
        "Street vendors, invoices with NIF and STAT numbers."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre"><span translate="no">Gestion financière</span> · Windows</span>
      <h1>Your monthly net profit, calculated <em>on your own computer</em>.</h1>
      <p class="chapeau"><span translate="no">Gestion financière</span> (“financial management”) records your
      sales, your expenses and the wear of your equipment, then gives you the real profit of each month.
      It works without an internet connection. Screens are in French.</p>
      <ul class="coches">
        <li><strong>Net profit.</strong> Calculated every month, expenses and depreciation included.</li>
        <li><strong>Works offline.</strong> An outage blocks no sale.</li>
        <li><strong>30-day trial.</strong> Every feature, no commitment.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="#contact">Request a Demo</a>
      </div>
    </div>
    <figure class="visuel">
      <img src="/assets/captures/gestion-financiere-benefice.webp" width="1424" height="725" fetchpriority="high"
           alt="Gestion financière profit screen: monthly net profit, sales excluding tax, expenses and depreciation in ariary">
    </figure>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Features</span>
    <h2>What <span translate="no">Gestion financière</span> does.</h2>
    <ul class="fonctions">
      <li><strong>Sales and payments</strong><span>Cash, card, mobile money, voucher or store credit, in one or several payments.</span></li>
      <li><strong>Monthly net profit</strong><span>Sales minus cost of goods, losses, expenses and depreciation, month by month.</span></li>
      <li><strong>Expenses and depreciation</strong><span>Rent, wages, raw materials, and the monthly share of each machine you bought.</span></li>
      <li><strong>Street vendors</strong><span>Morning pick-up, evening return, payments, debts and special prices per vendor.</span></li>
      <li><strong>Analytics</strong><span>Sales compared with the previous year, by product and by vendor.</span></li>
      <li><strong>Invoices and quotes</strong><span>A4 invoices numbered without gaps, with your NIF and STAT numbers.</span></li>
      <li><strong>Till closing</strong><span>Note-by-note cash count at the end of the day, and accounting export as CSV.</span></li>
      <li><strong>Several companies</strong><span>Up to 5 companies on the same computer, each with its own books.</span></li>
    </ul>
    <div class="captures">
      <figure>
        <img src="/assets/captures/gestion-financiere-analyses.webp" width="1424" height="775" loading="lazy"
             alt="Gestion financière analysis screen: sales for the year month by month, compared with the previous year">
        <figcaption>Sales for the year compared with the previous year, month by month. Screens in French.</figcaption>
      </figure>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Specifications</span>
    <h2>Installation and licence.</h2>
    <table class="fiche">
      <tr><th scope="row">System</th><td>Windows 10 and 11</td></tr>
      <tr><th scope="row">Connection</th><td>None needed to work. A server can link several computers if you wish.</td></tr>
      <tr><th scope="row">Made for</th><td>Shops, restaurants, hardware stores, and producers who sell through street vendors</td></tr>
      <tr><th scope="row">Trial</th><td>30 days, all features open</td></tr>
      <tr><th scope="row">Licence</th><td>Activation key tied to your company, checked offline</td></tr>
      <tr><th scope="row">Updates</th><td>Installed from the software settings</td></tr>
    </table>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Questions</span>
    <h2>Before you decide.</h2>
    <div class="questions">
      <details><summary>Does it really work without internet?</summary>
        <p>Yes. Sales, stock, expenses and profit are calculated on your computer. The internet is only used for updates and, if you wish, to link several computers.</p></details>
      <details><summary>What happens when the trial ends?</summary>
        <p>You receive an activation key for your company. You paste it into the software and keep all the data you entered during the trial.</p></details>
      <details><summary>Can my accountant get the figures?</summary>
        <p>Yes. The accounting export produces a CSV file your accountant opens in a spreadsheet.</p></details>
    </div>
  </div>
</section>
""",
}

PAGES["mobi-stock"] = {
    "chemin": "/en/mobi-stock/",
    "court": "Mobi Stock",
    "titre": "Mobi Stock · Stock and Sales for Phone Shops",
    "description": (
        "Stock and point-of-sale software for phone and computer shops: IMEI tracking, purchases with "
        "customs costs, several shops, works offline."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur">
    <div class="ouverture-texte">
      <span class="surtitre"><span translate="no">Mobi Stock</span> · Windows and Linux</span>
      <h1>Every phone tracked by its IMEI, <em>from delivery to sale</em>.</h1>
      <p class="chapeau"><span translate="no">Mobi Stock</span> runs the stock and the till of shops selling
      smartphones, accessories and computer equipment. You know where each device is and what it cost you.</p>
      <ul class="coches">
        <li><strong>Stock and till.</strong> In one program.</li>
        <li><strong>Several shops.</strong> Up to three shops linked over a network.</li>
        <li><strong>30-day trial.</strong> On your own stock.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="#contact">Request a Demo</a>
      </div>
    </div>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Features</span>
    <h2>What <span translate="no">Mobi Stock</span> does.</h2>
    <ul class="fonctions">
      <li><strong>IMEI tracking</strong><span>Each IMEI checked and unique, or a serial number for computer equipment.</span></li>
      <li><strong>Point of sale</strong><span>Barcode scanning, split payments and printed receipt.</span></li>
      <li><strong>After-sales</strong><span>Invoices, refunds and exchanges, all on record.</span></li>
      <li><strong>Purchases and true cost</strong><span>Transport and customs costs spread over the cost of each item received.</span></li>
      <li><strong>Stock</strong><span>Inventory, movements, deliveries and alerts when an item runs low.</span></li>
      <li><strong>Several shops</strong><span>Item transfers and synchronisation between your shops.</span></li>
      <li><strong>Excel import</strong><span>Bring in your catalogue with a preview before import and an undo option.</span></li>
      <li><strong>Control</strong><span>Reports, price history, per-user permissions and an action log.</span></li>
    </ul>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Plans</span>
    <h2>Three plans to fit the size of your business.</h2>
    <table class="fiche">
      <tr><th scope="row">Single shop</th><td>Sales, after-sales, customers and Excel import. 1 computer, 1 shop, 3 accounts.</td></tr>
      <tr><th scope="row">Standard</th><td>Everything in Single shop, plus purchases and reports. 2 computers, 1 shop, 6 accounts.</td></tr>
      <tr><th scope="row">Shop network</th><td>All features, including transfers and synchronisation. 6 computers, 3 shops, 20 accounts.</td></tr>
      <tr><th scope="row">Trial</th><td>30 days, all features open</td></tr>
      <tr><th scope="row">Connection</th><td>None needed to sell. The internet only syncs several shops.</td></tr>
    </table>
  </div>
</section>
""",
}

PAGES["applive"] = {
    "chemin": "/en/applive/",
    "court": "AppLive",
    "titre": "AppLive · Online Shop for Live Sellers",
    "description": (
        "Put the items you show in live videos online. 15-minute reservation, payment by Mobile Money "
        "or on delivery, confirmation by WhatsApp. 30-day trial."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre"><span translate="no">AppLive</span> · Web app</span>
      <h1>Missed it in the live? <em>It is waiting for you here.</em></h1>
      <p class="chapeau"><span translate="no">AppLive</span> gives your Facebook, TikTok or Instagram live an online
      shop. Your customers reserve an item, pay by Mobile Money or on delivery, and confirm with you on WhatsApp.</p>
      <ul class="coches">
        <li><strong>15-minute reservation.</strong> The item is held for one customer.</li>
        <li><strong>Mobile Money.</strong> MVola, Orange Money and Airtel Money.</li>
        <li><strong>French and Malagasy.</strong> Your customers pick their language.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="https://applive-go.vercel.app/demo">See the Demo Shop</a>
        <a class="bouton secondaire" href="#contact">Open My Shop</a>
      </div>
    </div>
    <figure class="visuel telephone">
      <img src="/assets/applive-accueil.jpg" width="360" height="640" fetchpriority="high"
           alt="Home page of an AppLive shop on a phone: items with their price in ariary, FR or MG language choice">
    </figure>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Features</span>
    <h2>What <span translate="no">AppLive</span> does.</h2>
    <ul class="fonctions">
      <li><strong>Catalogue</strong><span>Search, filters, product pages with several photos. Customers fill their basket without an account.</span></li>
      <li><strong>15-minute reservation</strong><span>The item is held for one customer, then goes back on sale if nobody pays.</span></li>
      <li><strong>Payment</strong><span>MVola, Orange Money or Airtel Money with your merchant number, or payment on delivery.</span></li>
      <li><strong>Confirmation</strong><span>A pre-filled message to your WhatsApp or Messenger.</span></li>
      <li><strong>Back office</strong><span>Add products and photos, manage reservations, see the parcels to deliver grouped by customer.</span></li>
      <li><strong>French and Malagasy</strong><span>Your customers switch language in one tap.</span></li>
    </ul>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Specifications</span>
    <h2>Installation and licence.</h2>
    <table class="fiche">
      <tr><th scope="row">Platform</th><td>Website that installs on the phone home screen, with no app store</td></tr>
      <tr><th scope="row">Connection</th><td>Required: your customers buy online</td></tr>
      <tr><th scope="row">Address</th><td>Each shop has its own web address</td></tr>
      <tr><th scope="row">Trial</th><td>30 days</td></tr>
      <tr><th scope="row">Licence</th><td>Single all-inclusive plan, for the length you choose</td></tr>
    </table>
  </div>
</section>
""",
}

PAGES["mes-outils"] = {
    "chemin": "/en/mes-outils/",
    "court": "Mes outils",
    "titre": "Mes outils · Free Work Dashboard for Windows and Linux",
    "description": (
        "A free work dashboard for freelancers and assistants: tasks, contacts, quotes and invoices, "
        "expenses, email and calendar, on your own PC."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre"><span translate="no">Mes outils</span> · Windows and Linux</span>
      <h1>Your working day, <em>one click away</em>.</h1>
      <p class="chapeau">A small bubble floats on your screen. One click opens your tasks, contacts,
      quotes and invoices, expenses, email and calendar. On first launch you pick your role and keep
      the apps you need.</p>
      <ul class="coches">
        <li><strong>Free.</strong> Open source, MIT licence.</li>
        <li><strong>No account.</strong> Your data stays on your computer.</li>
        <li><strong>Two languages.</strong> French and English, light or dark theme.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="https://github.com/rarianaAina/mes-outils/releases/latest/download/Mes-outils-Setup.exe">Download for Windows</a>
        <a class="bouton secondaire" href="https://github.com/rarianaAina/mes-outils/releases/latest/download/Mes-outils-x86_64.AppImage">Download for Linux</a>
      </div>
    </div>
    <figure class="visuel">
      <img src="/assets/captures/mes-outils-accueil-en.webp" width="1280" height="800" fetchpriority="high"
           alt="Mes outils home screen: today’s appointments, pinned notes, email, tasks, invoices to collect and monthly expenses">
    </figure>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Features</span>
    <h2>What <span translate="no">Mes outils</span> does.</h2>
    <ul class="fonctions">
      <li><strong>Tasks and calendar</strong><span>Deadlines, priorities, sub-steps and reminders shown by the bubble.</span></li>
      <li><strong>Contacts</strong><span>People and companies, history of exchanges, follow-ups, CSV import and export.</span></li>
      <li><strong>Quotes and invoices</strong><span>Automatic numbering, multiple VAT rates, discounts, credit notes, partial payments and PDF, to the cent.</span></li>
      <li><strong>Expenses and time</strong><span>Monthly budget, expense reports, a timer per client and export for invoicing.</span></li>
      <li><strong>Email</strong><span>Gmail, Yahoo, OVH or any IMAP server, with reply templates.</span></li>
      <li><strong>Documents and deadlines</strong><span>Contracts filed by client, reminders before expiry and before the cancellation date.</span></li>
      <li><strong>Passwords</strong><span>An encrypted vault on your computer, opened with a master password.</span></li>
      <li><strong>Developer tools</strong><span>Projects, GitHub, ports, Docker, API tester and SSH.</span></li>
    </ul>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Specifications</span>
    <h2>Installation and licence.</h2>
    <table class="fiche">
      <tr><th scope="row">System</th><td>Windows 10 and 11, or Linux (AppImage), no administrator rights needed</td></tr>
      <tr><th scope="row">Connection</th><td>None, except for your email. No account to create.</td></tr>
      <tr><th scope="row">Languages</th><td>French and English, light or dark theme</td></tr>
      <tr><th scope="row">Price</th><td>Free, open source (MIT licence)</td></tr>
      <tr><th scope="row">Guide</th><td><a href="https://github.com/rarianaAina/mes-outils/blob/main/docs/GUIDE.en.md">Illustrated user guide</a></td></tr>
    </table>
    <div class="questions">
      <details><summary>Windows shows “Windows protected your PC”. What should I do?</summary>
        <p>The installer does not carry a code-signing certificate yet. Click “More info”, then “Run anyway”.</p></details>
    </div>
  </div>
</section>
""",
}

PAGES["odoo"] = {
    "chemin": "/en/odoo-custom-development/",
    "court": "Odoo & Custom",
    "titre": "Odoo Modules for Madagascar and Custom Software",
    "description": (
        "Odoo 19 modules: Malagasy payroll with IRSA, CNaPS and OSTIE, Mobile Money at the till and "
        "statement reconciliation. Custom software development."
    ),
    "corps": """
<section class="ouverture">
  <div class="conteneur avec-visuel">
    <div class="ouverture-texte">
      <span class="surtitre">Odoo 19 · Custom development</span>
      <h1>Odoo adapted to Malagasy rules, and software <em>built for you</em>.</h1>
      <p class="chapeau">We build modules for Odoo 19, and custom software when no standard product
      fits the way you work.</p>
      <ul class="coches">
        <li><strong>Malagasy payroll.</strong> IRSA, CNaPS and OSTIE calculated by Odoo.</li>
        <li><strong>Mobile Money.</strong> At the till, then matched with statements.</li>
        <li><strong>Custom work.</strong> A quote once we have studied your needs.</li>
      </ul>
      <div class="actions">
        <a class="bouton" href="#contact">Describe Your Needs</a>
      </div>
    </div>
    <figure class="visuel">
      <img src="/assets/captures/odoo-tableau-de-bord-en.webp" width="1440" height="900" fetchpriority="high"
           alt="Management dashboard in Odoo: revenue, gross margin, margin rate per product and a product sold below cost">
    </figure>
  </div>
</section>

<section class="fond-surface">
  <div class="conteneur">
    <span class="surtitre">Odoo 19 modules</span>
    <h2>Three modules for Malagasy companies.</h2>
    <div class="grille">
      <article class="carte">
        <h3>Madagascar payroll</h3>
        <p>IRSA 2026 tax scale, CNaPS, OSTIE or SMIE and FMFP, with dated rates you keep up to date.
        Payslips with NIF and STAT, returns exported to Excel. For Odoo 19 Enterprise.</p>
      </article>
      <article class="carte">
        <h3>Mobile Money reference at the till</h3>
        <p>The cashier enters the transaction number and the payer’s phone. Odoo refuses a missing or
        already used reference, and prints it on the receipt.</p>
      </article>
      <article class="carte">
        <h3>Mobile Money reconciliation</h3>
        <p>Import the operator statement as CSV or Excel. The module flags amount gaps, fake text
        messages and payments missed at the till.</p>
      </article>
    </div>
    <div class="captures trois">
      <figure>
        <a href="/assets/captures/odoo-paie-en.webp"><img src="/assets/captures/odoo-paie-en.webp" width="1440" height="900" loading="lazy"
             alt="Odoo payslip of a Malagasy employee: gross salary, CNaPS, OSTIE, IRSA with dependant reduction, net salary and employer contributions"></a>
        <figcaption>Madagascar payroll: IRSA, CNaPS and OSTIE on the payslip.</figcaption>
      </figure>
      <figure>
        <a href="/assets/captures/odoo-mobile-money-en.webp"><img src="/assets/captures/odoo-mobile-money-en.webp" width="1440" height="900" loading="lazy"
             alt="Odoo point of sale: MVola payment with the transaction number and the payer number"></a>
        <figcaption>Mobile Money reference: transaction and payer entered at the till.</figcaption>
      </figure>
      <figure>
        <a href="/assets/captures/odoo-rapprochement-en.webp"><img src="/assets/captures/odoo-rapprochement-en.webp" width="1440" height="780" loading="lazy"
             alt="MVola statement matched in Odoo: confirmed payments, amount gap, payment missing from the till"></a>
        <figcaption>Reconciliation: the operator statement against the till sales.</figcaption>
      </figure>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Our work</span>
    <h2>Odoo 19 modules built for our clients.</h2>
    <p class="chapeau">An agro-industrial group and a transport company in Madagascar use these modules every day.</p>
    <div class="grille">
      <article class="carte">
        <h3>Consolidated annual budget</h3>
        <p>Your budget workbook rebuilt in Odoo: sales, purchases, cash flow and budget against actuals, with the same formulas and charts.</p>
      </article>
      <article class="carte">
        <h3>Management dashboards</h3>
        <p>Seven screens: margin by product, monthly result, stock and goods in transit, cash, customers, budget against actuals and data quality.</p>
      </article>
      <article class="carte">
        <h3>Budget income statement</h3>
        <p>The budget income statement shown in Odoo’s own reports, with the same figures everywhere.</p>
      </article>
      <article class="carte">
        <h3>Internal accounting control</h3>
        <p>74 controls from daily checks to the annual closing, with an owner, expected proof, findings and a weekly report.</p>
      </article>
      <article class="carte">
        <h3>Inventory gaps</h3>
        <p>The physical count compared with Odoo stock on the count date, with the leads that explain each gap.</p>
      </article>
      <article class="carte">
        <h3>Human resources portal</h3>
        <p>Read-only attendance and monthly payroll preparation from a simple portal account.</p>
      </article>
      <article class="carte">
        <h3>Logistics portal</h3>
        <p>The warehouse keeper records receipts, deliveries, truck trips and transfers from the portal, with photos and delivery notes.</p>
      </article>
      <article class="carte">
        <h3>Public tender traceability</h3>
        <p>Lots, a serial number and QR code per bag, deliveries by distribution point and a public traceability page.</p>
      </article>
      <article class="carte">
        <h3>Vehicle fleet</h3>
        <p>Vehicle documents with alerts before expiry, garage, maintenance, tyres, missions and physical checks.</p>
      </article>
    </div>
    <div class="captures">
      <figure>
        <a href="/assets/captures/odoo-controle-interne-en.webp"><img src="/assets/captures/odoo-controle-interne-en.webp" width="1440" height="852" loading="lazy"
             alt="Internal control dashboard: status by module, progress of the 74 monthly controls and findings"></a>
        <figcaption>Internal accounting control: 74 controls tracked month by month.</figcaption>
      </figure>
      <figure>
        <a href="/assets/captures/odoo-budget-en.webp"><img src="/assets/captures/odoo-budget-en.webp" width="1440" height="900" loading="lazy"
             alt="Consolidated annual budget in Odoo: forecast income statement by quarter, revenue, purchases and margins by family"></a>
        <figcaption>Consolidated annual budget: forecast income statement by quarter.</figcaption>
      </figure>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <span class="surtitre">Custom software</span>
    <h2>When your organisation does not fit standard software.</h2>
    <ol class="etapes">
      <li><strong>Scoping</strong><span>We study how you work and quote the project before any commitment.</span></li>
      <li><strong>Delivery in stages</strong><span>You test each part and approve it before the next one.</span></li>
      <li><strong>Data migration</strong><span>Your spreadsheets and previous software feed the new tool.</span></li>
      <li><strong>Follow-up</strong><span>Fixes and improvements after going live.</span></li>
    </ol>
  </div>
</section>
""",
}
