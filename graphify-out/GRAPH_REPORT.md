# Graph Report - Documentación Gta 6  (2026-12-28)

## Corpus Check
- 96 files · ~460,880 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 45 file(s) not represented in the graph (top: .jsonl 39, (none) 3, .bat 2)
- WARNING: 45 of 146 files seen (31%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1647 nodes · 2964 edges · 117 communities (107 shown, 10 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 235 edges (avg confidence: 0.88)
- Token cost: 1,262,837 input · 0 output

## Graph Freshness
- Built from commit: `28c73355`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Dibujo de la portada
- Panel de videos y publicación
- validar.py
- Excel: hojas y datos
- Página: app.js principal
- Informe y Excel (código)
- steps
- Auditoría de instrucciones
- Workflow Probar fuentes
- Publicar marcas y servidor del panel
- Pruebas de la página y del despertador
- Récords y cifras en página
- Análisis de datos
- Generar la web
- Plan de trabajo 13 nov
- Decisiones vigentes y despertador
- Página: secciones e íconos
- pintarVista
- Dibujos y cuadros animados
- Reglas para Claude y guardado
- Formato de datos e informe
- Red y prueba de fuentes
- Plan vigente: análisis y espectadores
- fuentes.py
- Workflow Publicar página
- Marcas de videos (código)
- Estado actual del proyecto
- dia
- Medir la carga
- Plan 16 nov: medición
- Servidor del panel
- probar-fuentes.yml
- convertir
- trends_extra.py
- ir
- Carga de la página
- Prueba de recarga
- Para cualquier IA que trabaje en este proyecto
- Estilos Miami
- Workflow Trends extra
- Control de videos (plan viejo)
- Plan 21 nov: tareas
- Plan de trabajo
- Prueba del rebobinado
- pintar
- Recolector principal
- Tarjeta para compartir
- Filtro de videos del visitante
- Duración del interés
- Diseño visual: reglas
- Plan 21 nov: archivado
- Plan 17 nov
- Plan 17 nov (2)
- Plan de trabajo 16 nov
- previa
- Prueba del panel
- Lista de videos del panel
- Plan del panel de videos
- Prueba de saltos
- Trabajo en la nube
- Animaciones
- Plan archivado 2026-11-16 (superado)
- trends-extra.yml
- worker.js
- Reglas de los datos
- Fase 11 e Impeccable
- Plan 17 nov: alarmas Google
- Plan 18 nov
- recolectar.yml
- Riesgos vigentes
- Recolector: documentación
- Fichas y contadores
- Claves de Twitch y YouTube
- Preparar la nube
- Excel: contexto y gráficos
- Plan 18 nov (2)
- Plan 18 nov (3)
- Plan 20 nov
- probar_marcas.py
- poner
- Auditoría de prompts
- Estado 13 nov
- Plan 18 nov: hora cero
- 4. Los dos estilos
- youtube_es
- pasa_filtro
- Reglas de GitHub
- Reglas de la página
- capitulos.js
- gota
- Plan de trabajo
- Plan 20 nov: carga y selector
- Despertador del recolector (Cloudflare)
- publicar-pagina.yml
- Escena Miami actual
- Marcas de videos (marcas_videos.json)
- Página recuerdo del lanzamiento de GTA 6 (línea de tiempo, tablas y gráficos)
- Cápsula del tiempo
- Álbum: instrucciones
- Álbum: sección y cuidados
- Icono de la página
- Línea de estado git
- Estado 17 nov: Kick
- Recarga sola de la página
- Próximamente y Steam
- Estado 17 nov: animaciones
- Comparar lanzamientos
- Skill archivar
- Instrucción Graphify
- hacer_compartir.py
- env
- Formato de cada línea (datos/AAAA-MM-DD.jsonl, horas UTC)
- kick_ranking
- Worker de Cloudflare despertador-recolector
- on
- _datos_video

## God Nodes (most connected - your core abstractions)
1. `web/index.html (página del recuerdo)` - 28 edges
2. `Hoteles` - 26 edges
3. `dia()` - 25 edges
4. `pintar()` - 25 edges
5. `Decisiones vigentes` - 22 edges
6. `pintarRecords()` - 21 edges
7. `convertir()` - 20 edges
8. `limpio()` - 19 edges
9. `Dibujo` - 19 edges
10. `abrir()` - 19 edges

## Surprising Connections (you probably didn't know these)
- `Pendiente` --references--> `partes()`  [INFERRED]
  historial/ESTADO_2026-11-17.md → web/app.js
- `Fase 1 — Recolector funcionando (lo más importante)` --references--> `compacto()`  [INFERRED]
  historial/PLAN_DE_TRABAJO_2026-11-13.md → web/app.js
- `Partes (cada una termina usable y verificada, nunca a medias)` --references--> `pasa_filtro()`  [INFERRED]
  PANEL_VIDEOS.md → recolector/generar_web.py
- `Antes o justo después del lanzamiento` --references--> `gota()`  [INFERRED]
  historial/PLAN_2026-11-17.md → web/app.js
- `Antes o justo después del lanzamiento` --references--> `gota()`  [INFERRED]
  historial/PLAN_2026-11-18-2.md → web/app.js

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Avisos automáticos de guardado y relevo** — claude_estado_git_sh, claude_revisar_guardado_sh, claude_aviso_inicio_sh, claude_guardado_al_terminar_paso [EXTRACTED 1.00]
- **Creación y guardado seguro de claves de API** — guia_claves_clave_twitch, guia_claves_clave_youtube, guia_claves_github_secrets [EXTRACTED 1.00]
- **Filtrado de videos (Fase 10)** — panel_videos_filtro_automatico, panel_videos_marcas_videos, panel_videos_configuraciones, panel_videos_rescatar_videos, panel_videos_selector_visitante [EXTRACTED 1.00]
- **Fuentes de datos que mide el recolector** — plan_fuente_twitch, plan_fuente_youtube, plan_fuente_google_trends, plan_fuente_kick, plan_fuente_titulares, plan_fuente_estado_servidores [EXTRACTED 1.00]
- **Fuentes que miden el interés por GTA 6** — graphify_out_converted_analisis_gta6_6c54c048_twitch_espectadores, graphify_out_converted_analisis_gta6_6c54c048_kick_espectadores_completo, graphify_out_converted_analisis_gta6_6c54c048_trends_encadenado, graphify_out_converted_analisis_gta6_6c54c048_noticias_nuevas, graphify_out_converted_analisis_gta6_6c54c048_trailers_visitas, graphify_out_converted_analisis_gta6_6c54c048_youtube_ganadas, graphify_out_converted_analisis_gta6_6c54c048_reddit_nuevas [EXTRACTED 1.00]
- **Cadena de recolección (según el plan del 13 nov)** — historial_plan_de_trabajo_2026_11_13_despertador_ejecucion, historial_plan_de_trabajo_2026_11_13_recolector, historial_plan_de_trabajo_2026_11_13_datos_archivos_por_dia, historial_plan_de_trabajo_2026_11_13_interruptor_periodo [EXTRACTED 1.00]
- **Mejora de la configuración de Claude Code (nov 2026, archivada)** — historial_auditoria_prompts_auditoria_instrucciones, historial_revision_claude_md_tandas_entregas_cortas, historial_revision_claude_md_reglas_por_carpeta, historial_revision_claude_md_skill_archivar, historial_revision_claude_md_bloqueos_permissions_deny [EXTRACTED 1.00]
- **Línea de tiempo de la medición** — graphify_out_converted_analisis_gta6_6c54c048_inicio_medicion, graphify_out_converted_analisis_gta6_6c54c048_salida_nueva_zelanda, graphify_out_converted_analisis_gta6_6c54c048_salida_chile_miami, graphify_out_converted_analisis_gta6_6c54c048_estreno_doomsday, graphify_out_converted_analisis_gta6_6c54c048_ultimo_dia [EXTRACTED 1.00]
- **Seis portadas: estilos por momento del día** — diseno_visual_estilo_miami_1986, diseno_visual_estilo_miami_2026, diseno_visual_dia_atardecer_noche, diseno_visual_hoteles_portada [EXTRACTED 1.00]
- **Fuentes de datos anunciadas en la tarjeta** — web_compartir_twitch, web_compartir_kick, web_compartir_youtube, web_compartir_google_trends [EXTRACTED 1.00]
- **Defensas (archivadas) ante bloqueos de Google** — historial_plan_2026_11_16_riesgo_trends, historial_plan_2026_11_16_trends_extra, historial_plan_2026_11_18_reintento_noticias, historial_plan_2026_11_21_resumen_huecos [INFERRED 0.75]
- **Evolución (archivada) del filtrado de videos: filtro, panel, marcas y selector** — historial_plan_2026_11_16_filtro_videos, historial_plan_2026_11_18_2_panel_motivos, historial_plan_2026_11_18_3_marcas_videos, historial_plan_2026_11_20_selector_visitante [INFERRED 0.85]
- **Avisos que limitan comparar los datos en el tiempo** — graphify_out_converted_analisis_gta6_6c54c048_cambio_conteo_3dic, graphify_out_converted_analisis_gta6_6c54c048_trends_429, graphify_out_converted_analisis_gta6_6c54c048_bloqueo_reddit, graphify_out_converted_analisis_gta6_6c54c048_estados_medicion, graphify_out_converted_analisis_gta6_6c54c048_trends_interes [INFERRED 0.85]
- **Sunset beach scene composition** — web_icono_striped_sunset_sun, web_icono_palm_silhouette, web_icono_turquoise_sea [INFERRED 0.85]
- **Cadena de recolección y publicación** — despertador_leeme_worker_despertador_recolector, recolector_leeme_formato_linea_jsonl, recolector_leeme_de_datos_a_la_pagina, readme_cadena_publicacion [INFERRED 0.95]

## Communities (117 total, 10 thin omitted)

### Community 0 - "Dibujo de la portada"
Cohesion: 0.05
Nodes (37): atlantis(), banda80(), bisel(), brisa26(), costillas(), cubos(), curva80(), jardin() (+29 more)

### Community 1 - "Panel de videos y publicación"
Cohesion: 0.11
Nodes (36): Filtros por estado, lugar y tipo del panel, Lista de videos del panel (#lista, #avisos), Panel de videos (panel/index.html), api(), aviso(), bien(), cambiado(), cambios() (+28 more)

### Community 2 - "validar.py"
Cohesion: 0.23
Nodes (19): comprobar(), comprobar_serie(), a_fecha(), es_entero(), es_iso(), exigir(), _kick(), _kick_ranking() (+11 more)

### Community 3 - "Excel: hojas y datos"
Cohesion: 0.07
Nodes (55): Nominaciones de GTA 6 a los BAFTA Games Awards 2027, Banda sonora de GTA 6: número uno en Billboard 200, Suspensiones en Xbox por un logro de GTA 6, 17 nov: Reddit bloquea su RSS y se deja de medir, 3 dic: Twitch y Kick pasan a contar todos los directos, GTA 6 en televisores Samsung vía Xbox Cloud Gaming, Edición física sin disco (código en caja), Página de estado de Rockstar: todos los servicios funcionando (14 y 17 nov) (+47 more)

### Community 4 - "Página: app.js principal"
Cohesion: 0.09
Nodes (27): abrir(), activar(), cargar(), cargarScript(), contar(), desdeSalida(), diaUTC(), duracion() (+19 more)

### Community 5 - "Informe y Excel (código)"
Cohesion: 0.06
Nodes (34): Fase 8: segundo lanzamiento, GTA 6 en PC (dormida), 11.5 Preparar el análisis de GTA 6 en PC, cabecera(), eventos_web(), grafico(), main(), resumen_diario(), faltan() (+26 more)

### Community 6 - "steps"
Cohesion: 0.18
Nodes (11): jobs, recolectar, runs-on, steps, timeout-minutes, continue-on-error, id, if (+3 more)

### Community 7 - "Auditoría de instrucciones"
Cohesion: 0.05
Nodes (37): Auditoría de instrucciones de Claude Code (archivada, 2026-11-24), Hallazgo: choque entre tandas y memoria de pasos cortos, Hallazgo: 'usar Graphify siempre' provoca uso de más, Hallazgo: dos copias distintas de Impeccable, Hallazgo: falta la skill improve-animations, Hallazgo: prototype y review-animations solo las lanza Bruno, Aviso: tono imperativo del plugin superpowers, 6.7 GTA 6 frente a Avengers: Doomsday (consulta previa de Trends) (+29 more)

### Community 8 - "Workflow Probar fuentes"
Cohesion: 0.11
Nodes (22): KICK_CLIENT_ID, KICK_CLIENT_SECRET, TWITCH_CLIENT_ID, TWITCH_CLIENT_SECRET, YOUTUBE_API_KEY, jobs, probar, trends_extra (+14 more)

### Community 9 - "Publicar marcas y servidor del panel"
Cohesion: 0.13
Nodes (20): conocidos(), contenido_completo(), descartar_borrador(), git(), guardar_borrador(), leer_borrador(), NoSePudo, por_subir() (+12 more)

### Community 10 - "Pruebas de la página y del despertador"
Cohesion: 0.31
Nodes (5): Verificar de verdad con Playwright (1280 y 384 px, dos estilos), Miniatura de un Short de YouTube da 404 y probar_pagina.py la cuenta como fallo, Pruebas de la página y del despertador, main(), recorrer()

### Community 11 - "Récords y cifras en página"
Cohesion: 0.12
Nodes (28): armar(), barrasKick(), cuenta(), juego(), cifra(), cinta(), compacto(), contenido() (+20 more)

### Community 12 - "Análisis de datos"
Cohesion: 0.16
Nodes (12): a_csv(), comparar(), estados(), fila(), main(), pct(), si_no(), tabla() (+4 more)

### Community 13 - "Generar la web"
Cohesion: 0.12
Nodes (16): ver_pagina.bat (ver la página en Windows), abortar(), comprobar(), comprobar_extra(), comprobar_rebobinado(), elegir_con_extra(), escribir(), leer_album() (+8 more)

### Community 14 - "Plan de trabajo 13 nov"
Cohesion: 0.08
Nodes (25): Despertador de Cloudflare lanza el recolector (13 nov), Estado archivado del 2026-11-13, Reddit guardado por RSS (13 nov, luego quitado), Repositorio listo para sesiones en la nube, 6.9 Reddit quitado de la página y del recolector, 6.8 Sección '¿Qué tan grande es GTA 6?' (trends61), 1.4 Ejecución programada y despertador de Cloudflare, Fase 6: más Trends, logros y comparaciones (+17 more)

### Community 15 - "Decisiones vigentes y despertador"
Cohesion: 0.11
Nodes (19): Comparaciones con otros juegos: solo el arranque, con fuente y plazo, Datos en un archivo de texto por día UTC (datos/AAAA-MM-DD.jsonl), Decisiones vigentes, Diseño Miami con estilos 1986 y 2026 y día, atardecer y noche, Si una fuente falla: hueco visible, nunca un dato inventado, Filtro de videos estricto con marcas de Bruno; solo decide qué se muestra, Medición cada hora (minuto 7; también al 37 del 17 al 21 nov), Fuente estado de servidores (PlayStation y Xbox) (+11 more)

### Community 16 - "Página: secciones e íconos"
Cohesion: 0.10
Nodes (26): Diseño de GTA 6 frente a Avengers: Doomsday (frase y dos barras), Eje de horas adaptable de los gráficos, Diseño de GTA frente a lo más visto (recuadro GTA VI), Celebración de la hora cero (fuegos y reflectores), Línea de tiempo agrupada por día con filtros, Tarjetas de videos y Shorts de altura fija, Vidrio y neón en fichas y menú, Aviso de datos de ejemplo (#aviso-ejemplo) (+18 more)

### Community 17 - "pintarVista"
Cohesion: 0.15
Nodes (15): Cómo usar este archivo, Dónde quedamos, Estado actual del proyecto, Pendiente, Últimos cambios, ahora(), fraseTrends(), lineaDeTiempo() (+7 more)

### Community 18 - "Dibujos y cuadros animados"
Cohesion: 0.16
Nodes (16): aPantalla(), clave(), conLetras(), cuadro(), cuadrosImagen(), dibujar(), dibujarHistoria(), dibujarSemana() (+8 more)

### Community 19 - "Reglas para Claude y guardado"
Cohesion: 0.09
Nodes (19): Archivar ESTADO_ACTUAL.md o PLAN.md al pasar de 30.000 bytes en historial/, Cambiar de chat con la skill cerrar-chat, Cómo comunicarse con Bruno (español, simple, honesto, una pregunta a la vez), .gitattributes fuerza LF en los .sh, Graphify (graphifyy 0.9.111; grafo en graphify-out/ subido a git), Guardado al terminar cada paso (actualizar estado, commit en español, pull --rebase y push sin --force), revisar-guardado.sh script, Instrucciones para Claude (CLAUDE.md) (+11 more)

### Community 20 - "Formato de datos e informe"
Cohesion: 0.27
Nodes (12): Criterios del informe (día fuerte, cayó a la mitad, se estabilizó), Errores 429 de Google Trends desde el 3 dic, Lectura parcial de directos de Twitch hasta el 3 dic, Titulares nuevos por día (máximo 271 el 18 nov), Máximo en Kick: 1.573.550 espectadores el 19 nov, Máximo en Twitch: 3.189.635 espectadores el 18 nov, GTA 6 en veces Just Chatting y veces GTA V, analisis/tabla_horas.csv (tabla por hora) (+4 more)

### Community 21 - "Red y prueba de fuentes"
Cohesion: 0.11
Nodes (6): pedir(), prueba(), a_iso(), Falla, pedir(), pedir_json()

### Community 22 - "Plan vigente: análisis y espectadores"
Cohesion: 0.11
Nodes (21): Seguir las tareas de PLAN.md en orden ([x] solo si verificada), Análisis 4.3 en analisis/ (Excel con excel.py); falta llevarlo a la página, Reddit quitado: bloquea su RSS público; volver requeriría una clave, Directos de YouTube: poco probable contarlos, Fase 10: panel de control de videos (hecha), Búsqueda calmada: historial y cifras oficiales, Fechas que mandan (lanzamiento, fin de medición, caducidad de la clave del despertador), IA barata para filtrar videos (idea, no Claude por costo) (+13 more)

### Community 23 - "fuentes.py"
Cohesion: 0.15
Nodes (9): _cabeceras_twitch(), _fotos_de_perfil(), noticias(), playstation(), _serie_trends(), trends(), _Trends429, twitch() (+1 more)

### Community 24 - "Workflow Publicar página"
Cohesion: 0.10
Nodes (21): name, url, jobs, preparar, publicar, runs-on, steps, timeout-minutes (+13 more)

### Community 25 - "Marcas de videos (código)"
Cohesion: 0.16
Nodes (10): _codigo(), _configuraciones(), desconocidos(), _fecha(), leer(), leer_todo(), MarcasMal, sin_repetidos() (+2 more)

### Community 26 - "Estado actual del proyecto"
Cohesion: 0.40
Nodes (4): Cómo usar este archivo, Estado actual del proyecto, Pendiente, Últimos cambios

### Community 27 - "dia"
Cohesion: 0.12
Nodes (25): clase(), dia(), estado(), estadoRev(), filaRockstar(), grafico(), barras(), mover() (+17 more)

### Community 28 - "Medir la carga"
Cohesion: 0.15
Nodes (5): copiar_web(), _Cuerpo, main(), medir_una(), Servidor

### Community 29 - "Plan 16 nov: medición"
Cohesion: 0.12
Nodes (16): 10. Criterios para saber si salió bien, 1. Qué es esto, 2. Decisiones ya tomadas, 3. Qué se descartó y por qué, 4. Fases del proyecto, 5. Qué se mide en cada fuente, 6. Riesgos conocidos, 7. Decisiones pendientes (+8 more)

### Community 30 - "Servidor del panel"
Cohesion: 0.17
Nodes (4): arrancar(), main(), Panel, Servidor local protegido del panel (127.0.0.1 y clave al azar)

### Community 31 - "probar-fuentes.yml"
Cohesion: 0.18
Nodes (10): solo_trends_extra, name, on, workflow_dispatch, permissions, contents, default, description (+2 more)

### Community 32 - "convertir"
Cohesion: 0.11
Nodes (13): armar_comparacion(), convertir(), armado(), elegir_videos(), estado_servidor(), fallo_fuente(), gta_visibles(), hora_de_medicion() (+5 more)

### Community 33 - "trends_extra.py"
Cohesion: 0.19
Nodes (9): abortar(), main(), paises(), preguntar(), relacionadas(), serie(), Trends, widget() (+1 more)

### Community 34 - "ir"
Cohesion: 0.12
Nodes (25): 8. Dónde está cada cosa (por si quien ayuda puede leer código), abrirMenu(), alMover(), alSalir(), auto(), cuenta(), destino(), empezar() (+17 more)

### Community 35 - "Carga de la página"
Cohesion: 0.17
Nodes (8): Estado de Rockstar anotado a mano (puntos sobre línea punteada), Caídas de Rockstar anotadas a mano en web/eventos.js, Anotar ventas oficiales de GTA 6 en web/lanzamientos.js, Carga de scripts (datos-ejemplo.js, datos.js, eventos.js, app.js y otros), Sección otros lanzamientos (#lanzamientos), Sección estado de servidores (#servidores), horaDeMiami(), sol()

### Community 36 - "Prueba de recarga"
Cohesion: 0.23
Nodes (6): Callado, caso(), ignorable(), ir(), main(), Servidor

### Community 37 - "Para cualquier IA que trabaje en este proyecto"
Cohesion: 0.40
Nodes (4): Para cualquier IA que trabaje en este proyecto, Hook SessionStart .claude/hooks/aviso-inicio.sh, cuando(), aviso-inicio.sh script

### Community 38 - "Estilos Miami"
Cohesion: 0.23
Nodes (10): Cambio de estilo con cortina diagonal, Día, atardecer y noche según la hora real de Miami, Estilo Miami 1986 (neón retro synthwave), Estilo Miami 2026 (atardecer tropical luminoso), Nueve hoteles propios de la portada, Aviso legal de proyecto de fans no afiliado, Estilos visuales Miami 1986 y Miami 2026, Recuerdo del lanzamiento de GTA 6 (19 nov 2026) (+2 more)

### Community 39 - "Workflow Trends extra"
Cohesion: 0.17
Nodes (12): jobs, trends_extra, id, if, name, run, uses, with (+4 more)

### Community 40 - "Control de videos (plan viejo)"
Cohesion: 0.18
Nodes (8): Separar videos y Shorts de YouTube, Idea: panel de control de videos, Kick en GTA frente a lo más visto (kick_ranking), Panel para clasificar videos por motivos, Plan archivado 2026-11-18, segunda copia (superado), Fase 10: panel de control de videos (10.1 a 10.4), Marcas de videos en recolector/marcas_videos.json, Plan archivado 2026-11-18, tercera copia (superado)

### Community 41 - "Plan 21 nov: tareas"
Cohesion: 0.17
Nodes (11): Cómo se usa este archivo, Decisiones vigentes, Después del lanzamiento, Fase 10 — Panel de control de videos, Fase 8 — Segundo lanzamiento: GTA 6 en PC (dormida), Fechas que mandan, Ideas para después, sin fecha, Lo ya hecho (detalle en `historial/` y `git log`) (+3 more)

### Community 42 - "Plan de trabajo"
Cohesion: 0.12
Nodes (13): Fase 6 — Ideas nuevas de Bruno: más estadísticas, logros y comparaciones, Avisos para Bruno (cosas donde su idea tiene un límite o un fallo), Fase 2 — Mejoras rápidas (lo que queda), Fase 4 — Mejoras largas (lo que queda), Fase 5 — Lo que ya estaba acordado para después del lanzamiento, Fase 6 — Ideas nuevas de Bruno: más estadísticas, logros y comparaciones, Fase 7 — Ideas para que la página sea memorable, Fechas que mandan (+5 more)

### Community 44 - "pintar"
Cohesion: 0.20
Nodes (11): deSantiago(), desfase(), hace(), nombreDia(), numeros(), pintar(), pintarFiltro(), pintarPaginas() (+3 more)

### Community 45 - "Recolector principal"
Cohesion: 0.30
Nodes (7): abortar(), _cortado(), leer_estado(), leer_interruptor(), main(), mensaje_seguro(), resumen()

### Community 46 - "Tarjeta para compartir"
Cohesion: 0.18
Nodes (11): compartir.jpg: tarjeta para compartir la página, El día que salió GTA 6 (lema), 19 NOV 2026 (fecha del lanzamiento), Google Trends (fuente anunciada), Registro hora a hora, Kick (fuente anunciada), Mitad derecha: atardecer de colores (estilo Miami 2026), Mitad izquierda: noche neón synthwave (estilo Miami 1986) (+3 more)

### Community 47 - "Filtro de videos del visitante"
Cohesion: 0.20
Nodes (5): lista(), montarUI(), alertaSin(), elegir(), oculto()

### Community 48 - "Duración del interés"
Cohesion: 0.17
Nodes (11): ¿Cuánto duró el interés por GTA 6?, Google Trends: interés por "GTA 6" (estimación en una sola escala), Kick: espectadores de GTA 6, Kick: GTA 6 frente a Just Chatting y GTA V (promedio del día), Noticias: titulares nuevos de "GTA 6" en Google Noticias, Pendiente, Segunda etapa: GTA 6 contra lo que se ve todos los días, Tráilers oficiales de Rockstar: visitas ganadas por día (+3 more)

### Community 49 - "Diseño visual: reglas"
Cohesion: 0.18
Nodes (9): 1. Qué es la página, 2. Reglas que cualquier sugerencia tiene que respetar, 3. Estructura de la página, de arriba abajo, 5. Día, atardecer y noche, 6. La "hora cero" (el momento del lanzamiento), 7. Letras, colores y medidas, 9. Cómo pedir sugerencias a otra IA, Diseño visual de la página (+1 more)

### Community 50 - "Plan 21 nov: archivado"
Cohesion: 0.18
Nodes (9): Riesgo: Google Trends es la fuente más frágil, Consulta única de más Google Trends (6.1), 6.8 Diseño de la sección con lo de la 6.1, 7.1 Rebobinar el lanzamiento (pendiente al 17 nov), Aviso: cobro de Cloudflare Observability por GB, Plan archivado 2026-11-21 (superado), 7.1 Rebobinar el lanzamiento con diseño Pulso, Recarga automática que vuelve a la sección (+1 more)

### Community 51 - "Plan 17 nov"
Cohesion: 0.12
Nodes (15): Antes o justo después del lanzamiento, Cómo se usa este archivo, Datos y recolección, Decisiones vigentes, Después del lanzamiento, Estructura de carpetas, Fase 8 — Segundo lanzamiento: GTA 6 en PC (dormida), Fechas que mandan (+7 more)

### Community 52 - "Plan 17 nov (2)"
Cohesion: 0.18
Nodes (10): Cómo se usa este archivo, Datos y recolección, Decisiones vigentes, Estructura de carpetas, Fechas que mandan, Lo ya hecho (detalle en `historial/PLAN_2026-11-17.md` y en `git log`), Plan del proyecto: recuerdo del lanzamiento de GTA 6, Página (+2 more)

### Community 53 - "Plan de trabajo 16 nov"
Cohesion: 0.12
Nodes (13): Avisos para Bruno (cosas donde su idea tiene un límite o un fallo), Fase 2 — Mejoras rápidas (lo que queda), Fase 4 — Mejoras largas (lo que queda), Fase 5 — Lo que ya estaba acordado para después del lanzamiento, Fase 6 — Ideas nuevas de Bruno: más estadísticas, logros y comparaciones (lo que queda), Fase 7 — Ideas para que la página sea memorable (lo que queda), Fase 8 — Segundo lanzamiento: GTA 6 en PC (dormida), Fechas que mandan (+5 more)

### Community 54 - "previa"
Cohesion: 0.22
Nodes (9): previa, on, schedule, workflow_dispatch, default, description, type, cron (+1 more)

### Community 55 - "Prueba del panel"
Cohesion: 0.31
Nodes (4): git(), otra_copia(), pedir(), repositorio_falso()

### Community 56 - "Lista de videos del panel"
Cohesion: 0.28
Nodes (3): armar(), descartados(), leer_todo()

### Community 57 - "Plan del panel de videos"
Cohesion: 0.20
Nodes (8): Decisiones (Bruno, 2026-11-18), Panel de control de videos (Fase 10), Para después, Para qué sirve, Partes (cada una termina usable y verificada, nunca a medias), Requisitos técnicos (revisión a favor y en contra, 2026-11-18), Proyecto hecho con Claude a pedido de Rust, Secciones de la página publicada

### Community 58 - "Prueba de saltos"
Cohesion: 0.39
Nodes (5): ancla(), main(), menu(), preparar(), subir()

### Community 59 - "Trabajo en la nube"
Cohesion: 0.25
Nodes (8): Capturas de diseño en ramas revision/ (nunca a main), Entorno de nube recuerdo-gta6, Protocolo al iniciar una sesión (git pull, leer ESTADO_ACTUAL y PLAN, resumir), Trabajar en la nube y en el PC (GitHub única fuente de verdad), Antes de empezar, Cómo ver lo que hace, Qué escribirle, Trabajar con Claude en la nube

### Community 60 - "Animaciones"
Cohesion: 0.22
Nodes (4): Microinteracciones (gota que se desliza, flechas, sin saltos), Animaciones se apagan en ACTIVAS de web/animaciones.js, Animaciones con tabla ACTIVAS en web/animaciones.js, 9.11 Skill de animación y forma de administrar las animaciones

### Community 61 - "Plan archivado 2026-11-16 (superado)"
Cohesion: 0.22
Nodes (6): Fases originales: tiempo real y búsqueda calmada, Plan archivado 2026-11-16 (superado), Reddit por RSS sin clave, 9.10 Fotos de perfil de Kick, Plan archivado 2026-11-17, segunda copia (superado), 6.9 Quitar Reddit

### Community 62 - "trends-extra.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, name, permissions, contents, Trends extra: 5 preguntas una sola vez (6.1)

### Community 63 - "worker.js"
Cohesion: 0.27
Nodes (9): despertar(), fetch(), scheduled(), SEMANA_FIN, SEMANA_INICIO, tocaMedir(), TRENDS_FIN, TRENDS_INICIO (+1 more)

### Community 65 - "Fase 11 e Impeccable"
Cohesion: 0.15
Nodes (15): Fuentes de verdad (reglas, ESTADO_ACTUAL, PLAN, git log); los archivos ganan al chat viejo, Skill Impeccable de diseño, Álbum vacío hasta que Bruno suba fotos a web/album/, Dónde quedamos (2026-12-22): proyecto en pausa, Fase 11, Estado actual del proyecto (ESTADO_ACTUAL.md), Página publicada en GitHub Pages y al día, Marcar videos con panel_videos.bat, Siguiente paso 11.2: /impeccable critique web/index.html y lista corta de mejoras sin tocar la página (+7 more)

### Community 66 - "Plan 17 nov: alarmas Google"
Cohesion: 0.25
Nodes (8): Idea: API alfa oficial de Google Trends, 7.4 Cápsula del tiempo, 9.3 Menos alarmas por Google (propuesta), Plan archivado 2026-11-17 (superado), Seguridad: clave restringida, ruleset de main y push protection, Sincronización del PC (sincronizar_datos.ps1), 9.3 Reintento de Noticias y aviso amarillo ante 429/503, 9.3 Resumen de huecos en recolector/revisar.py

### Community 67 - "Plan 18 nov"
Cohesion: 0.15
Nodes (12): Antes o justo después del lanzamiento, Cómo se usa este archivo, Decisiones vigentes, Después del lanzamiento, Estructura de carpetas, Fase 8 — Segundo lanzamiento: GTA 6 en PC (dormida), Fechas que mandan, Ideas para después, sin fecha (+4 more)

### Community 68 - "recolectar.yml"
Cohesion: 0.22
Nodes (8): concurrency, cancel-in-progress, group, name, on, workflow_dispatch, permissions, contents

### Community 69 - "Riesgos vigentes"
Cohesion: 0.25
Nodes (8): API alfa de Google Trends (formulario enviado, sin respuesta conocida), Cloudflare Observability cobra por GB (muy por debajo del límite), Riesgo: Google Trends es frágil (429), Riesgo: lo no guardado el 19 nov no se recupera, Riesgo: peso de los datos, El máximo de Google Trends siempre vale 100, Riesgos y avisos vigentes, Seguridad: secretos en GitHub, ruleset proteger main y secret scanning

### Community 70 - "Recolector: documentación"
Cohesion: 0.25
Nodes (7): Archivos, Comprobaciones, De `datos/` a la página (`generar_web.py`), Formato de cada línea, Interruptor (`interruptor.json`), Probar en el PC, Recolector

### Community 71 - "Fichas y contadores"
Cohesion: 0.47
Nodes (6): contarFichas(), paso(), hitosLinea(), num(), pintarFichas(), ultimoBueno()

### Community 72 - "Claves de Twitch y YouTube"
Cohesion: 0.43
Nodes (6): Clave de Twitch (Client ID y Client Secret, dev.twitch.tv), Clave de API de YouTube Data API v3 (Google Cloud), Guardar las claves en GitHub Secrets, Guía para crear las claves de Twitch y YouTube, Regla de seguridad: no pegar claves en el chat ni en el repositorio, Restringir la clave de YouTube a YouTube Data API v3

### Community 73 - "Preparar la nube"
Cohesion: 0.33
Nodes (6): instalar_python(), preparar-nube.sh script, Hook de arranque en la nube .claude/hooks/preparar-nube.sh, pruebas/requisitos.txt (dependencias solo de las pruebas), Pillow 13.0.0, Playwright 1.65.1

### Community 74 - "Excel: contexto y gráficos"
Cohesion: 0.29
Nodes (6): Sheet: Contexto, Sheet: Gráficos, Sheet: Léeme, Sheet: Por día, Sheet: Por hora, Sheet: Titulares

### Community 75 - "Plan 18 nov (2)"
Cohesion: 0.17
Nodes (11): Antes o justo después del lanzamiento, Cómo se usa este archivo, Decisiones vigentes, Después del lanzamiento, Estructura de carpetas, Fase 8 — Segundo lanzamiento: GTA 6 en PC (dormida), Fechas que mandan, Ideas para después, sin fecha (+3 more)

### Community 76 - "Plan 18 nov (3)"
Cohesion: 0.15
Nodes (12): Antes o justo después del lanzamiento, Cómo se usa este archivo, Decisiones vigentes, Después del lanzamiento, Estructura de carpetas, Fase 10 — Panel de control de videos (después del lanzamiento), Fase 8 — Segundo lanzamiento: GTA 6 en PC (dormida), Fechas que mandan (+4 more)

### Community 77 - "Plan 20 nov"
Cohesion: 0.15
Nodes (12): Antes o justo después del lanzamiento, Cómo se usa este archivo, Decisiones vigentes, Después del lanzamiento, Estructura de carpetas, Fase 10 — Panel de control de videos (después del lanzamiento), Fase 8 — Segundo lanzamiento: GTA 6 en PC (dormida), Fechas que mandan (+4 more)

### Community 78 - "probar_marcas.py"
Cohesion: 0.18
Nodes (6): comprobar(), con_archivo(), con_marcas(), de_tipo(), ids(), rechaza()

### Community 79 - "poner"
Cohesion: 0.29
Nodes (6): aplicar(), claveDia(), flechasShorts(), poner(), preparar(), textoBoton()

### Community 80 - "Auditoría de prompts"
Cohesion: 0.33
Nodes (5): Auditoría de las instrucciones de Claude Code (2026-11-24), En resumen, Hallazgos, No aplica, Qué se revisó

### Community 81 - "Estado 13 nov"
Cohesion: 0.33
Nodes (5): Cómo usar este archivo, Dónde quedamos, Estado actual del proyecto, Pendiente, Últimos cambios

### Community 82 - "Plan 18 nov: hora cero"
Cohesion: 0.33
Nodes (6): Diseño original de Miami con estilos 1986 y 2026, Hora cero: fiesta y cuenta desde la salida, Plan archivado 2026-11-18, primera copia (superado), Seis skills de animación de emilkowalski/skills, Seguimiento de solo tráilers oficiales de Rockstar, Tres horas cero: Nueva Zelanda, Chile y Miami

### Community 83 - "4. Los dos estilos"
Cohesion: 0.33
Nodes (6): 4. Los dos estilos, 4b. Los hoteles de la portada (rediseño del 2026-11-17), Animaciones al cambiar de día y al abrir listas (2026-11-17, opciones A de Bruno), Cambio de un estilo a otro, Miami 1986 (`data-tema="ochenta"`): neón y retro de los 80, Miami 2026 (`data-tema="actual"`): atardecer tropical luminoso

### Community 84 - "youtube_es"
Cohesion: 0.24
Nodes (8): Dónde quedamos, Diseño de la página, _mensaje_youtube(), _toca_buscar(), youtube(), youtube_es(), youtube_largos(), youtube_trailers()

### Community 85 - "pasa_filtro"
Cohesion: 0.20
Nodes (6): visitas_de(), youtube_ganadas(), configuraciones_visitante(), pasa_filtro(), records_videos(), videos_extra()

### Community 88 - "capitulos.js"
Cohesion: 0.47
Nodes (9): bajar(), cercanas(), ciudad(), dibujo(), empezar(), fondo(), hoteles(), lados() (+1 more)

### Community 89 - "gota"
Cohesion: 0.27
Nodes (10): Antes o justo después del lanzamiento, Después del lanzamiento, Fase 8 — Segundo lanzamiento: GTA 6 en PC (dormida), Ideas para después, sin fecha, Tareas que faltan, Antes o justo después del lanzamiento, gota(), actualizar() (+2 more)

### Community 90 - "Plan de trabajo"
Cohesion: 0.17
Nodes (11): Avisos para Bruno (cosas donde su idea tiene un límite o un fallo), Fase 0 — Claves y fuentes, Fase 1 — Recolector funcionando (lo más importante), Fase 2 — Mejoras rápidas, Fase 3 — Mejoras medianas, Fase 4 — Mejoras largas, Fase 5 — Lo que ya estaba acordado para después del lanzamiento, Fase 7 — Ideas para que la página sea memorable (+3 more)

### Community 91 - "Plan 20 nov: carga y selector"
Cohesion: 0.40
Nodes (5): 9.4 Optimizar la página (estado al 17 nov), Plan archivado 2026-11-20 (superado), 9.4 Plan de carga con preload en rama optimizar-9-4, 10.4 Selector de filtro para el visitante, 9.4 preload de scripts y web/inicio.js

### Community 92 - "Despertador del recolector (Cloudflare)"
Cohesion: 0.29
Nodes (6): Apagarlo, Comprobar que funciona, Despertador del recolector (Cloudflare), Montarlo (lo hace Bruno en el navegador; no hace falta instalar nada), Recolección en pausa (interruptor activo: false y despertador sin horarios), Medición en pausa desde el 2026-12-22

### Community 93 - "publicar-pagina.yml"
Cohesion: 0.18
Nodes (10): concurrency, cancel-in-progress, group, name, permissions, contents, id-token, pages (+2 more)

### Community 94 - "Escena Miami actual"
Cohesion: 0.53
Nodes (6): Escena Miami actual, Escena Miami años 80, Símbolo SVG de hoteles (#edificios), Símbolos SVG de palmeras (palmera-a, -b, -c), Símbolos SVG de caseta y sombrilla, Símbolos SVG de torres (torres80, torres26)

### Community 95 - "Marcas de videos (marcas_videos.json)"
Cohesion: 0.24
Nodes (10): Sección Configuraciones del panel (#confs), Configuraciones de filtro (desde cero, automático, el de Rust), Filtro automático de videos (filtro_videos.json), Idea futura: Gemini para sugerir marcas, Marcas de videos (marcas_videos.json), Rescatar videos descartados, Selector de videos del visitante (10.4), Las marcas también filtran Tendencias; los tráilers no (+2 more)

### Community 96 - "Página recuerdo del lanzamiento de GTA 6 (línea de tiempo, tablas y gráficos)"
Cohesion: 0.40
Nodes (5): Datos web por días (web/dias) para muchas visitas, Fuentes imprescindibles: Twitch, YouTube y Google Trends, Página recuerdo del lanzamiento de GTA 6 (línea de tiempo, tablas y gráficos), Pruebas reales de las fuentes (Rockstar no responde a programas), Revisión de seguridad y CSP de la página

### Community 97 - "Cápsula del tiempo"
Cohesion: 0.67
Nodes (3): Pendiente de Bruno (cápsula, ejecución fallida y PR #1, configurar Impeccable), 7.4 Cápsula del tiempo (falta "Lo que me pareció", lo escribe Bruno), Sección cápsula del tiempo (#capsula)

### Community 98 - "Álbum: instrucciones"
Cohesion: 0.50
Nodes (3): Cuidado, Cómo subir una foto, Álbum de momentos (tarea 7.7)

### Community 99 - "Álbum: sección y cuidados"
Cohesion: 0.50
Nodes (3): Álbum de momentos (web/album/), Nombre de foto con fecha y hora de Santiago y texto, Sección álbum de momentos (#album)

### Community 100 - "Icono de la página"
Cohesion: 0.50
Nodes (4): Page icon (icono.svg), Palm tree silhouette, Striped sunset sun (yellow-pink-magenta gradient), Turquoise sea with wave bands

### Community 102 - "Estado 17 nov: Kick"
Cohesion: 0.67
Nodes (3): Kick en la portada y fotos de perfil de sus canales, 9.13 Twitch y Kick cuentan todos los directos, 6.6 Kick en el recolector y en la página

### Community 103 - "Recarga sola de la página"
Cohesion: 0.67
Nodes (3): 9.4 Arreglo de la recarga automática de la página, 2.10 Actualización sola de la página, 2.13 y 2.14 Datos por días y version.json

### Community 104 - "Próximamente y Steam"
Cohesion: 0.67
Nodes (3): Fase 8: GTA 6 en PC (dormida), 7.11 Sección Próximamente, 8.2 Steam: jugadores a la vez

### Community 109 - "hacer_compartir.py"
Cohesion: 0.19
Nodes (9): escena(), hacer(), main(), titulo(), main(), abrir(), preparar_salida(), main() (+1 more)

### Community 110 - "env"
Cohesion: 0.33
Nodes (6): KICK_CLIENT_ID, KICK_CLIENT_SECRET, TWITCH_CLIENT_ID, TWITCH_CLIENT_SECRET, YOUTUBE_API_KEY, env

### Community 111 - "Formato de cada línea (datos/AAAA-MM-DD.jsonl, horas UTC)"
Cohesion: 0.20
Nodes (9): Fuentes medidas (Twitch, Kick, YouTube, Google Trends, Google Noticias, PlayStation, Xbox), Horario de medición (cada hora; cada 30 min del 17 al 21 nov), Reddit medido del 13 al 17 nov y retirado, Comprobaciones antes de guardar (validar.py), Enlaces y miniaturas guardados (tareas 2.1 y 2.2), Formato de cada línea (datos/AAAA-MM-DD.jsonl, horas UTC), Hueco ({"error": ...} cuando una fuente falla), Ranking de categorías de Twitch y Kick (+1 more)

### Community 112 - "kick_ranking"
Cohesion: 0.29
Nodes (5): Lo ya hecho (detalle en `historial/PLAN_2026-11-18.md`, los anteriores y `git log`), Lo ya hecho (detalle en `historial/PLAN_2026-11-18-2.md`, los anteriores y `git log`), Lo ya hecho (detalle en `historial/PLAN_2026-11-18-3.md`, los anteriores y `git log`), _cabeceras_kick(), kick_ranking()

### Community 113 - "Worker de Cloudflare despertador-recolector"
Cohesion: 0.25
Nodes (8): Despertador apagado el 2026-12-22 (sin Cron Triggers), Cron Trigger de Trends extra (21 al 24 nov), Cron Trigger 7,37 * * * * (UTC), Secreto GITHUB_TOKEN (solo Actions: Read and write, caduca 31 ene 2027), Semana del lanzamiento (SEMANA_INICIO / SEMANA_FIN), Worker de Cloudflare despertador-recolector, Cadena despertador, recolector, datos, página y GitHub Pages, Interruptor (interruptor.json: activo, ultimo_dia)

### Community 115 - "on"
Cohesion: 0.22
Nodes (9): on, push, workflow_dispatch, workflow_run, branches, paths, branches, types (+1 more)

### Community 116 - "_datos_video"
Cohesion: 0.33
Nodes (3): _datos_video(), _preguntar_short(), _segundos()

## Knowledge Gaps
- **153 isolated node(s):** `Idea futura: Gemini para sugerir marcas`, `Rescatar videos descartados`, `Las marcas también filtran Tendencias; los tráilers no`, `Palm tree silhouette`, `Striped sunset sun (yellow-pink-magenta gradient)` (+148 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 673 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Plan del proyecto (PLAN.md)` connect `Plan vigente: análisis y espectadores` to `Informe y Excel (código)`, `Decisiones vigentes y despertador`, `Carga de la página`, `Trabajo en la nube`, `Animaciones`, `Fase 11 e Impeccable`, `Riesgos vigentes`, `Cápsula del tiempo`?**
  _High betweenness centrality (0.113) - this node is a cross-community bridge._
- **What connects `Idea futura: Gemini para sugerir marcas`, `Rescatar videos descartados`, `Las marcas también filtran Tendencias; los tráilers no` to the rest of the system?**
  _153 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Dibujo de la portada` be split into smaller, more focused modules?**
  _Cohesion score 0.053584764749813295 - nodes in this community are weakly interconnected._
- **Why does `Diseño de la página` connect `youtube_es` to `Récords y cifras en página`, `Plan 16 nov: medición`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Should `Panel de videos y publicación` be split into smaller, more focused modules?**
  _Cohesion score 0.10975609756097561 - nodes in this community are weakly interconnected._
- **Why does `limpio()` connect `Récords y cifras en página` to `Página: app.js principal`, `Dibujos y cuadros animados`, `pintar`, `poner`, `youtube_es`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Should `Excel: hojas y datos` be split into smaller, more focused modules?**
  _Cohesion score 0.07003367003367003 - nodes in this community are weakly interconnected._