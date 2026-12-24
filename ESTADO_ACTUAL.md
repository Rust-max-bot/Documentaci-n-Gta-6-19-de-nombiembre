# Estado actual del proyecto

> Estado **vivo** y corto. Las reglas y la forma de trabajo están en `CLAUDE.md`; las tareas,
> decisiones vigentes y riesgos, en `PLAN.md`. Al iniciar una sesión se lee este archivo entero.

## Cómo usar este archivo

- Se actualiza en el mismo commit del paso, solo si cambia el estado, un pendiente o
  "Dónde quedamos". Nada de reglas aquí.
- Corto: "Últimos cambios" guarda unas 8 líneas. Si pasa de 30.000 bytes, se archiva (skill
  `archivar`). Lo anterior al 2026-12-22 está en `historial/ESTADO_2026-12-22.md`.

## Dónde quedamos

*(2026-12-24, al cerrar el chat. Proyecto en pausa. **Fase 11** de `PLAN.md`: 11.1 hecha; 11.2 en
marcha. Todo guardado y publicado; nada a medias.)*

- **Siguiente paso:** preparar la propuesta de **capítulos** (punto 3 de la crítica) **sin tocar la
  página**: el orden de las secciones y 2 o 3 diseños de separador, con capturas a 1280 y 384 px en
  los dos estilos, y que Bruno elija. Se le ofreció al cerrar y no llegó a contestar.
  - Orden propuesto: **El día** (rebobinar, línea de tiempo, resumen), **El mes** (el análisis 4.3
    abre aquí; Twitch/Kick, Trends), **Frente a otros** (comparación, ¿qué tan grande?, Doomsday,
    lanzamientos), **El archivo** (récords, videos, titulares, tabla, servidores) y **Rust**
    (cápsula, álbum, próximamente).
- **De la crítica (26/40), hecho el 23 dic:** 1 Trends (barras por día; al rebobinar sigue la línea
  por hora), 2 "Medición terminada" (sale de `activo` en `recolector/interruptor.json`), 4 contraste
  (`--t1`, `--t2`, `--t3`, `--t-ok` y `--boton` en `web/estilos.css`) y parte del 5.
- **Falta del 5 (después de los capítulos):**
  - portada: en 1986 el lema cae sobre el sol; en el móvil el título pesa poco;
  - explicaciones largas: una frase y el resto plegado en "Cómo se midió";
  - menú: agrupar por capítulos, marcar la sección actual, enlace que se pueda compartir;
  - gráfico de Twitch en el móvil, que sale aplastado;
  - GTA VI en Twitch sale con 45,1 mil (100 directos) y 68.101 (total) a la misma hora.
- **Informe completo** (18 hallazgos): `.impeccable/critique/`, solo en el PC (no va a git). No hay
  `PRODUCT.md` ni `DESIGN.md`; no crearlos sin que lo pida.
- **Pruebas que ya fallaban antes de la 11.2, sin arreglar:** `probar_selector.py` ("Desde cero" no
  trae de vuelta el video marcado) y `probar_marcas.py` (2 fallas: "sin marcas, sale en…").
  `probar_pagina.py` falla solo por la miniatura del Short `TjY5HC52pBU` (404 en YouTube; se
  podría marcar en el panel de videos).
- **Sin respuesta de Bruno:** añadir a `CLAUDE.md` «en Windows, correr Python con `-X utf8`» (sin
  eso, con `-I` falla al imprimir flechas o emojis) y sacar del grafo el Excel convertido.
- **Visto:** en el PC está Graphify 0.9.132 (`CLAUDE.md` dice 0.9.111) y en Git Bash `python` abre
  3.14 (dice 3.15). `CLAUDE.md` no se cambió.
- `cerrar-chat` no se ha probado con otra IA.
- **Recolección en pausa:** `activo: false` en `recolector/interruptor.json` y despertador de
  Cloudflare sin horarios. Cómo encenderlo: arriba de `despertador/LEEME.md`.
- **Página publicada y al día:**
  <https://rust-max-bot.github.io/Documentaci-n-Gta-6-19-de-nombiembre/>.
- **Análisis (4.3):** `analisis/` (el Excel se rehace con `python recolector/excel.py`). Falta
  llevarlo a la página y que Bruno revise el Excel y sume sus hitos.

## Para trabajar en la página

- **Verla en el PC:** `ver_pagina.bat`. `web/datos.js`, `web/dias/`, `web/version.json` y
  `web/rebobinar.js` los genera `recolector/generar_web.py` (no van a git).
- **Marcar videos:** `panel_videos.bat` (detalle en `PANEL_VIDEOS.md`).
- **Cómo está hecho el rebobinado:** en `historial/ESTADO_2026-12-22.md` y al final de
  `web/app.js`.
- **Animaciones:** se apagan en `ACTIVAS` de `web/animaciones.js`. La revisión automática de
  Impeccable está apagada (a mano: `impeccable detect`).
- **Álbum:** vacío y oculto hasta que Bruno suba fotos a `web/album/`.
- Qué tiene la página, sección por sección: `README.md`.

## Pendiente de Bruno

- "Lo que me pareció" en `web/capsula.js` (tarea 7.4).
- Si quiere: borrar en GitHub la ejecución fallida 43541223135 de "Publicar página" y pedir a
  soporte que borre la referencia del PR #1.
- Correo en los commits de unión hechos desde la web: Bruno lo dejó para después (2026-11-13);
  no volver a proponerlo.
- Configurar Impeccable para este proyecto (para después).

## Últimos cambios

- 2026-12-23: siete retoques de maquetación (números partidos, filas parejas, tabla en el móvil).
- 2026-12-23: letras y botones con contraste suficiente en los dos estilos.
- 2026-12-23: Trends por día en una sola escala y página en modo "medición terminada".
- 2026-12-22: grafo de Graphify releído entero con IA (forzado con permiso de Bruno). Queda a
  medias el Excel convertido: otro `--update` con IA lo relee (unos 300.000 tokens).
- 2026-12-22: skill `cerrar-chat` para pasar el trabajo a otro chat, aviso al abrir el chat y `AGENTS.md`.
- 2026-12-22: 11.1, archivos ordenados (revisión de la configuración a `historial/`; fuera la
  sincronización del PC y la prueba de Kick; 8 ramas viejas borradas).
- 2026-12-22: recolección en pausa, última consulta de Doomsday en la página y primera versión
  del Excel.
