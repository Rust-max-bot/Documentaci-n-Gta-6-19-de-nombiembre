/* Edificios de las franjas de cada capítulo (tarea 11.2). Los dibujos están en hoteles.js, que se
   baja después de cargar la página, al acercarse a una franja; sin él se ve el cielo y el título.
   Cada edificio tiene ancho fijo: al cambiar la ventana entran más o menos, pero ninguno se deforma. */
(function () {
  var franjas = [].slice.call(document.querySelectorAll(".capitulo")), raiz = document.documentElement;
  if (!franjas.length) return;
  var VECINOS = {
    dia: ["sol", "ojos", "coral", "hotel", "marea", "brisa", "arcos", "mar", "zigzag"],
    mes: ["arcos", "brisa", "zigzag", "sol", "coral", "ojos", "hotel", "marea", "mar"],
    otros: ["hotel", "zigzag", "mar", "arcos", "brisa", "marea", "sol", "coral", "ojos"],
    archivo: ["ojos", "arcos", "marea", "hotel", "zigzag", "sol", "mar", "brisa", "coral"],
    rust: ["mar", "hotel", "brisa", "marea", "ojos", "sol", "zigzag", "arcos", "coral"]
  };
  var NUEVOS = ["brisa26", "prisma26", "jardin26"];   // en 2026 ocupan el sitio de uno de cada tres hoteles viejos
  var FONDO26 = ["cubos", "olas", "bisel", "costillas", "jardin", "obra"], FONDO80 = ["banda80", "losa80", "curva80"];
  var ancho = 0;

  function dibujo(k, clase) { return '<svg class="' + clase + '" style="--w:' + HOTELES.ancho[k] + '"><use href="#ho-' + k + '"/></svg>'; }
  // Reparte n edificios a los dos lados del centro: los pares a la izquierda, los impares a la derecha.
  function lados(n, centro, cual) {
    var izq = "", der = "";
    for (var i = 0; i < n * 2; i++) { if (i % 2) der += cual(i); else izq = cual(i) + izq; }
    return '<div class="cap-lado izq">' + izq + "</div>" + centro + '<div class="cap-lado">' + der + "</div>";
  }
  function fondo(lista, clase, c, n) {
    return '<div class="cap-fila cap-fondo ' + clase + '">' + lados(n, '<i class="cap-claro"></i>', function (i) {
      return dibujo(lista[(Math.floor(i / 2) + c + (i % 2) * (lista.length >> 1)) % lista.length], "");
    }) + "</div>";
  }
  function hoteles(cap, c, n) {
    return '<div class="cap-fila">' + lados(n, dibujo(cap, "cap-propio"), function (i) {
      if (cap === "mes" && i === 1) return dibujo("atlantis", "cap-atlantis");   // una sola vez, donde se ve entero (Bruno, 2026-12-28)
      var viejo = VECINOS[cap][i % 9];
      if (i % 6 !== 1 && i % 6 !== 4) return dibujo(viejo, "");
      return dibujo(viejo, "solo80") + dibujo(NUEVOS[(c + Math.floor(i / 3)) % 3], "solo26");
    }) + "</div>";
  }
  // Dibuja una franja con los edificios que hacen falta para este ancho; si ya tiene bastantes, no hace nada.
  function ciudad(f) {
    var e = parseFloat(getComputedStyle(f).getPropertyValue("--e")) || 1, c = franjas.indexOf(f);
    var n = Math.ceil(ancho / 2 / e / 100) + 1;   // el edificio más angosto, con su hueco, ocupa unas 100 unidades
    if (n <= (f.puestos || 0)) return;
    f.puestos = n;
    f.querySelector(".cap-ciudad").innerHTML = fondo(FONDO26, "solo26", c, n) + fondo(FONDO80, "solo80", c, n) + hoteles(f.dataset.cap, c, n);
  }
  function cercanas() { if (window.HOTELES && listo) franjas.forEach(function (f) { if (f.cerca) ciudad(f); }); }
  function medir() {
    if (document.body.clientWidth === ancho) return;
    ancho = document.body.clientWidth; raiz.style.setProperty("--ancho", ancho + "px"); cercanas();
  }

  // hoteles.js se baja al acercarse a la primera franja, y cada franja se dibuja cuando le toca: en un
  // celular lento, armar las cinco al cargar sumaba casi un segundo (medido el 2026-12-28).
  var pedido = false, listo = false;
  function bajar() {
    if (pedido) return;
    pedido = true;
    var s = document.createElement("script"); s.src = "hoteles.js";
    s.onload = function () {
      var caja = document.createElement("div");
      caja.innerHTML = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + HOTELES.svg + "</svg>";
      document.body.appendChild(caja.firstChild);
      listo = true; cercanas();
    };
    document.body.appendChild(s);
  }
  function empezar() {
    medir();
    if (window.ResizeObserver) new ResizeObserver(medir).observe(document.body); else addEventListener("resize", medir);
    if (!window.IntersectionObserver) { franjas.forEach(function (f) { f.cerca = true; }); bajar(); return; }
    var io = new IntersectionObserver(function (vistas) {
      vistas.forEach(function (v) { if (v.isIntersecting) { v.target.cerca = true; io.unobserve(v.target); bajar(); } });
      cercanas();
    }, { rootMargin: "900px 0px" });
    franjas.forEach(function (f) { io.observe(f); });
  }
  if (document.readyState === "complete") empezar(); else addEventListener("load", empezar);
})();
