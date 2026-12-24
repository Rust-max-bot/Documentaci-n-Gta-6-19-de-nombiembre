# Estado actual del proyecto

> Estado **vivo** y corto. Las reglas y la forma de trabajo están en `CLAUDE.md`; las tareas,
> decisiones vigentes y riesgos, en `PLAN.md`. Al iniciar una sesión se lee este archivo entero.

## Cómo usar este archivo

- Se actualiza en el mismo commit del paso, solo si cambia el estado, un pendiente o
  "Dónde quedamos". Nada de reglas aquí.
- Corto: "Últimos cambios" guarda unas 8 líneas. Si pasa de 30.000 bytes, se archiva (skill
  `archivar`). Lo anterior al 2026-12-22 está en `historial/ESTADO_2026-12-22.md`.

## Dónde quedamos

*(2026-12-23. Proyecto en pausa. **Fase 11** de `PLAN.md`: 11.1 hecha; 11.2 en marcha.)*

- **Siguiente paso:** Bruno elige qué sigue de la crítica de la 11.2 (26/40): puntos 3 o 5. Lo
  que se vea va con opciones y capturas.
  1. **Hecho (23 dic):** Trends en una sola escala, una barra por día (opción C). Al rebobinar sigue
     la línea por hora con la escala de ese momento.
  2. **Hecho (23 dic):** "Medición terminada" (opción A) y textos en pasado. Sale solo de `activo`
     en `recolector/interruptor.json`: si se enciende, vuelven los de antes.
  3. Capítulos para ordenar la página; ahí entra el análisis (4.3).
  4. **Hecho (23 dic):** contraste (opción A): letras y botones más oscuros con `--t1`, `--t2`, `--t3`,
     `--t-ok` y `--boton` en `web/estilos.css`; barras y dibujos siguen vivos. Falta la portada (va en 5).
  5. Retoques: **hechos (23 dic)** números partidos, filas parejas, tabla y contador en el móvil.
     Faltan la portada, las explicaciones largas, el menú y los gráficos en el móvil.
- **Informe completo** (18 hallazgos): `.impeccable/critique/`, solo en el PC (no va a git). No hay
  `PRODUCT.md` ni `DESIGN.md`; no crearlos sin que lo pida.
- **Falta comprobar:** que el aviso al abrir salte solo en un chat nuevo (a mano funciona).
  `cerrar-chat` no se ha probado con otra IA.
- **Recolección en pausa:** `activo: false` en `recolector/interruptor.json` y despertador de
  Cloudflare sin horarios. Cómo encenderlo: arriba de `despertador/LEEME.md`.
- **Página publicada y al día:**
  <https://rust-max-bot.github.io/Documentaci-n-Gta-6-19-de-nombiembre/>.
- **Análisis (4.3):** `analisis/` (el Excel se rehace con `python recolector/excel.py`). Falta
  llevarlo a la página y que Bruno revise el Excel y sume sus hitos.
- **Visto al probar:** la miniatura del Short `TjY5HC52pBU` da 404 en YouTube y
  `probar_pagina.py` lo cuenta como fallo (se podría marcar en el panel de videos).

## Para trabajar en la página

- **Verla en el PC:** `ver_pagina.bat`. `web/datos.js`, `web/dias/`, `web/version.json` y
  `web/rebobinar.js` los genera `recolector/generar_web.py` (no van a git).
- **Marcar videos:** `panel_videos.bat` (detalle en `PANEL_VIDEOS.md`).
- **Cómo está hecho el rebobinado:** en `historial/ESTADO_2026-12-22.md` y al final de
  `web/app.js`.
- **Animaciones:** se apagan en `ACTIVAS` de `web/animaciones.js`. La revisión automática de
  Impeccable está apagada (a mano: `impeccable detect`).
- **Álbum:** vacío hasta que Bruno suba fotos a `web/album/`.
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
