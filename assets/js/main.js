(function () {
  "use strict";

  // Theme toggle (user control, remembered)
  var root = document.documentElement;
  var themeBtn = document.querySelector("[data-theme-toggle]");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var dark = root.dataset.theme
        ? root.dataset.theme === "dark"
        : window.matchMedia("(prefers-color-scheme: dark)").matches;
      var next = dark ? "light" : "dark";
      root.dataset.theme = next;
      try { localStorage.setItem("theme", next); } catch (e) {}
    });
  }

  // Mobile menu
  var menuBtn = document.querySelector("[data-menu]");
  var nav = document.getElementById("nav");
  if (menuBtn && nav) {
    var close = function () {
      nav.classList.remove("open");
      menuBtn.setAttribute("aria-expanded", "false");
    };
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", String(open));
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { close(); menuBtn.focus(); }
    });
  }

  // Contact form: validate before sending, explain errors in plain words
  var form = document.querySelector("[data-form]");
  if (form) {
    var status = form.querySelector("[data-status]");
    var rules = {
      name: function (v) { return v.trim() ? "" : "Enter your name."; },
      email: function (v) {
        return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v) ? "" : "Enter an email like name@example.com.";
      },
      message: function (v) {
        return v.trim().length >= 10 ? "" : "Write at least 10 characters so I can help.";
      }
    };
    var check = function (field) {
      var el = form.elements[field];
      var msg = rules[field](el.value);
      var out = document.getElementById(field + "-err");
      out.textContent = msg;
      if (msg) { el.setAttribute("aria-invalid", "true"); } else { el.removeAttribute("aria-invalid"); }
      return !msg;
    };
    Object.keys(rules).forEach(function (f) {
      form.elements[f].addEventListener("blur", function () { check(f); });
      form.elements[f].addEventListener("input", function () {
        if (form.elements[f].getAttribute("aria-invalid")) { check(f); }
      });
    });
    form.addEventListener("submit", function (e) {
      var bad = Object.keys(rules).filter(function (f) { return !check(f); });
      if (bad.length) {
        e.preventDefault();
        status.textContent = "Fix " + bad.length + " field" + (bad.length > 1 ? "s" : "") + " and send again.";
        form.elements[bad[0]].focus();
      } else {
        status.textContent = "Sending...";
      }
    });
  }
})();
