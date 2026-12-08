(function () {
  var KEY = "consentimiento-cookies";
  var banner = document.getElementById("cookie-banner");
  if (!banner) return;
  var guardado = null;
  try { guardado = localStorage.getItem(KEY); } catch (e) {}
  if (!guardado) banner.hidden = false;
  banner.addEventListener("click", function (ev) {
    var valor = ev.target && ev.target.getAttribute("data-consent");
    if (!valor) return;
    try { localStorage.setItem(KEY, valor); } catch (e) {}
    banner.hidden = true;
    // Cuando haya medición de visitas, solo se cargará si valor === "si".
  });
})();
