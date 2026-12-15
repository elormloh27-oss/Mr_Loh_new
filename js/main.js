(function () {
  var items = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
  function revealEl(el, delay) {
    if (el.classList.contains("in")) return;
    setTimeout(function () { el.classList.add("in"); }, delay || 0);
  }
  function byPosition(a, b) {
    var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
    return (ra.top - rb.top) || (ra.left - rb.left);
  }
  var ticking = false;
  function checkInView() {
    var hits = items.filter(function (el) {
      if (el.classList.contains("in")) return false;
      var r = el.getBoundingClientRect();
      return r.top < window.innerHeight * 0.92 && r.bottom > 0;
    }).sort(byPosition);
    hits.forEach(function (el, i) { revealEl(el, i * 90); });
    ticking = false;
  }
  function onScroll() {
    if (!ticking) { ticking = true; requestAnimationFrame(checkInView); }
  }
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      var hits = entries.filter(function (en) { return en.isIntersecting; })
        .map(function (en) { return en.target; }).sort(byPosition);
      hits.forEach(function (el, i) { io.unobserve(el); revealEl(el, i * 90); });
    }, { threshold: 0, rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el) { io.observe(el); });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  checkInView();

  /* Mobile menu: toggle the nav panel, close it after a link is chosen. */
  var menuBtn = document.getElementById("menu-btn");
  var mainNav = document.getElementById("main-nav");
  if (menuBtn && mainNav) {
    menuBtn.addEventListener("click", function () {
      var open = mainNav.classList.toggle("open");
      menuBtn.classList.toggle("open", open);
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    mainNav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        mainNav.classList.remove("open");
        menuBtn.classList.remove("open");
        menuBtn.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* Sectioned one-pager: show one page at a time, switched from the navbar.
     Pages: home (hero), about (who + niche), services (services + case),
     work (photography + videography), testimonials, contact (footer). */
  var pages = document.querySelectorAll("[data-page]");
  var navLinks = document.querySelectorAll("[data-nav]");
  var valid = { home: 1, about: 1, services: 1, work: 1, testimonials: 1, contact: 1 };
  function showPage(name) {
    if (!valid[name]) name = "home";
    pages.forEach(function (el) {
      el.classList.toggle("page-active", el.getAttribute("data-page") === name);
    });
    navLinks.forEach(function (a) {
      if (a.getAttribute("data-nav") === name) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    });
    window.scrollTo({ top: 0, behavior: "instant" in window ? "instant" : "auto" });
    requestAnimationFrame(checkInView);
  }
  navLinks.forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      var name = a.getAttribute("data-nav");
      history.pushState(null, "", "#" + name);
      showPage(name);
    });
  });
  window.addEventListener("hashchange", function () {
    showPage(location.hash.replace("#", "") || "home");
  });
  showPage(location.hash.replace("#", "") || "home");
})();
