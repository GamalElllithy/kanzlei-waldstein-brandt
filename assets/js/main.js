/* Waldstein & Brandt — Verhalten
   Nur was nötig ist: Navigation, Einwilligung, Karte, Formular. */

(function () {
  "use strict";

  var CONSENT_KEY = "wb_consent_v1";

  /* ---------- Kopfzeile ---------- */

  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () {
      header.classList.toggle("is-stuck", window.scrollY > 8);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- Mobile-Navigation ---------- */

  var navToggle = document.querySelector(".nav-toggle");
  var mobileNav = document.querySelector(".mobile-nav");
  var navClose = document.querySelector(".mobile-nav__close");

  function openNav() {
    if (!mobileNav) return;
    mobileNav.classList.add("is-open");
    document.body.classList.add("nav-open");
    if (navToggle) navToggle.setAttribute("aria-expanded", "true");
    var first = mobileNav.querySelector("a, button");
    if (first) first.focus();
  }

  function closeNav() {
    if (!mobileNav) return;
    mobileNav.classList.remove("is-open");
    document.body.classList.remove("nav-open");
    if (navToggle) {
      navToggle.setAttribute("aria-expanded", "false");
      navToggle.focus();
    }
  }

  if (navToggle) navToggle.addEventListener("click", openNav);
  if (navClose) navClose.addEventListener("click", closeNav);
  if (mobileNav) {
    mobileNav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") closeNav();
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && mobileNav && mobileNav.classList.contains("is-open")) closeNav();
  });

  /* ---------- Einwilligung ---------- */

  function readConsent() {
    try {
      var raw = window.localStorage.getItem(CONSENT_KEY);
      if (!raw) return null;
      var data = JSON.parse(raw);
      if (typeof data !== "object" || data === null) return null;
      return data;
    } catch (err) {
      return null;
    }
  }

  function writeConsent(maps) {
    var data = { version: 1, maps: !!maps, ts: new Date().toISOString() };
    try {
      window.localStorage.setItem(CONSENT_KEY, JSON.stringify(data));
    } catch (err) {
      /* Speicher nicht verfügbar: Einwilligung gilt nur für diese Seite. */
    }
    return data;
  }

  var consentBox = document.getElementById("consent");
  var consentSettings = document.getElementById("consent-settings");
  var mapsToggle = document.getElementById("consent-maps");
  var mapSlots = document.querySelectorAll("[data-map]");

  function loadMaps() {
    Array.prototype.forEach.call(mapSlots, function (slot) {
      if (slot.getAttribute("data-loaded") === "true") return;
      var src = slot.getAttribute("data-src");
      if (!src) return;
      var frame = document.createElement("iframe");
      frame.setAttribute("src", src);
      frame.setAttribute("title", "Karte: Käthe-Kollwitz-Straße 54, 04109 Leipzig");
      frame.setAttribute("loading", "lazy");
      frame.setAttribute("referrerpolicy", "no-referrer-when-downgrade");
      slot.innerHTML = "";
      slot.appendChild(frame);
      slot.setAttribute("data-loaded", "true");
    });
  }

  function applyConsent(data) {
    if (data && data.maps) loadMaps();
  }

  function showConsent() {
    if (!consentBox) return;
    consentBox.hidden = false;
    var current = readConsent();
    if (mapsToggle && current) mapsToggle.checked = !!current.maps;
  }

  function hideConsent() {
    if (consentBox) consentBox.hidden = true;
  }

  if (consentBox) {
    var stored = readConsent();
    if (!stored) {
      window.setTimeout(showConsent, 600);
    } else {
      applyConsent(stored);
    }

    consentBox.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-consent]");
      if (!btn) return;
      var action = btn.getAttribute("data-consent");

      if (action === "settings") {
        if (consentSettings) {
          consentSettings.hidden = !consentSettings.hidden;
          if (!consentSettings.hidden && mapsToggle) mapsToggle.focus();
        }
        return;
      }

      if (action === "save") {
        var data = writeConsent(mapsToggle && mapsToggle.checked);
        applyConsent(data);
        hideConsent();
        return;
      }

      if (action === "all") {
        var all = writeConsent(true);
        applyConsent(all);
        hideConsent();
        return;
      }

      if (action === "necessary") {
        var min = writeConsent(false);
        applyConsent(min);
        hideConsent();
      }
    });
  }

  /* Footer-Link "Cookie-Einstellungen" */

  Array.prototype.forEach.call(document.querySelectorAll("[data-open-consent]"), function (el) {
    el.addEventListener("click", function (e) {
      e.preventDefault();
      if (!consentBox) return;
      var current = readConsent();
      if (consentSettings) consentSettings.hidden = true;
      if (mapsToggle && current) mapsToggle.checked = !!current.maps;
      showConsent();
      consentBox.scrollIntoView({ block: "nearest" });
      var firstBtn = consentBox.querySelector("button");
      if (firstBtn) firstBtn.focus();
    });
  });

  /* Direktes Laden der Karte (Schaltfläche im Platzhalter) */

  Array.prototype.forEach.call(document.querySelectorAll("[data-load-map]"), function (btn) {
    btn.addEventListener("click", function () {
      writeConsent(true);
      if (mapsToggle) mapsToggle.checked = true;
      hideConsent();
      loadMaps();
    });
  });

  /* ---------- Terminanfrage: E-Mail-Programm ---------- */

  var form = document.getElementById("terminform");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }
      var get = function (name) {
        var el = form.elements[name];
        return el && el.value ? el.value.trim() : "";
      };

      var name = get("name");
      var company = get("unternehmen");
      var email = get("email");
      var phone = get("telefon");
      var topic = get("thema");
      var message = get("nachricht");

      var subject = "Terminanfrage über die Website – " + name + (company ? " (" + company + ")" : "");
      var lines = [
        "Name: " + name,
        company ? "Unternehmen: " + company : null,
        "E-Mail: " + email,
        phone ? "Telefon: " + phone : null,
        "Anliegen: " + topic,
        "",
        message
      ].filter(function (line) { return line !== null; });

      var href = "mailto:kanzlei@waldstein-brandt.de"
        + "?subject=" + encodeURIComponent(subject)
        + "&body=" + encodeURIComponent(lines.join("\n"));

      window.location.href = href;

      var note = document.getElementById("form-note");
      if (note) {
        note.hidden = false;
        note.focus();
      }
    });
  }

  /* ---------- Inhaltsnavigation (Leistungen) ---------- */

  var asideLinks = document.querySelectorAll(".aside-nav a[href^='#']");
  if (asideLinks.length && "IntersectionObserver" in window) {
    var map = {};
    Array.prototype.forEach.call(asideLinks, function (link) {
      var id = link.getAttribute("href").slice(1);
      var section = document.getElementById(id);
      if (section) map[id] = link;
    });

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var link = map[entry.target.id];
        if (!link) return;
        if (entry.isIntersecting) {
          Array.prototype.forEach.call(asideLinks, function (l) { l.classList.remove("is-active"); });
          link.classList.add("is-active");
        }
      });
    }, { rootMargin: "-20% 0px -70% 0px", threshold: 0 });

    Object.keys(map).forEach(function (id) {
      observer.observe(document.getElementById(id));
    });
  }

  /* ---------- Jahr in der Fußzeile ---------- */

  Array.prototype.forEach.call(document.querySelectorAll("[data-year]"), function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
