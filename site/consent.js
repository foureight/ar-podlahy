/*
 * GA4 + cookie lišta (Consent Mode v2, basic) pro www.ar-podlahy.cz
 * gtag.js se načte AŽ po kliknutí na „Přijmout“ — bez souhlasu se na Google nic neposílá.
 * Odkazy href="#nastaveni-cookies" lištu znovu otevřou (patička „Cookies“).
 * Vkládá se do všech stránek skriptem tools/consent_inject.py.
 */
(function () {
  "use strict";
  var GA_ID = "G-7GCE6M9ZCS";
  var KEY = "ar-cookie-consent";
  var bar = null;

  function read() {
    try {
      var v = localStorage.getItem(KEY);
      return v === "granted" || v === "denied" ? v : null;
    } catch (e) {
      return null;
    }
  }
  function write(v) {
    try { localStorage.setItem(KEY, v); } catch (e) { /* private mode */ }
  }

  function loadGa() {
    if (window.__arGaLoaded) return;
    window.__arGaLoaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("consent", "default", {
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied",
      analytics_storage: "granted"
    });
    window.gtag("js", new Date());
    window.gtag("config", GA_ID);
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
    document.head.appendChild(s);
  }

  function deleteGaCookies() {
    var host = location.hostname;
    var domains = ["", host, "." + host, "." + host.replace(/^www\./, "")];
    document.cookie.split(";").forEach(function (c) {
      var name = c.split("=")[0].trim();
      if (!(name === "_ga" || name.indexOf("_ga_") === 0 || name === "_gid")) return;
      domains.forEach(function (d) {
        document.cookie = name + "=; Max-Age=0; path=/" + (d ? "; domain=" + d : "");
      });
    });
  }

  function choose(v) {
    var was = read();
    write(v);
    hide();
    if (v === "granted") loadGa();
    if (v === "denied" && was === "granted") {
      deleteGaCookies();
      location.reload();
    }
  }

  function hide() {
    if (bar) { bar.remove(); bar = null; }
  }

  function btn(label, onClick) {
    var b = document.createElement("button");
    b.type = "button";
    b.textContent = label;
    b.style.cssText =
      "font:inherit;font-weight:600;font-size:15px;padding:10px 18px;border:0;border-radius:6px;" +
      "background:#8a6a3f;color:#fff;cursor:pointer;white-space:nowrap";
    b.addEventListener("click", onClick);
    return b;
  }

  function show() {
    if (bar) return;
    bar = document.createElement("div");
    bar.setAttribute("role", "dialog");
    bar.setAttribute("aria-label", "Nastavení cookies");
    bar.style.cssText =
      "position:fixed;left:0;right:0;bottom:0;z-index:2147483000;padding:12px;font-family:'Montserrat',system-ui,sans-serif";
    var box = document.createElement("div");
    box.style.cssText =
      "max-width:820px;margin:0 auto;background:#fff;color:#3d3830;border:1px solid #e3ddd3;" +
      "border-radius:10px;box-shadow:0 8px 30px rgba(0,0,0,.15);padding:16px 18px;display:flex;" +
      "flex-wrap:wrap;gap:14px;align-items:center;font-size:14px;line-height:1.55";
    var p = document.createElement("p");
    p.style.cssText = "margin:0;flex:1 1 360px";
    p.textContent =
      "Rádi bychom měřili návštěvnost webu pomocí Google Analytics (Google Ireland Ltd.), " +
      "abychom věděli, co vás zajímá. Analytické cookies (_ga, platnost až 2 roky) použijeme jen " +
      "s vaším souhlasem, reklamní funkce nepoužíváme. Volbu můžete kdykoli změnit odkazem „Cookies“ v patičce.";
    var actions = document.createElement("div");
    actions.style.cssText = "display:flex;gap:8px;flex:0 0 auto";
    actions.appendChild(btn("Odmítnout", function () { choose("denied"); }));
    actions.appendChild(btn("Přijmout", function () { choose("granted"); }));
    box.appendChild(p);
    box.appendChild(actions);
    bar.appendChild(box);
    document.body.appendChild(bar);
  }

  document.addEventListener("click", function (e) {
    var a = e.target && e.target.closest && e.target.closest('a[href="#nastaveni-cookies"]');
    if (!a) return;
    e.preventDefault();
    show();
  });

  var stored = read();
  if (stored === "granted") loadGa();
  else if (stored === null) {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", show);
    else show();
  }
})();
