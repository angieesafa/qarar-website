/* Paste your IDs between the quotes. Nothing loads until you do.
   GA4_ID looks like "G-XXXXXXXXXX", META_PIXEL_ID is a number. */
var GA4_ID = "";
var META_PIXEL_ID = "";

(function () {
  if (GA4_ID) {
    var g = document.createElement("script"); g.async = true;
    g.src = "https://www.googletagmanager.com/gtag/js?id=" + GA4_ID; document.head.appendChild(g);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag("js", new Date()); gtag("config", GA4_ID);
  }
  if (META_PIXEL_ID) {
    var f = window.fbq = function () { f.callMethod ? f.callMethod.apply(f, arguments) : f.queue.push(arguments); };
    window._fbq = f; f.push = f; f.loaded = true; f.version = "2.0"; f.queue = [];
    var p = document.createElement("script"); p.async = true;
    p.src = "https://connect.facebook.net/en_US/fbevents.js"; document.head.appendChild(p);
    fbq("init", META_PIXEL_ID); fbq("track", "PageView");
  }
  // WhatsApp and phone clicks are your leads, so count them
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href*="wa.me"],a[href^="tel:"]');
    if (!a) return;
    var name = a.href.indexOf("tel:") === 0 ? "phone_click" : "whatsapp_click";
    if (window.gtag) gtag("event", name, { page_path: location.pathname });
    if (window.fbq) fbq("track", "Contact", { method: name });
  }, true);
})();
