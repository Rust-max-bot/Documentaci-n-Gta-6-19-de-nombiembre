# Plan del proyecto: recuerdo del lanzamiento de GTA 6

> **Plan anterior archivado** el 2026-11-21 en `historial/PLAN_2026-11-21.md` (pasó de 20.000
> bytes; tiene el detalle de la 6.1, de la 9.4 —medidas de carga, A/B/C— y de la 9.3). Antes:
> `historial/PLAN_2026-11-20.md` y los anteriores. Un solo plan desde el 2026-11-16 (pedido de Bruno).

Un recuerdo del 19 de noviembre de 2026, día en que salió GTA 6, por diversión: una página web
con línea de tiempo, tablas y gráficos de Twitch, Kick, YouTube, Google Trends y titulares
(Reddit se midió del 13 al 17 nov y se quitó, 6.9). El estado vivo está en `ESTADO_ACTUAL.md`;
las reglas, en `CLAUDE.md`.

## Cómo se usa este archivo

- Aquí van **las tareas que faltan, las decisiones vigentes y los riesgos**, en corto. El
  detalle va en el commit. Una tarea se marca `[x]` solo hecha **y verificada**; si queda a
  medias, sigue en `[ ]` con el fallo anotado. Códigos `A1`…`A8` y `D1`…`D6`: listas de Bruno.
- Si pasa de 30.000 bytes, se archiva en `historial/` (skill `archivar`).

## Fechas que mandan

- **19 nov 2026, 00:00 de Santiago:** lanzamiento (ya pasó). Medición al minuto 37 hasta el
  22 nov 00:07 UTC.
- **Entre el 20 y el 25 nov:** 6.1, una sola vez (se lanza sola del 21 al 24, ver la tarea).
- **19 dic 2026:** fin de la medición por defecto (`recolector/interruptor.json`). La clave de
  GitHub del despertador de Cloudflare caduca el 31 ene 2027.

## Tareas que faltan

### Fase 11 — Siguiente etapa (ideas de Bruno, 2026-12-22)

El proyecto queda **en pausa**; se retoma con calma, puliendo bien. **Regla de la fase: conservar
lo hecho** (los estilos nuevos se suman o se prueban aparte; no reemplazan sin que Bruno elija).

- [ ] **11.1 Ordenar archivos y quitar redundancias.** Primero una lista (qué es, quién lo usa,
      propuesta: dejar, mover a `historial/` o borrar) y Bruno elige; nada de `datos/`. Candidatos
      vistos, **sin comprobar**: `AUDITORIA_PROMPTS.md` y `REVISION_CLAUDE_MD.md` (revisión ya
      aplicada); `sincronizar_datos.ps1` y `sincronizar_interruptor.bat` (sincronización apagada
      desde el 16 nov); secciones viejas de `ESTADO_ACTUAL.md`; `graphify-out/` al día.
- [ ] **11.2 Pulir la página: más profesional.** Manteniendo las mejoras hechas. Antes, una
      crítica de diseño (Impeccable) para tener una lista concreta; Bruno elige. Incluye la
      sección del análisis de la 4.3 (con opciones de diseño).
- [ ] **11.3 Más color en "Miami 1986"**, con más variedad y sin perder la energía de neón.
      2 a 3 propuestas de paleta con capturas, revisando contraste (que se lea).
- [ ] **11.4 Profundidad o modelos 3D** (idea, a investigar). Probar primero sin librerías (CSS,
      SVG, capas); un 3D real (p. ej. three.js) rompe la decisión "sin librerías" y pesa más en
      el celular (hoy carga en ~3,7 s en uno lento). Un prototipo aparte y Bruno decide.
- [ ] **11.5 Preparar el análisis de GTA 6 en PC** (junto con la Fase 8). Antes del anuncio:
      decidir qué comparar con consolas y que los datos nuevos queden separados de los de
      noviembre; revisar que `analizar.py`, `informe.py` y `excel.py` acepten otra fecha de
      lanzamiento (hoy está fija). Si Bruno quiere seguir también el precio, anotarlo aquí.

### Antes o justo después del lanzamiento

- [ ] **7.4 Cápsula del tiempo.** "Lo que espero" ya está (texto de Bruno, 2026-11-15; diseño
      de cintas de casete, opción C). **Falta "Lo que me pareció"**, después del lanzamiento, en
      `web/capsula.js`. Lo escribe Bruno: Claude no inventa ese contenido.
