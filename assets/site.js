/* ARA Logiciels : menu « Logiciels », menu du téléphone et animations discrètes.
   La classe « js » est posée dans <head> ; sans ce script, elle est retirée au bout de
   3 secondes et la page reste entièrement utilisable (liens simples, tout visible). */
(function () {
  var racine = document.documentElement;
  window.araScripts = true;

  /* ---------- Menu « Logiciels » ---------- */
  var menu = document.querySelector(".menu-logiciels");
  var declencheur = menu && menu.querySelector(".declencheur");
  var entete = document.querySelector(".entete");
  var boutonMenu = document.querySelector(".bouton-menu");

  function ouvrirLogiciels(ouvert) {
    if (!menu) return;
    menu.classList.toggle("ouvert", ouvert);
    declencheur.setAttribute("aria-expanded", ouvert ? "true" : "false");
  }

  function ouvrirMenuTelephone(ouvert) {
    if (!entete || !boutonMenu) return;
    entete.classList.toggle("ouvert", ouvert);
    boutonMenu.setAttribute("aria-expanded", ouvert ? "true" : "false");
  }

  if (menu && declencheur) {
    declencheur.setAttribute("role", "button");
    declencheur.setAttribute("aria-expanded", "false");
    declencheur.addEventListener("click", function (evenement) {
      evenement.preventDefault();
      ouvrirLogiciels(!menu.classList.contains("ouvert"));
    });
    declencheur.addEventListener("keydown", function (evenement) {
      if (evenement.key === " ") {
        evenement.preventDefault();
        ouvrirLogiciels(!menu.classList.contains("ouvert"));
      }
    });
    // Le focus qui quitte le menu le referme.
    menu.addEventListener("focusout", function (evenement) {
      if (evenement.relatedTarget && !menu.contains(evenement.relatedTarget)) ouvrirLogiciels(false);
    });
  }

  if (boutonMenu && entete) {
    boutonMenu.hidden = false;
    boutonMenu.addEventListener("click", function () {
      ouvrirMenuTelephone(!entete.classList.contains("ouvert"));
    });
  }

  // Clic en dehors : tout se referme.
  document.addEventListener("click", function (evenement) {
    if (menu && !menu.contains(evenement.target)) ouvrirLogiciels(false);
    if (entete && !entete.contains(evenement.target)) ouvrirMenuTelephone(false);
  });

  // Échap : referme et rend le focus au bouton qui a ouvert.
  document.addEventListener("keydown", function (evenement) {
    if (evenement.key !== "Escape") return;
    if (menu && menu.classList.contains("ouvert")) {
      ouvrirLogiciels(false);
      declencheur.focus();
    } else if (entete && entete.classList.contains("ouvert")) {
      ouvrirMenuTelephone(false);
      boutonMenu.focus();
    }
  });

  /* ---------- Animations (seulement si la classe « anime » est posée) ---------- */
  if (!racine.classList.contains("anime")) return;

  // Menu : ombre plus marquée dès que la page défile.
  if (entete) {
    var majEntete = function () {
      entete.classList.toggle("defile", window.scrollY > 8);
    };
    majEntete();
    window.addEventListener("scroll", majEntete, { passive: true });
  }

  // Apparition au défilement, une seule fois, avec un léger décalage dans les grilles.
  if (!("IntersectionObserver" in window)) return;
  var cibles = document.querySelectorAll(
    "main section:not(.ouverture) .surtitre, main section:not(.ouverture) h2," +
    "main section:not(.ouverture) .chapeau, .carte, .fonctions li, .etapes li," +
    ".captures figure, .fiche, .questions, .coordonnees"
  );

  var observateur = new IntersectionObserver(function (entrees) {
    entrees.forEach(function (entree) {
      if (!entree.isIntersecting) return;
      var element = entree.target;
      element.classList.add("visible");
      observateur.unobserve(element);
      // Une fois apparu, l'élément retrouve ses transitions normales (survol des cartes).
      element.addEventListener("transitionend", function fin(evenement) {
        if (evenement.target !== element || evenement.propertyName !== "opacity") return;
        element.removeEventListener("transitionend", fin);
        element.classList.remove("apparait", "visible");
        element.style.removeProperty("--rang");
      });
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });

  cibles.forEach(function (element) {
    var freres = element.parentElement ? element.parentElement.children : [];
    var rang = Array.prototype.indexOf.call(freres, element);
    var groupe = element.matches(".carte, .fonctions li, .etapes li, .captures figure");
    element.style.setProperty("--rang", groupe ? Math.min(rang, 5) : 0);
    element.classList.add("apparait");
    observateur.observe(element);
  });
})();
