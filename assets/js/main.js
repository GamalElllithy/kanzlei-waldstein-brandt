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

/* Waldstein & Brandt — Bewegung
   Läuft nur, wenn das Dokument als "js-motion" markiert ist und der Nutzer
   keine reduzierte Bewegung eingestellt hat. Alles andere bleibt statisch. */

(function () {
  "use strict";

  var root = document.documentElement;
  if (!root.classList.contains("js-motion")) return;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    root.classList.remove("js-motion");
    return;
  }

  window.__wbMotion = true;

  var raf = window.requestAnimationFrame.bind(window);

  /* ---------- Elemente, die beim Scrollen ankommen ---------- */

  var GROUPS = [
    [".facts .fact", 80],
    [".section-head__main > *", 90],
    [".section-head__aside", 0],
    [".service", 55],
    [".step", 70],
    [".person", 80],
    [".principle", 70],
    [".split__body > *", 70],
    [".figure", 0],
    [".detail", 0],
    [".aside-nav", 0],
    [".team-lead", 0]
  ];

  function mark(el, delay) {
    if (el.hasAttribute("data-anim")) return;
    el.setAttribute("data-anim", "up");
    if (delay) el.style.setProperty("--d", (delay / 1000).toFixed(3) + "s");
  }

  GROUPS.forEach(function (group) {
    Array.prototype.forEach.call(document.querySelectorAll(group[0]), function (el, i) {
      mark(el, i * group[1]);
    });
  });

  /* ---------- Überschriftenzeilen aus der Maske ---------- */

  function maskLines(el) {
    var masks = [];
    if (!el) return masks;
    var lines = el.querySelectorAll(".line");
    if (lines.length) {
      Array.prototype.forEach.call(lines, function (line) {
        var mask = document.createElement("span");
        mask.className = "line-mask";
        line.parentNode.insertBefore(mask, line);
        mask.appendChild(line);
        masks.push(mask);
      });
    } else {
      var mask = document.createElement("span");
      mask.className = "line-mask";
      var inner = document.createElement("span");
      while (el.firstChild) inner.appendChild(el.firstChild);
      mask.appendChild(inner);
      el.appendChild(mask);
      masks.push(mask);
    }
    return masks;
  }

  /* ---------- Auftakt: die erste Sekunde ---------- */

  var sequence = [];
  var head = document.querySelector(".hero, .page-head");

  if (head) {
    var title = head.querySelector("h1");
    var kicker = head.querySelector(".hero__kicker, .crumbs");
    var aside = head.querySelector(".hero__aside, .page-head__aside");
    var actions = head.querySelector(".hero__actions");

    if (kicker) {
      mark(kicker, 0);
      sequence.push([kicker, 60]);
    }

    maskLines(title).forEach(function (mask, i) {
      mask.style.setProperty("--d", (0.18 + i * 0.11).toFixed(2) + "s");
      sequence.push([mask, 80]);
    });

    if (aside) {
      mark(aside, 0);
      aside.style.setProperty("--d", "0.66s");
      sequence.push([aside, 80]);
    }

    if (actions) {
      mark(actions, 0);
      actions.style.setProperty("--d", "0.78s");
      sequence.push([actions, 80]);
    }
  }

  function playSequence() {
    sequence.forEach(function (item) {
      window.setTimeout(function () { item[0].classList.add("is-in"); }, item[1]);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { raf(playSequence); });
  } else {
    raf(playSequence);
  }

  /* ---------- Ankunft beim Scrollen ---------- */

  var observed = document.querySelectorAll("[data-anim]");
  var hasIO = "IntersectionObserver" in window;

  if (hasIO) {
    var arrival = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-in");
        arrival.unobserve(entry.target);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.01 });

    Array.prototype.forEach.call(observed, function (el) { arrival.observe(el); });
  } else {
    Array.prototype.forEach.call(observed, function (el) { el.classList.add("is-in"); });
  }

  /* ---------- Zahlen zählen hoch ---------- */

  function countUp(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    if (isNaN(target)) return;
    var duration = 1150;
    var start = null;

    function frame(t) {
      if (start === null) start = t;
      var p = Math.min(1, (t - start) / duration);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = String(Math.round(target * eased));
      if (p < 1) raf(frame);
    }

    raf(frame);
  }

  var counters = document.querySelectorAll("[data-count]");
  if (counters.length) {
    if (hasIO) {
      var counterObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          countUp(entry.target);
          counterObserver.unobserve(entry.target);
        });
      }, { threshold: 0.6 });
      Array.prototype.forEach.call(counters, function (el) { counterObserver.observe(el); });
    } else {
      Array.prototype.forEach.call(counters, function (el) { el.textContent = el.getAttribute("data-count"); });
    }
  }

  /* ---------- Schlusssatz, Wort für Wort ---------- */

  var wordHost = document.querySelector(".cta__title");
  var words = [];

  if (wordHost) {
    var parts = wordHost.textContent.trim().split(/\s+/);
    wordHost.textContent = "";
    parts.forEach(function (word, i) {
      var span = document.createElement("span");
      span.className = "w";
      span.textContent = word;
      wordHost.appendChild(span);
      if (i < parts.length - 1) wordHost.appendChild(document.createTextNode(" "));
      words.push(span);
    });
  }

  function updateWords() {
    if (!words.length) return;
    var rect = wordHost.getBoundingClientRect();
    var vh = window.innerHeight;
    var progress = (vh * 0.9 - rect.top) / (vh * 0.55);
    progress = Math.max(0, Math.min(1, progress));
    var on = Math.round(progress * words.length);
    for (var i = 0; i < words.length; i++) {
      words[i].classList.toggle("is-on", i < on);
    }
  }

  /* ---------- Vier Schritte: Linie füllt sich ---------- */

  var steps = document.querySelector(".steps");

  function updateSteps() {
    if (!steps) return;
    var rect = steps.getBoundingClientRect();
    var vh = window.innerHeight;
    var progress = (vh * 0.82 - rect.top) / (rect.height + vh * 0.2);
    steps.style.setProperty("--p", Math.max(0, Math.min(1, progress)).toFixed(3));
  }

  /* ---------- Lesefortschritt oben ---------- */

  var bar = document.createElement("div");
  bar.className = "scroll-progress";
  bar.setAttribute("aria-hidden", "true");
  var barFill = document.createElement("div");
  barFill.className = "scroll-progress__fill";
  bar.appendChild(barFill);
  document.body.appendChild(bar);

  function updateBar() {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var progress = max > 0 ? window.scrollY / max : 0;
    barFill.style.setProperty("--sp", progress.toFixed(4));
  }

  /* ---------- Eine Schleife für alles ---------- */

  var ticking = false;

  function onScroll() {
    if (ticking) return;
    ticking = true;
    raf(function () {
      updateBar();
      updateWords();
      updateSteps();
      ticking = false;
    });
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll, { passive: true });
  updateBar();
  updateWords();
  updateSteps();
})();
