# Estado actual del proyecto

> Estado **vivo** y corto. Las reglas y la forma de trabajo están en `CLAUDE.md`; las tareas,
> decisiones vigentes y riesgos, en `PLAN.md`. Al iniciar una sesión se lee este archivo entero.

## Cómo usar este archivo

- Se actualiza en el mismo commit del paso, solo si cambia el estado, un pendiente o
  "Dónde quedamos". Nada de reglas aquí.
- Corto: "Últimos cambios" guarda unas 8 líneas. Si pasa de 30.000 bytes, se archiva (skill
  `archivar`). Lo anterior al 2026-12-22 está en `historial/ESTADO_2026-12-22.md`.

## Dónde quedamos

*(2026-12-22. Proyecto en pausa. Sigue la **Fase 11** de `PLAN.md`: 11.1 hecha.)*

- **Siguiente paso:** hacer la 11.2, la crítica de diseño de `web/index.html` con Impeccable
  (`/impeccable critique web/index.html`) y darle a Bruno una lista corta para que elija, sin
  tocar la página. Impeccable ya está actualizado (4.13.20). La crítica se empezó y se cortó al
  sacar las capturas: no hay resultados todavía. No hay `PRODUCT.md` ni `DESIGN.md`.

- **Recolección en pausa:** `activo: false` en `recolector/interruptor.json` y despertador de
  Cloudflare sin horarios. Cómo encenderlo: arriba de `despertador/LEEME.md`.
- **Página publicada y al día:**
  <https://rust-max-bot.github.io/Documentaci-n-Gta-6-19-de-nombiembre/>. Doomsday y el mes a
  mes usan la consulta del 22 dic; la semana del lanzamiento, la del 21 nov.
- **Análisis (4.3):** `analisis/INFORME.md`, `tabla_horas.csv` y `analisis_gta6.xlsx`
  (se rehace a mano: `python recolector/excel.py`). Falta llevarlo a la página (opciones de
  diseño antes) y que Bruno revise el Excel y sume sus hitos.
- **Visto al probar:** la miniatura de un Short (`TjY5HC52pBU`) da 404 en YouTube y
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

- 2026-12-22: skill `cerrar-chat` para pasar el trabajo a otro chat, aviso al abrir el chat y `AGENTS.md`.
- 2026-12-22: 11.1, archivos ordenados (revisión de la configuración a `historial/`; fuera la
  sincronización del PC y la prueba de Kick; 8 ramas viejas borradas).
- 2026-12-22: recolección en pausa, última consulta de Doomsday en la página y primera versión
  del Excel.