- [ ] **6.1 Más Google Trends.** **Guardada** el 21 nov 15:41 UTC
      (`datos/trends_extra/2026-11-21T1541Z.json`, las 5 preguntas bien; programa
      `recolector/trends_extra.py`, workflow "Trends extra (6.1)") y **mostrada** (6.8, sección
      `#trends61`; si se repite la consulta, la sección se oculta sola). El despertador la vuelve a
      lanzar el 22, 23 y 24 nov a las 15:41 UTC (y el `schedule` de respaldo), pero ve que ya existe
      y termina sin guardar. Doomsday repetido tras su estreno (Bruno, 2026-12-22):
      `datos/trends_previa/2026-12-22T1828Z.json`; la página la usa para Doomsday y el mes a mes
      (mejor mes de GTA 6: 2,4× el de GTA 5); la semana del lanzamiento sigue con la del 21 nov.
- [ ] **9.11 Skill de animación y forma de administrarlas** (Bruno, 2026-11-17). (a) **Hecho
      (2026-11-17):** instaladas seis skills de `emilkowalski/skills` (MIT): `prototype`,
      `find-animation-opportunities`, `animate`, `choreograph`, `review-animations` y
      `animation-performance` (ver `CLAUDE.md`). (b) **Hecho en parte (2026-11-17, tras un debate entre dos agentes):** interruptor `portada` en `ACTIVAS` (pausa el movimiento continuo; con CPU 4× pasa de 19-38 cuadros largos a 0; probar con `?sin-anim=portada`) y fundido de Titulares al cambiar de página o de día. **Después del 22, con la 9.4:** "Personalizar" y "Ver N más" con cortina y la tabla por grupos completa; la Cápsula y el Álbum, cuando haya fotos. Portada optimizada sin quitar movimiento (2026-11-17, ver `ESTADO_ACTUAL.md`). **Falta además:** una forma sencilla de decidir qué
      elementos animan y cuáles no en TODA la página: hoy `web/animaciones.js` (`ACTIVAS`) cubre
      solo lo de la 9.8 y la 9.9. Siguiente paso: inventario con `find-animation-opportunities` y,
      con lo que elija Bruno, sumar el resto a esa tabla. Se puede enlazar con el "Panel de control".
