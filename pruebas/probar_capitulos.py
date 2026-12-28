"""Prueba de las franjas de los capítulos (tarea 11.2): que los edificios no se deformen ni tapen los
textos en ningún ancho, de 320 a 2560 px, en los dos estilos. Deja las capturas de "El mes" y, a 1280 px,
de los cinco capítulos en pruebas/capturas/.

Uso:  python pruebas/probar_capitulos.py             (en Edge)
      python pruebas/probar_capitulos.py --firefox
Código de salida: 0 todo bien; 1 algún fallo.
"""
import sys

from playwright.sync_api import sync_playwright

from navegador import CAPTURAS, ESTILOS, PAGINA, abrir, preparar_salida

ANCHOS = (320, 384, 600, 768, 1024, 1280, 1920, 2560)
REVISAR = """() => {
  const malos = [], e = parseFloat(getComputedStyle(document.querySelector('.capitulo')).getPropertyValue('--e'));
  if (document.documentElement.scrollWidth > document.body.clientWidth) malos.push('desborde horizontal');
  document.querySelectorAll('.capitulo').forEach(f => {
    const cap = f.dataset.cap, caja = f.getBoundingClientRect(), textos = [];
    f.querySelectorAll('h2, p').forEach(t => { const r = document.createRange(); r.selectNodeContents(t); textos.push(...r.getClientRects()); });
    const dibujos = [...f.querySelectorAll('.cap-fila svg')].filter(s => s.getBoundingClientRect().width);
    if (!dibujos.length) malos.push(cap + ': sin edificios');
    dibujos.forEach(s => {
      const r = s.getBoundingClientRect(), w = parseFloat(s.style.getPropertyValue('--w'));
      if (Math.abs(r.width - w * e) > 1 || Math.abs(r.height - 240 * e) > 1) malos.push(cap + ': edificio deformado');
    });
    [f.querySelector('.cap-astro'), ...f.querySelectorAll('.cap-fila use')].forEach(s => {
      const r = s.getBoundingClientRect();
      if (r.width && textos.some(t => t.right > r.left && t.left < r.right && t.bottom > r.top && t.top < r.bottom)) malos.push(cap + ': algo tapa el texto');
    });
    const filas = [...f.querySelectorAll('.cap-fila:not(.cap-fondo) svg')].map(s => s.getBoundingClientRect()).filter(r => r.width);
    if (filas.length && (Math.min(...filas.map(r => r.left)) > caja.left + 1 || Math.max(...filas.map(r => r.right)) < caja.right - 1)) malos.push(cap + ': la fila no llega a los bordes');
  });
  return [...new Set(malos)];
}"""


def main():
    preparar_salida()
    firefox = "--firefox" in sys.argv
    pre, fallos = ("firefox_" if firefox else ""), 0
    with sync_playwright() as p:
        nav = abrir(p, firefox)
        for tema, nombre in ESTILOS:
            pg = nav.new_page(viewport={"width": 320, "height": 900}, reduced_motion="reduce")
            errores = []
            pg.on("pageerror", lambda e: errores.append(str(e)))
            pg.add_init_script(f'try{{localStorage.setItem("tema","{tema}")}}catch(e){{}}')
            pg.goto(PAGINA.as_uri())
            pg.wait_for_function("document.readyState === 'complete'")
            for c in ("dia", "mes", "otros", "archivo", "rust"):      # cada franja se dibuja al acercarse
                pg.evaluate(f"document.getElementById('cap-{c}').scrollIntoView()")
                pg.wait_for_selector(f"#cap-{c} .cap-propio", state="attached", timeout=20000)
            for ancho in ANCHOS:      # la misma página, agrandando la ventana, como quien la estira
                pg.set_viewport_size({"width": ancho, "height": 900})
                pg.wait_for_timeout(500)
                malos = pg.evaluate(REVISAR)
                fallos += len(malos)
                print(("OK   " if not malos else "FALLO") + f" {ancho}px {nombre} {'; '.join(malos)}", flush=True)
                pg.locator("#cap-mes").screenshot(path=str(CAPTURAS / f"{pre}capitulo_mes_{ancho}_{tema}.png"))
                if ancho == 1280:
                    for c in ("dia", "otros", "archivo", "rust"):
                        pg.locator(f"#cap-{c}").screenshot(path=str(CAPTURAS / f"{pre}capitulo_{c}_{ancho}_{tema}.png"))
            fallos += len(errores)
            if errores:
                print("FALLO errores de la página:", errores[:3])
            pg.close()
        nav.close()
    print("RESULTADO: " + ("todo bien" if not fallos else f"{fallos} fallo(s)"))
    sys.exit(1 if fallos else 0)


if __name__ == "__main__":
    main()
