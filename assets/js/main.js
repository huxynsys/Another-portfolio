(function () {
  "use strict";

  // Theme toggle (user control, remembered)
  var root = document.documentElement;
  var themeBtn = document.querySelector("[data-theme-toggle]");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var dark = root.dataset.theme
        ? root.dataset.theme === "dark"