- [ ] **6.6 Instagram** (Kick ya está hecho; ver "Lo ya hecho"). Parece difícil: la API de Meta
      solo funciona con una cuenta de empresa o creador propia unida a una página de Facebook, y
      la búsqueda por hashtag da pocas publicaciones, no el total, con límite semanal. Si no
      sirve, anotar a mano lo llamativo como evento. Verificar con una consulta real antes de
      afirmar nada.
      **2026-11-16:** formulario de la app de Meta revisado (caso de uso "Administrar mensajes y
      contenido en Instagram", sin portfolio, sin requisitos); no se creó: Bruno lo deja para después.

### Después del lanzamiento

- [x] **9.13 Espectadores de Twitch y Kick que se quedan cortos** (visto el 23 nov; Bruno aprobó
      el arreglo y pidió dejarlo para después). Bruno veía en las webs más gente de la que dice la
      página. Causa, comprobada con datos reales:
      - **Kick (fallo grande):** `KICK_PAGINAS_MAX = 5` (5.000 directos) en `recolector/fuentes.py`.
        En las horas fuertes había más y, como Kick no los entrega ordenados por público, se
        pierden también directos grandes: faltaba hasta un 29 % (19 nov 22:07 UTC: 1.134.624 en
        la página contra 1.573.550 en `kick_ranking`, que lee todos los directos). Con menos de
        5.000 directos coinciden. 121 de 298 mediciones de Kick quedaron cortadas
        (`completo: false`).
      - **Twitch (fallo chico):** `TWITCH_PAGINAS_MAX = 60`; Twitch repite ~800 transmisiones entre
        páginas y se leen ~5.200. El 23 nov a las 13:07 UTC: 389.965 medidos contra 415.031 en
        twitch.tv (un 6 % menos). Todas las mediciones desde el 18 nov 11:07 UTC están cortadas.
      Arreglo aprobado: (1) Kick a 30 páginas; (2) Twitch a ~200 páginas (hoy la medición
      tarda ~20 s; el tope del workflow es 8 min); (3) que el resumen del registro diga "CORTADO"
      si faltaron páginas; (4) en `generar_web.py`, si una medición de Kick quedó cortada y su
      `kick_ranking` está completo, mostrar la cifra del ranking (solo en la página, `datos/` no
      se toca; el máximo de Kick pasaría a 1.573.550, 19 nov 22:07 UTC; los canales con más público
      siguen saliendo de la lista cortada); (5) Twitch hacia atrás no se puede corregir: nota
      corta en la página; (6) probar en una rama con "Probar fuentes" (no guarda nada) comparando
      con twitch.tv en el mismo minuto, y después `probar_pagina.py` y `probar_rebobinar.py`.
      Probado a medias el 23 nov y deshecho (pedido de Bruno): el punto 4 funcionaba.
      **2026-12-03 (Bruno): va antes que la 4.3.** Idea de Bruno sumada: (7) guardar en cada
      medición, junto a la cifra completa, la que habría dado la forma antigua (Twitch: hasta 60
      páginas; Kick: hasta 5 páginas), para medir cuánto se perdía y afinar la 9.14. Ojo: con
      pocos directos las dos dan lo mismo; lo útil para estimar el lanzamiento es cómo se reparte
      el público entre directos grandes y chicos. Agrega un campo a lo que se guarda: confirmar
      el nombre con Bruno antes.
      **Hecho el 2026-12-03 (puntos 1, 2, 3, 4, 6 y 7), unido a `main`:** prueba real (Probar fuentes,
      15:29 UTC): Twitch 137.352 en 11.217 transmisiones, forma antigua 133.963 (2,5 % menos; aún
      hoy se cortaba); Kick completo. Página: 127 de 131 mediciones cortadas de Kick usan el
      ranking (máximo 1.573.550). `/code-review` (3 revisores): sin problemas. (5) Nota en la página:
      hecha el 3 dic. **Comparado con twitch.tv** (3 dic): medición 17:07:35 UTC 160.691 (forma
      antigua 154.930, 14.337 transmisiones, completo); twitch.tv a las 17:09 UTC 167.493. Queda
      un ~4 % menos que la web (antes ~7,5 %). La causa del resto no se sabe (2 minutos de
      diferencia con público subiendo, o algo que la web cuenta y la API no): las cifras de
      Twitch siguen siendo un mínimo. Recordatorio en Google Calendar el 4 dic 14:05 (Chile) para
      una 2.ª comparación, si Bruno quiere.
- [ ] **9.14 Corregir con matemáticas datos que pueden ser imprecisos** (idea de Bruno,
      2026-11-23, para después de la 9.13; investigar antes de hacer nada). **Método elegido por
      Bruno: ajustar una curva** (2026-11-23). Ordenados de más a menos público, los canales de
      Twitch bajan siguiendo una curva bastante regular: ajustarla con las ~5.200 transmisiones
      medidas y calcular lo que sumarían las que faltaron, para estimar las cifras de Twitch
      desde el 18 nov 11:07 UTC (todas cortadas). Ojo: hoy `datos/` guarda solo los 20 canales
      con más público, no la lista completa; ver primero si alcanza o si hay que guardar más
      desde ahora (cambia lo que se guarda: pedir permiso). Para saber cuánto se equivoca,
      comparar con twitch.tv en el mismo minuto a varias horas (el 23 nov 13:07 UTC: 389.965
      medidos, 415.031 en twitch.tv). Resultado: la estimación con su margen de error, marcada
      en la página como estimación (por ejemplo, línea punteada y "estimado"), nunca como medida.
- [ ] **9.15 Horas vistas en total** (idea de Bruno, 2026-11-23; "área bajo la curva"). Público
      de cada medición × el tiempo que cubre (media hora hasta el 22 nov 00:07 UTC, una hora
      después), sumado: "la gente pasó X millones de horas viendo GTA 6 en Twitch y Kick". Por
      día y en total, Twitch y Kick por separado. Se puede calcular con lo ya guardado, pero
      conviene hacerlo después de la 9.13 (Kick completo) y, para Twitch, decir que la cifra es
      un mínimo o usar la estimación de la 9.14. Los huecos (mediciones que fallaron) se dicen,
      no se rellenan en silencio. Encaja en la 4.3; diseño en la página con capturas.

- [ ] **4.3 Análisis de datos (A3).** Datos interesantes: popularidad, visitas, cuánto dura el
      interés, antes y después. Necesita varios días de datos reales. **Sin IA** (Bruno, 2026-11-18): un
      programa normal, como `generar_web.py`, que corre solo con cada medición. En unos días.
      **Filtro de videos sin dolores de cabeza** (Bruno, 2026-11-18): (1) partir siempre de los
      datos crudos de `datos/`, nunca de lo que muestra la página; el filtro es un paso aparte;
      (2) cada resultado dice con qué configuración y marcas de qué fecha se sacó; (3) lo
      importante de YouTube se calcula con todos los videos y con "el de Rust" (si difieren
      mucho, eso es un dato); (4) lo principal, con Twitch y Kick por categoría.
      **Entrevista del 2026-12-03 (Bruno), después de la 9.13.** Pregunta: ¿cuánto duró el
      interés tras el lanzamiento? Por fuente: día más fuerte, **mitad** (día en que cae a la
      mitad) y **estabilidad** (desde el día X, 7 días seguidos dentro de ±15 % de su promedio;
      si aún no alcanza: "parece desde X, falta confirmar"). Cada día, máximo y promedio lado a
      lado, cortado a medianoche de Santiago. Todas las fuentes; primero Twitch y Google Trends,
      luego Kick, YouTube y noticias. Días con huecos: se usan con ⚠; con más de 4 horas sin
      medir, fuera. La corrección por curva (9.14) va después, al lado y marcada como estimación.
      Salida: **primero un informe Markdown en el repo** (tabla + barras de texto + avisos y
      configuración usada), que se rehace con cada medición; a la página, después y con opciones
      de diseño. Riesgo a revisar: Trends es relativo (0–100); ver si días distintos se pueden
      comparar. Segunda etapa: comparar con otros juegos (`twitch_ranking`, `kick_ranking`).
      **Tabla CSV (Bruno, 2026-12-03):** como las líneas de `datos/` no tienen todas la misma forma
      (fuentes que empiezan después, Reddit que se dejó, huecos), `recolector/analizar.py` las
      ordena en `analisis/tabla_horas.csv` (una fila por medición, `;`, se abre en Excel) con una
      columna `_estado` por fuente: ok, hueco, aun no se media, ya no se mide, no tocaba. El
      informe y los gráficos leen solo esa tabla. **Hecha la tabla** (622 filas) y **Trends en una
      sola escala** (columna `trends_encadenado`, estimación; Bruno eligió encadenar): enlaza cada
      medición con las anteriores por sus horas en común. Comprobada contra la serie diaria de 3
      meses de la 6.1: del 10 al 20 nov difiere 0 a 2 puntos (18 nov: 71 contra 79); después del
      21 nov no hay con qué compararla. **Informe hecho** (`analisis/INFORME.md`, con
      `recolector/informe.py`; `analizar.py` rehace tabla e informe): Twitch, Trends y Kick.
      **Corre sola** desde el 3 dic: paso "Rehacer el análisis" en `recolectar.yml`, tras guardar
      la medición, en un commit aparte y con `continue-on-error` (si falla, la medición ya está a
      salvo). **Noticias y tráilers** en el informe (3 dic): noticias, total de titulares nuevos del
      día; tráilers, visitas ganadas por día (fuera el 17 nov: pasó de 4 a 7 tráilers).
      **YouTube** (Bruno eligió "visitas ganadas"): suma de lo que sube cada video seguido entre
      dos mediciones, con todos y con "el de Rust", y la configuración del filtro y las marcas.
      **Paso 4 terminado.** **Segunda etapa hecha** (Bruno eligió "contra lo que se ve todos los
      días"): GTA 6 como veces Just Chatting y veces GTA V, por día, en Twitch (100 directos más
      vistos de cada una) y Kick (cifra completa), con su puesto medio. Sigue: llevar resultados a
      la página (opciones de diseño antes). Idea para después: GTA 5 en 2013 con Trends mensual. **Trends:** 429 cada vez más seguido (5 huecos el 2 dic, 12 el 3 dic);
      no se arregla de inmediato: vigilar unos días antes de tocar el recolector.
- [ ] **7.13 Sección de memes** (pedido de Bruno, 2026-11-15; investigar antes de hacer nada).
      Va con la "búsqueda calmada". A investigar: de dónde salen (imágenes de Reddit ya
      guardadas, Know Your Meme, o memes que Bruno suba como en el álbum); derechos de autor (la
      página es pública: mejor enlazar el original y decir de dónde viene); contenido ofensivo
      (elegirlos, no mostrarlos todos solos); no inventar ("meme del día" solo con fuente).
      Resultado: un plan corto con opciones; después, diseño con capturas.
- [ ] **Búsqueda calmada (antes "Fase 2" del plan original).** Sin mediciones hora a hora:
      completar y contrastar con fuentes que guardan historial, lo que pase la semana siguiente y
      cifras oficiales (ventas). Límite: Trends sí se recupera; Twitch y YouTube no dan el
      pasado (solo terceros o las visitas actuales). Complementa lo medido, no lo reemplaza.
- [ ] **Revisar el peso de `datos/` y guardar menos (después del 22 nov, pedido de Bruno, 2026-11-16).**
      Medido el 16 nov: ~4,6 MB en 97 mediciones, `.git` 41 MB; YouTube es el 72 % (las tres
      búsquedas repiten títulos y miniaturas), Twitch 16 %, titulares 6 %. Antes del 19 no se toca
      el recolector. Después: que YouTube guarde solo lo que cambió y, si el repositorio pasa de
      ~200 MB, un archivo externo (p. ej. Cloudflare R2). Solo afecta a mediciones nuevas.
- [ ] **País e idioma de los canales** (Bruno, 2026-11-16, sin decidir): Twitch y Kick dan el
      idioma, no el país; YouTube da el país del canal (`channels.list`, 1 unidad). Hoy se
      guardan solo 20 canales de Twitch y 10 de Kick. Cambia lo que se guarda: pedir permiso.
- [ ] **Ventas oficiales de GTA 6:** cuando Take-Two las publique, escribirlas en `gta6` de
      `web/lanzamientos.js` (el punto de "Próximamente" se marca solo).

### Fase 10 — Panel de control de videos

Hecha (10.1 a 10.4, unidas a `main` el 18 nov). Detalle en `PANEL_VIDEOS.md` y en
`historial/PLAN_2026-11-20.md` (cómo se revisó cada parte).

### Ideas para después, sin fecha

- [ ] **2.5 TikTok.** Sin acceso oficial para un proyecto personal (la API de investigación es
      solo para instituciones académicas; Creative Center no tiene API y bloquea servidores).
      Probar una consulta real desde el PC y desde GitHub, o anotar lo llamativo a mano.
- [ ] **Clave de Reddit** (en pausa: Reddit se quitó en la 6.9). **Haría falta para volver a medir Reddit:** desde el 17 nov,
      18:37 UTC, Reddit bloquea su RSS público (404/403, también en otros subreddits; antes un
      429). Lo guardado no se pierde. Daría además votos y comentarios. Desde nov 2025 se pide con el formulario
      de soporte para desarrolladores; tarda ~7 días y no está garantizada.
- [ ] **Directos de YouTube: poco probable** (Bruno, 2026-11-18; vio ~1,7 millones de personas
      en directos de GTA 6, pero no se pueden contar limpio). Se haría con `search.list` en vivo
      (100 unidades, 50 directos como mucho) + `concurrentViewers` de `videos.list`. Motivos para
      no hacerlo: YouTube no tiene categoría de juego en su API (solo búsqueda por palabras: cifra
      incompleta y mezclada con otros temas), canales que ocultan sus espectadores, y la cuota
      (ya se usan ~7.500 de 10.000 al día). YouTube Analytics solo da historial del canal propio:
      el pasado no se recupera. Sin probar con una consulta real. La página explica por qué no se
      cuentan (nota de "Espectadores en Twitch y Kick"). **Para el análisis (4.3), Bruno quiere
      datos lo menos contaminados posible:** Twitch y Kick (por categoría del juego).
- [ ] **IA barata para filtrar videos** (Bruno, 2026-11-15): que lea título, descripción y
      etiquetas para decidir si un video es de GTA 6. No Claude, por el costo. Idea (18 nov, para
      después): Gemini, que puede ver el video. Antes, un plan pequeño.
- [ ] **API alfa de Google Trends** (idea de Bruno, 2026-11-16; para después, sin apuro). Google
      abrió una prueba alfa de una API oficial de Trends (developers.google.com/search/apis/trends):
      se pide con un formulario y solo la dan a un grupo limitado; no se sabe si aceptarán a Bruno.
      Da 5 años de datos (la 6.1 pide desde 2013, no cabría), cifras sin escalar a 100, varios
      términos juntos y regiones. **Estado:** Bruno puso el ID de su proyecto de Google Cloud y
      **envió el formulario él mismo el 2026-11-16**. Claude no vio la confirmación (el navegador
      se desconectó): falta saber si responden. La respuesta llegaría al Gmail de Bruno.
      **Si lo aceptan:** conversar con Bruno qué hacer (¿reemplaza el 429 de `trends`? ¿qué
      pasa con la 6.1?) antes de tocar el recolector. No cuenta para el 19 nov.
- [ ] **D6:** quedó cortado en la lista de Bruno ("El miami actual de…"). Bruno pidió ignorarlo
      (2026-11-12): no se pregunta hasta que él lo retome.

### Fase 8 — Segundo lanzamiento: GTA 6 en PC (dormida)

No se empieza hasta que Bruno avise con una confirmación oficial de la versión de PC
(decisión del 2026-11-14). Lo de consolas no se toca: queda como recuerdo.

- [ ] **8.1** Alargar el recolector (`interruptor.json`), renovar la clave de GitHub del
      despertador de Cloudflare y revisar la cuota de YouTube.
- [ ] **8.2 Steam:** jugadores a la vez (API oficial gratis, sin clave), con el número de app
      cuando el juego tenga página. Rockstar Games Launcher y Epic no publican cifras.
- [ ] **8.3 La página:** cuenta regresiva y hora cero del lanzamiento en PC, y "consolas frente
      a PC". Diseño con opciones y capturas.
- [ ] **8.4 Los más vendidos de la historia** (Tetris, Minecraft, GTA V, RDR2…) con cifras al día
      y su fuente. Ojo: el documento de Bruno del 14 nov tenía cifras viejas.

## Lo ya hecho (detalle en `historial/` y `git log`)

- **Fases 0, 1 y 3:** hechas. **Fase 2:** 2.1 a 2.4 y 2.6 a 2.15 (falta 2.5). **Fase 4:** 4.1 y
  4.2 (falta 4.3). **Fase 6:** 6.2 a 6.5, 6.6 Kick, 6.7 Doomsday, 6.8 sección de la 6.1 (guardada el 21 nov), 6.9 quitar Reddit.
- **Fase 7:** 7.1 a 7.3 y 7.5 a 7.12 (7.1 unida a `main` el 21 nov; animaciones sin hacer, solo
  si Bruno las pide: videos que se deslizan, entrada de lo nuevo, destello de récord). **Fase 9:** 9.1, 9.3 (menos alarmas por Google y resumen de huecos en `revisar.py`, 21 nov), 9.4 (optimizar: carga ~5,3 → ~3,7 s en celular lento; recarga automática y enlaces `#sección` que vuelven al lugar, 21 nov; detalle en `historial/PLAN_2026-11-21.md`), 9.5 a 9.10 y 9.12. **Fase 10:** hecha.
- **20 nov:** tres rayas de lanzamiento (Nueva Zelanda, Chile y Miami) en los gráficos de Twitch
  y Trends; README al día.
- Descartado por Bruno: app en el celular; Cloudflare Radar; redes de descarga de PlayStation y
  Xbox; la 9.2 "¿Cuánta gente faltó?"; "qué tan popular es GTA 6 en YouTube".

## Decisiones vigentes

El porqué y las opciones descartadas, en `historial/PLAN_2026-11-21.md`, `historial/PLAN_2026-11-18-3.md` y `historial/PLAN_2026-11-16.md`.

- **Tope de `ESTADO_ACTUAL.md` y `PLAN.md`: 30.000 bytes** (Bruno, 2026-11-24; antes 20.000), para
  trabajar con algo más de margen. Siguen cortos: lo viejo se borra igual (está en `git log`). Se
  aplica con la mejora de la configuración (`REVISION_CLAUDE_MD.md`, cambio G).
- **Fuentes:** Twitch, YouTube y Google Trends (imprescindibles); además Kick, Google Noticias,
  PlayStation y Xbox, ranking de Twitch y Kick, tendencias de YouTube y los 7 videos oficiales de
  GTA VI. Las caídas de Rockstar se anotan a mano en `web/eventos.js`.
- **Medición en pausa desde el 2026-12-22** (Bruno: ya no había nada nuevo que medir). Fue cada
  hora (minuto 7; también al 37 del 17 al 21 nov UTC) hasta el 19 dic, con interruptor manual (el despertador quedó sin horarios el 22 dic, ver `despertador/LEEME.md`); la lanza el despertador de Cloudflare (`despertador/`), no el `schedule`.
- **Datos:** un archivo de texto por día UTC (`datos/AAAA-MM-DD.jsonl`), horas en UTC; si una
  fuente falla, hueco visible, nunca un dato inventado.
- **YouTube:** las tres búsquedas como mucho una vez por hora; visitas en cada turno (~7.500 de
  10.000 unidades diarias).
- **Filtro de videos** (`recolector/filtro_videos.json`, modo `estricto`): título sin hashtags que
  nombra GTA 6 + tema de videojuegos, sin "roblox"; Bruno lo corrige en
  `recolector/marcas_videos.json` (marcados y rescatados, Fase 10). Solo decide qué se muestra.
- **Comparaciones con otros juegos:** solo el arranque, cada cifra con su fuente y plazo, sin
  escenarios inventados.
- **Página:** HTML, CSS y JavaScript sin librerías ni compilación, en GitHub Pages
  (`publicar-pagina.yml`); diseño original inspirado en Miami, estilos 1986 y 2026 y día,
  atardecer y noche (`DISENO_VISUAL.md`). Todo cambio visual: opciones con capturas antes.
- **Hora** automática según el dispositivo (12 h o 24 h). Listas con lo más nuevo arriba;
  gráficos de viejo a nuevo.
- **Opciones elegidas por Bruno:** portada 7.12 A; Twitch y Kick 6.6 B; videos 6.4 A y 6.5 B;
  récords 6.2 A; titulares B; GTA frente a lo más visto 9.7 A; cápsula 7.4 C; copias 7.10 B;
  Próximamente 7.11 C; menú flotante 2.12 B; "¿Qué tan grande es GTA 6?" 6.8 A (apta para celular; las búsquedas de Google van tal cual, sin filtrar: Bruno, 21 nov).
- **Rebobinar (7.1, Bruno, 2026-11-20):** del 18 nov 08:00 al 20 nov 12:00 UTC, una parada por
  medición; diseño "Pulso", números que cuentan y gráficos "La línea avanza". Detalle en `historial/PLAN_2026-11-21.md`.
- **Muchas visitas:** `datos.js` lleva lo necesario al abrir; titulares por día en `web/dias/`.
  Plan B solo si GitHub avisa: Cloudflare Pages.
- **Sincronización del PC** (`sincronizar_interruptor.bat`): **apagada por Bruno el 2026-11-16**.

## Riesgos y avisos vigentes

1. **Lo que no se guarda el 19 nov no se recupera** (espectadores en vivo, visitas de esa hora).
2. **Google Trends es frágil** (429, ~1 de cada 25 mediciones): reintento, serie de 7 días y
   medición a los :37. Respaldo: descargar a mano desde su web.
3. **El "máximo en Google Trends" siempre vale 100:** no sirve como logro sin comparación (6.1).
4. **Peso de los datos:** ~20 a 25 KB por medición; 20 a 35 MB en el mes.
5. **Las ejecuciones programadas solo corren desde `main`**; las claves van en los Secrets de
   GitHub (Twitch, YouTube y Kick), nunca en archivos.
6. **Seguridad (Bruno, 2026-11-17):** clave de YouTube restringida; ruleset "proteger main"
   (solo `deletion` y `non_fast_forward`); "Secret scanning" y "Push protection" activados. Para
   un `--force` autorizado, desactivar el ruleset.
7. **Cloudflare Observability cobra por GB desde el 1 dic 2026** (correo del 20 nov): el plan
   gratuito da 0,5 GB/día; el despertador escribe una línea por turno (muy por debajo). Si se
   llegara al límite, solo se pausan los registros, no el despertador. Registros: 7 días.
