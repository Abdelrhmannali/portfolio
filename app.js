(function () {
  "use strict";

  var root = document.documentElement;

  /* ---------- theme ---------- */
  var THEME_KEY = "aa-theme";
  function applyTheme(t) {
    root.setAttribute("data-theme", t);
    var btn = document.querySelector("[data-theme-toggle]");
    if (btn) {
      btn.setAttribute("aria-pressed", t === "light" ? "true" : "false");
      btn.setAttribute("aria-label", t === "light" ? btn.dataset.labelDark : btn.dataset.labelLight);
    }
  }
  var stored = null;
  try { stored = localStorage.getItem(THEME_KEY); } catch (e) {}
  var initial = stored || root.getAttribute("data-theme") || "dark";
  applyTheme(initial === "light" ? "light" : "dark");

  var themeBtn = document.querySelector("[data-theme-toggle]");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      applyTheme(next);
      try { localStorage.setItem(THEME_KEY, next); } catch (e) {}
    });
  }

  /* ---------- language choice memory ---------- */
  var lang = root.getAttribute("lang") || "en";
  try { localStorage.setItem("aa-lang", lang); } catch (e) {}
  document.querySelectorAll("[data-other-lang]").forEach(function (a) {
    a.addEventListener("click", function () {
      try { localStorage.setItem("aa-lang", a.getAttribute("data-other-lang")); } catch (e) {}
    });
  });

  /* ---------- sticky nav border ---------- */
  var nav = document.querySelector(".nav");
  function onScroll() {
    if (!nav) return;
    nav.classList.toggle("is-stuck", window.scrollY > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- pipeline interaction ---------- */
  var chips = Array.prototype.slice.call(document.querySelectorAll("[data-pipeline] .chip"));
  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      chips.forEach(function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
    });
  });

  /* ---------- screenshot galleries and lightbox ---------- */
  var lb = document.querySelector("[data-lightbox]");
  var lbImg = lb ? lb.querySelector("[data-lb-img]") : null;
  var lbCap = lb ? lb.querySelector("[data-lb-cap]") : null;
  var lbShots = [];
  var lbIndex = 0;
  var lastFocus = null;

  function lbShow(i) {
    if (!lbShots.length) return;
    lbIndex = (i + lbShots.length) % lbShots.length;
    var s = lbShots[lbIndex];
    lbImg.setAttribute("src", s.src);
    lbImg.setAttribute("alt", s.cap || "");
    lbCap.textContent = s.cap ? s.cap + (lbShots.length > 1 ? " · " + (lbIndex + 1) + " " + s.of + " " + lbShots.length : "") : "";
    if (lbShots.length > 1) {
      lb.querySelector("[data-lb-prev]").removeAttribute("hidden");
      lb.querySelector("[data-lb-next]").removeAttribute("hidden");
    }
  }
  function lbOpen(shots, i, trigger) {
    if (!lb) return;
    lbShots = shots;
    lastFocus = trigger || null;
    lbShow(i);
    lb.hidden = false;
    document.documentElement.style.overflow = "hidden";
    lb.querySelector("[data-lb-close]").focus();
  }
  function lbClose() {
    if (!lb || lb.hidden) return;
    lb.hidden = true;
    document.documentElement.style.overflow = "";
    if (lastFocus) lastFocus.focus();
  }

  if (lb) {
    lb.querySelector("[data-lb-close]").addEventListener("click", lbClose);
    lb.querySelector("[data-lb-prev]").addEventListener("click", function () { lbShow(lbIndex - 1); });
    lb.querySelector("[data-lb-next]").addEventListener("click", function () { lbShow(lbIndex + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) lbClose(); });
    lb.addEventListener("keydown", function (e) {
      if (e.key !== "Tab") return;
      var f = lb.querySelectorAll('button, [href], [tabindex]:not([tabindex="-1"])');
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    document.addEventListener("keydown", function (e) {
      if (lb.hidden) return;
      if (e.key === "Escape") lbClose();
      else if (e.key === "ArrowRight") lbShow(lbIndex + 1);
      else if (e.key === "ArrowLeft") lbShow(lbIndex - 1);
    });
  }

  document.querySelectorAll("[data-gallery]").forEach(function (g) {
    var main = g.querySelector("[data-main]");
    var capEl = g.querySelector("[data-cap]");
    var strip = g.querySelector("[data-thumbs]");
    if (!main || !strip) return;
    var of = g.getAttribute("data-of") || "of";
    var shots = [{ src: main.getAttribute("src"), cap: main.getAttribute("alt"), of: of }]
      .concat(Array.prototype.slice.call(strip.querySelectorAll("[data-shot]")).map(function (im) {
        return { src: im.getAttribute("src"), cap: im.getAttribute("alt"), of: of };
      }));
    var current = 0;

    function select(i) {
      current = i;
      main.setAttribute("src", shots[i].src);
      main.setAttribute("alt", shots[i].cap);
      if (capEl) capEl.textContent = shots[i].cap;
      Array.prototype.forEach.call(strip.querySelectorAll(".thumb"), function (b, j) {
        b.setAttribute("aria-pressed", j === i ? "true" : "false");
      });
    }

    if (shots.length > 1) {
      shots.forEach(function (s, i) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "thumb";
        b.setAttribute("aria-pressed", i === 0 ? "true" : "false");
        b.setAttribute("aria-label", s.cap || "");
        var im = document.createElement("img");
        im.src = s.src;
        im.alt = "";
        im.loading = "lazy";
        b.appendChild(im);
        b.addEventListener("click", function () { select(i); });
        b.addEventListener("mouseenter", function () { select(i); });
        strip.appendChild(b);
      });
      strip.hidden = false;
    }

    main.addEventListener("click", function () { lbOpen(shots, current, main); });
    main.setAttribute("tabindex", "0");
    main.setAttribute("role", "button");
    main.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); lbOpen(shots, current, main); }
    });
  });

  /* ---------- reveal on scroll (subtle, opt-out) ---------- */
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var targets = document.querySelectorAll("[data-reveal]");
  if (!reduce && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    targets.forEach(function (t) { io.observe(t); });
  } else {
    targets.forEach(function (t) { t.classList.add("in"); });
  }
})();
