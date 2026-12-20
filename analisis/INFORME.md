# ¿Cuánto duró el interés por GTA 6?

> Informe automático (tarea 4.3). Se rehace con cada medición: **no editar a mano.** Sale solo de `analisis/tabla_horas.csv`, que sale de `datos/` sin tocarlo.

**Configuración:** datos hasta 2026-12-20T02:07:40Z (UTC) · generado el 2026-12-20 09:07 UTC · días cortados a medianoche de Santiago (el de hoy, en curso, no cuenta) · día fuera si le faltan más de 4 horas · estable = 7 días seguidos dentro de ±15 % de su promedio.

**Cómo leerlo:** *día más fuerte* es el día de valor más alto; *cayó a la mitad*, el primer día después con la mitad o menos; *se estabilizó*, desde qué día dejó de bajar.

## Twitch: espectadores de GTA 6

Columna de la tabla: `twitch_espectadores`.

| Medida | Máximo del día | Promedio del día |
|---|---|---|
| Día más fuerte | 18 nov (3.189.635) | 18 nov (1.778.119) |
| Cayó a la mitad | 21 nov (3 días) | 21 nov (3 días) |
| Se estabilizó | 10 dic (~98.771) | 11 dic (~66.921) |

Promedio del día (barra) y máximo del día:

```
12 nov  fuera: 19 horas sin dato
13 nov  █                                554  máx 2.183
14 nov  █                                687  máx 2.112
15 nov  █                              1.050  máx 2.388
16 nov  █                              1.501  máx 3.025
17 nov  █                              5.187  máx 16.324
18 nov  ████████████████████████   1.778.119  máx 3.189.635
19 nov  ████████████████████       1.504.247  máx 2.336.772  ← lanzamiento
20 nov  ██████████████             1.073.294  máx 1.681.228
21 nov  ███████████                  793.763  máx 1.124.675
22 nov  ██████████                   776.718  máx 1.311.809
23 nov  ████████                     595.740  máx 973.326
24 nov  ███████                      484.740  máx 824.879
25 nov  ██████                       436.672  máx 727.061  ⚠ faltan 1 h
26 nov  █████                        354.990  máx 660.284
27 nov  ███                          247.713  máx 439.605
28 nov  ███                          238.032  máx 382.727
29 nov  ███                          238.107  máx 394.074
30 nov  ███                          224.518  máx 376.345
 1 dic  ███                          211.776  máx 337.565
 2 dic  ███                          192.319  máx 342.080
 3 dic  ██                           151.296  máx 236.423
 4 dic  ██                           135.354  máx 226.916
 5 dic  ██                           135.143  máx 215.446
 6 dic  ██                           130.387  máx 223.399
 7 dic  ██                           121.719  máx 200.866
 8 dic  ██                           130.877  máx 208.407
 9 dic  █                             94.301  máx 129.686
10 dic  █                             81.679  máx 112.426
11 dic  █                             69.761  máx 97.771
12 dic  █                             68.765  máx 99.961
13 dic  █                             68.957  máx 90.830
14 dic  █                             63.127  máx 105.344
15 dic  █                             63.079  máx 94.847
16 dic  █                             59.967  máx 90.219
17 dic  █                             74.790  máx 134.075
18 dic  █                             54.779  máx 83.712  ⚠ faltan 1 h
19 dic  █                             60.187  máx 107.588
```

- Hasta el 3 dic (9.13) se leía solo parte de los directos: esas cifras son un mínimo (un 6 % menos en una comparación con twitch.tv; el 3 dic, un 2,5 %). Desde el 3 dic se cuentan todos.

## Google Trends: interés por "GTA 6" (estimación en una sola escala)

Columna de la tabla: `trends_encadenado`.

| Medida | Máximo del día | Promedio del día |
|---|---|---|
| Día más fuerte | 18 nov (100) | 19 nov (78) |
| Cayó a la mitad | 25 nov (7 días) | 24 nov (5 días) |
| Se estabilizó | 30 nov (~37) | 30 nov (~25) |

Promedio del día (barra) y máximo del día:

```
12 nov  fuera: 18 horas sin dato
13 nov  ███                               11  máx 14
14 nov  ███                               11  máx 14
15 nov  ████                              12  máx 16
16 nov  █████                             15  máx 21
17 nov  ███████                           22  máx 34
18 nov  ███████████████████               63  máx 100
19 nov  ████████████████████████          78  máx 100  ← lanzamiento
20 nov  ████████████████████              63  máx 86
21 nov  ██████████████████                59  máx 78
22 nov  █████████████████                 55  máx 74
23 nov  ██████████████                    45  máx 62
24 nov  ████████████                      39  máx 55
25 nov  ███████████                       36  máx 50  ⚠ faltan 1 h
26 nov  ██████████                        34  máx 48
27 nov  ██████████                        34  máx 50
28 nov  ███████████                       36  máx 51
29 nov  ███████████                       36  máx 47
30 nov  █████████                         28  máx 41
 1 dic  ████████                          25  máx 37
 2 dic  ███████                           23  máx 35
 3 dic  ███████                           23  máx 34
 4 dic  ███████                           24  máx 36
 5 dic  ████████                          27  máx 40
 6 dic  █████████                         28  máx 38
 7 dic  ███████                           23  máx 34
 8 dic  ███████                           22  máx 32
 9 dic  ██████                            20  máx 31
10 dic  ██████                            19  máx 29
11 dic  ██████                            21  máx 31
12 dic  ███████                           24  máx 34
13 dic  ███████                           24  máx 33
14 dic  ██████                            19  máx 29
15 dic  ██████                            18  máx 27
16 dic  █████                             17  máx 25
17 dic  █████                             16  máx 24
18 dic  █████                             16  máx 25  ⚠ faltan 1 h
19 dic  ██████                            19  máx 27  ⚠ faltan 1 h
```

- **Estimación:** cada medición de Trends viene en su propia escala; se pasaron todas a una sola encadenándolas (100 = la hora más alta). Comprobada contra la serie diaria de Google hasta el 20 nov (difiere 0 a 2 puntos; 18 nov: 71 contra 79). Después no hay referencia.
- La hora de cada valor es la hora que mide Google, no la de la medición.

## Kick: espectadores de GTA 6

Columna de la tabla: `kick_espectadores_completo`.

| Medida | Máximo del día | Promedio del día |
|---|---|---|
| Día más fuerte | 19 nov (1.573.550) | 19 nov (1.051.775) |
| Cayó a la mitad | 23 nov (4 días) | 22 nov (3 días) |
| Se estabilizó | todavía no | 4 dic (~82.896) |

Promedio del día (barra) y máximo del día:

```
16 nov  █                              2.508  máx 7.363  ⚠ faltan 1 h
17 nov  █                              3.989  máx 26.822
18 nov  ██████████████████           805.840  máx 1.433.865
19 nov  ████████████████████████   1.051.775  máx 1.573.550  ← lanzamiento
20 nov  ████████████████             721.943  máx 1.222.063
21 nov  █████████████                578.001  máx 1.098.905
22 nov  ███████████                  497.299  máx 791.359  ⚠ faltan 1 h
23 nov  ██████████                   424.315  máx 711.550  ⚠ faltan 1 h
24 nov  ████████                     351.187  máx 613.474  ⚠ faltan 1 h
25 nov  ███████                      290.222  máx 471.808  ⚠ faltan 1 h
26 nov  █████                        226.316  máx 348.989
27 nov  ████                         190.073  máx 303.099
28 nov  ████                         164.666  máx 247.491
29 nov  ███                          144.785  máx 261.906
30 nov  ███                          134.122  máx 221.352
 1 dic  ███                          124.727  máx 203.185
 2 dic  ███                          114.609  máx 206.816
 3 dic  ██                            98.532  máx 186.054
 4 dic  ██                            88.619  máx 134.841
 5 dic  ██                            80.778  máx 136.484
 6 dic  ██                            72.121  máx 102.765
 7 dic  ██                            87.034  máx 150.452
 8 dic  ██                            88.514  máx 184.810
 9 dic  ██                            87.369  máx 152.194
10 dic  ██                            75.835  máx 143.101
11 dic  ██                            66.107  máx 106.777
12 dic  █                             57.794  máx 82.206
13 dic  ██                            68.904  máx 155.570
14 dic  █                             50.978  máx 79.823
15 dic  █                             51.019  máx 68.813
16 dic  ██                            73.069  máx 115.844
17 dic  █                             52.226  máx 92.334
18 dic  █                             50.142  máx 68.178  ⚠ faltan 1 h
19 dic  █                             54.969  máx 77.206
```

- Desde el 16 nov. Si una medición quedó cortada (5.000 directos), se usa el conteo completo del ranking de Kick de esa misma medición; si no había, la hora queda sin dato.

## Noticias: titulares nuevos de "GTA 6" en Google Noticias

Columna de la tabla: `noticias_nuevas`.

| Medida | Total del día |
|---|---|
| Día más fuerte | 18 nov (271) |
| Cayó a la mitad | 21 nov (3 días) |
| Se estabilizó | todavía no |

Total del día (barra):

```
12 nov  fuera: 19 horas sin dato
13 nov  ███████                           75
14 nov  ███████                           76
15 nov  ███████                           77
16 nov  █████████                        102  ⚠ faltan 2 h
17 nov  ███████████████                  169  ⚠ faltan 1 h
18 nov  ████████████████████████         271
19 nov  ███████████████                  167  ← lanzamiento
20 nov  ███████████████                  169
21 nov  ██████████                       111
22 nov  ████████                          91  ⚠ faltan 1 h
23 nov  ████████████████                 177
24 nov  ████████████                     137  ⚠ faltan 1 h
25 nov  █████████████                    144  ⚠ faltan 2 h
26 nov  ████████████                     139
27 nov  ██████████████                   155  ⚠ faltan 2 h
28 nov  ████████                          88  ⚠ faltan 1 h
29 nov  ████████                          95
30 nov  ██████████████                   157  ⚠ faltan 1 h
 1 dic  ██████████                       116
 2 dic  █████████                        107  ⚠ faltan 1 h
 3 dic  ██████████                       115
 4 dic  ████████                          94  ⚠ faltan 1 h
 5 dic  ██████                            69
 6 dic  ██████                            73  ⚠ faltan 3 h
 7 dic  ████████                          86
 8 dic  ████████                          91
 9 dic  ██████████                       117
10 dic  ████████                          87
11 dic  █████████                        104  ⚠ faltan 1 h
12 dic  ██████                            73
13 dic  ███████                           76
14 dic  ███████████                      123
15 dic  ██████                            73
16 dic  ████████                          85
17 dic  ████████                          95  ⚠ faltan 1 h
18 dic  ███████                           80  ⚠ faltan 1 h
19 dic  █████                             61
```

- Una sola medida: el total de titulares nuevos del día.
- Google Noticias entrega hasta 100 titulares por consulta: en las horas muy movidas el total del día se queda corto (es un mínimo).

## Tráilers oficiales de Rockstar: visitas ganadas por día

Columna de la tabla: `trailers_visitas_total`.

| Medida | Visitas ganadas en el día |
|---|---|
| Día más fuerte | 18 nov (7.051.488) |
| Cayó a la mitad | 20 nov (2 días) |
| Se estabilizó | 26 nov (~801.473) |

Visitas ganadas en el día (barra):

```
14 nov  fuera: faltan horas ese día o el anterior
15 nov  ███████                    2.174.047
16 nov  ████████                   2.402.484
17 nov  fuera: cambió cuántos videos se miden
18 nov  ████████████████████████   7.051.488
19 nov  ██████████████             4.201.344  ← lanzamiento
20 nov  ███████████                3.175.214
21 nov  ████████                   2.399.515
22 nov  ███████                    1.934.394
23 nov  █████                      1.482.978
24 nov  ████                       1.223.529
25 nov  ███                          986.216  ⚠ faltan 1 h
26 nov  ███                          910.237
27 nov  ███                          896.892
28 nov  ███                          852.772
29 nov  ███                          802.803
30 nov  ██                           728.282
 1 dic  ██                           694.747
 2 dic  ██                           724.579
 3 dic  ██                           591.325
 4 dic  ██                           655.225
 5 dic  ██                           697.340
 6 dic  ██                           677.211
 7 dic  ██                           532.852
 8 dic  ██                           460.287
 9 dic  ██                           447.829
10 dic  ██                           464.906
11 dic  ██                           565.368
12 dic  ██                           616.924
13 dic  ██                           524.253
14 dic  █                            438.580
15 dic  █                            435.941
16 dic  █                            422.274
17 dic  █                            380.649
18 dic  █                            360.448  ⚠ faltan 1 h
19 dic  █                            301.862
```

- Una sola medida: las visitas que sumaron ese día los tráilers oficiales medidos (último valor del día menos el del día anterior).
- El 17 nov se pasó de 4 a 7 tráilers medidos: ese día queda fuera, porque el total saltó por los 3 nuevos y no por visitas ganadas.

## YouTube: visitas ganadas por día de los videos de GTA 6 que sigue el recolector

Columna de la tabla: `youtube_ganadas_todos / youtube_ganadas_rust`.

| Medida | Todos los videos | El de Rust |
|---|---|---|
| Día más fuerte | 18 nov (156.517.443) | 20 nov (128.851.592) |
| Cayó a la mitad | 23 nov (5 días) | 23 nov (3 días) |
| Se estabilizó | parece desde 17 dic (~21.313.381), falta confirmar | parece desde 17 dic (~18.006.864), falta confirmar |

El de Rust (barra) y todos los videos:

```
12 nov  fuera: 19 horas sin dato
13 nov  ███                       18.561.843  todos 19.354.115
14 nov  █████                     24.685.369  todos 26.545.741
15 nov  ██████                    31.714.398  todos 37.682.351
16 nov  ██████                    34.489.195  todos 43.230.150
17 nov  ██████                    34.258.203  todos 47.234.005
18 nov  ██████████████████████   119.459.875  todos 156.517.443
19 nov  ███████████████████████  125.907.851  todos 154.890.897  ← lanzamiento
20 nov  ████████████████████████ 128.851.592  todos 145.923.909
21 nov  █████████████████         92.296.857  todos 108.435.023
22 nov  ████████████████          88.153.560  todos 96.665.878
23 nov  ███████████               61.689.705  todos 69.154.989
24 nov  ██████████                51.502.203  todos 58.892.656
25 nov  ███████                   35.601.505  todos 41.777.412  ⚠ faltan 1 h
26 nov  ██████                    34.178.982  todos 41.474.715
27 nov  █████                     28.062.953  todos 39.785.984
28 nov  ███████                   38.645.410  todos 49.602.211
29 nov  ████████                  44.268.294  todos 55.202.223
30 nov  █████                     28.192.634  todos 36.597.177
 1 dic  ██████                    30.098.165  todos 35.332.622
 2 dic  ██████                    30.548.074  todos 35.526.901
 3 dic  ██████                    31.019.610  todos 36.809.187
 4 dic  ██████                    29.754.280  todos 38.195.277
 5 dic  ███████                   36.367.797  todos 41.432.879
 6 dic  ██████████                51.714.261  todos 56.521.054
 7 dic  ██████                    32.998.965  todos 37.979.680
 8 dic  █████                     25.930.051  todos 30.776.691
 9 dic  ████                      22.589.305  todos 27.753.088
10 dic  █████                     24.711.092  todos 29.312.856
11 dic  █████                     28.724.503  todos 32.210.287
12 dic  █████                     28.972.131  todos 33.198.958
13 dic  ██████                    33.518.880  todos 38.777.187
14 dic  ████                      23.828.652  todos 29.205.134
15 dic  ████                      22.898.348  todos 30.742.960
16 dic  ████                      23.195.815  todos 27.889.222
17 dic  ███                       18.567.908  todos 22.766.495
18 dic  ████                      19.237.464  todos 22.420.626  ⚠ faltan 1 h
19 dic  ███                       16.215.219  todos 18.753.021
```

- Suma de lo que subió cada video entre una medición y la siguiente (solo videos medidos en las dos). Es un **mínimo**: solo los videos que encuentran las búsquedas (hasta 50 por búsqueda: general, largos y en español), no todo YouTube. Si un video viral entra o sale de la lista, la cifra se mueve aunque el interés no cambie.
- *Todos* = todos los videos seguidos; *el de Rust* = solo los que muestra la página. Si las dos difieren mucho, eso también es un dato.
- Configuración de "el de Rust": filtro modo "estricto", palabras excluidas: roblox; marcas de Rust (5 videos marcados), la más nueva del 2026-11-18.

# Segunda etapa: GTA 6 contra lo que se ve todos los días

Cuántas veces GTA 6 tiene el público de **Just Chatting** (la categoría más grande y estable) y de **GTA V**. Si la proporción deja de bajar, GTA 6 se asentó como un juego grande más, aunque sus cifras sean menores que en el lanzamiento.

## Twitch: GTA 6 frente a Just Chatting y GTA V (promedio del día)

Columna de la tabla: `twitch_gta6_pct_just_chatting / twitch_gta6_pct_gta5`.

| Medida | Veces GTA V | Veces Just Chatting |
|---|---|---|
| Día más fuerte | 19 nov (63,0×) | 18 nov (8,8×) |
| Cayó a la mitad | 23 nov (4 días) | 22 nov (4 días) |
| Se estabilizó | todavía no | parece desde 17 dic (~0,2×), falta confirmar |

Veces Just Chatting (barra) y veces GTA V:

```
13 nov  fuera: 18 horas sin dato
14 nov  █                               0,0×  GTA V 0,0×
15 nov  █                               0,0×  GTA V 0,0×
16 nov  █                               0,0×  GTA V 0,0×
17 nov  █                               0,0×  GTA V 0,1×
18 nov  ████████████████████████        8,8×  GTA V 45,7×
19 nov  █████████████████████           7,8×  GTA V 63,0×  ← lanzamiento
20 nov  █████████████████               6,2×  GTA V 48,3×
21 nov  ████████████                    4,5×  GTA V 32,9×
22 nov  ██████████                      3,6×  GTA V 32,9×
23 nov  ███████                         2,5×  GTA V 25,0×
24 nov  ██████                          2,3×  GTA V 17,0×
25 nov  ██████                          2,1×  GTA V 13,8×  ⚠ faltan 1 h
26 nov  █████                           2,0×  GTA V 12,4×
27 nov  ███                             1,0×  GTA V 9,4×
28 nov  ██                              0,9×  GTA V 7,9×
29 nov  ███                             0,9×  GTA V 8,4×
30 nov  ██                              0,8×  GTA V 8,1×
 1 dic  ██                              0,7×  GTA V 6,1×
 2 dic  ██                              0,8×  GTA V 5,9×
 3 dic  ██                              0,6×  GTA V 4,3×
 4 dic  ██                              0,6×  GTA V 3,8×
 5 dic  █                               0,5×  GTA V 3,5×
 6 dic  █                               0,4×  GTA V 3,7×
 7 dic  █                               0,5×  GTA V 3,9×
 8 dic  █                               0,5×  GTA V 4,2×
 9 dic  █                               0,4×  GTA V 2,0×
10 dic  █                               0,3×  GTA V 2,2×
11 dic  █                               0,3×  GTA V 2,0×
12 dic  █                               0,2×  GTA V 1,8×
13 dic  █                               0,2×  GTA V 1,5×
14 dic  █                               0,2×  GTA V 1,5×
15 dic  █                               0,2×  GTA V 1,3×
16 dic  █                               0,2×  GTA V 1,3×
17 dic  █                               0,3×  GTA V 1,5×
18 dic  █                               0,2×  GTA V 1,1×  ⚠ faltan 1 h
19 dic  █                               0,2×  GTA V 1,2×
```

- Twitch: con los 100 directos más vistos de cada categoría (la API no da el total de las demás); es la misma aproximación para las tres, así que la proporción es justa.
- Puesto medio de GTA 6 entre todas las categorías, por día: 18 nov 4,7 · 19 nov 1,0 · 20 nov 1,0 · 21 nov 1,0 · 22 nov 1,0 · 23 nov 1,0 · 24 nov 1,0 · 25 nov 1,0 · 26 nov 1,0 · 27 nov 1,2 · 28 nov 1,8 · 29 nov 1,6 · 30 nov 1,9 · 1 dic 2,0 · 2 dic 2,4 · 3 dic 2,4 · 4 dic 2,6 · 5 dic 3,3 · 6 dic 3,6 · 7 dic 2,4 · 8 dic 2,0 · 9 dic 3,0 · 10 dic 4,6 · 11 dic 5,8 · 12 dic 6,0 · 13 dic 6,7 · 14 dic 6,6 · 15 dic 5,9 · 16 dic 6,1 · 17 dic 5,1 · 18 dic 6,8 · 19 dic 5,8.

## Kick: GTA 6 frente a Just Chatting y GTA V (promedio del día)

Columna de la tabla: `kick_gta6_pct_just_chatting / kick_gta6_pct_gta5`.

| Medida | Veces GTA V | Veces Just Chatting |
|---|---|---|
| Día más fuerte | 19 nov (16,0×) | 19 nov (6,8×) |
| Cayó a la mitad | 24 nov (5 días) | 22 nov (3 días) |
| Se estabilizó | parece desde 17 dic (~0,5×), falta confirmar | parece desde 17 dic (~0,3×), falta confirmar |

Veces Just Chatting (barra) y veces GTA V:

```
18 nov  fuera: 11 horas sin dato
19 nov  ████████████████████████        6,8×  GTA V 16,0×  ← lanzamiento
20 nov  ████████████████                4,5×  GTA V 11,9×
21 nov  ██████████████                  3,8×  GTA V 10,7×
22 nov  █████████                       2,5×  GTA V 9,7×
23 nov  ███████                         2,0×  GTA V 8,1×
24 nov  ██████                          1,6×  GTA V 4,7×
25 nov  ██████                          1,6×  GTA V 3,6×  ⚠ faltan 1 h
26 nov  ███                             1,0×  GTA V 3,0×
27 nov  ███                             1,0×  GTA V 2,3×
28 nov  ███                             0,7×  GTA V 1,7×
29 nov  ██                              0,6×  GTA V 1,5×
30 nov  ██                              0,7×  GTA V 1,7×
 1 dic  ██                              0,5×  GTA V 1,3×
 2 dic  ██                              0,4×  GTA V 1,1×  ⚠ faltan 1 h
 3 dic  █                               0,4×  GTA V 1,0×
 4 dic  ██                              0,4×  GTA V 1,1×
 5 dic  █                               0,4×  GTA V 0,8×
 6 dic  █                               0,3×  GTA V 0,6×
 7 dic  █                               0,4×  GTA V 0,8×
 8 dic  █                               0,4×  GTA V 0,8×
 9 dic  █                               0,4×  GTA V 0,7×
10 dic  █                               0,3×  GTA V 0,6×
11 dic  █                               0,3×  GTA V 0,5×
12 dic  █                               0,3×  GTA V 0,5×
13 dic  █                               0,3×  GTA V 0,7×  ⚠ faltan 1 h
14 dic  █                               0,3×  GTA V 0,5×
15 dic  █                               0,2×  GTA V 0,4×
16 dic  █                               0,3×  GTA V 0,7×
17 dic  █                               0,3×  GTA V 0,5×
18 dic  █                               0,2×  GTA V 0,5×  ⚠ faltan 1 h
19 dic  █                               0,3×  GTA V 0,5×
```

- Kick: con la cifra completa de cada categoría (el ranking lee todos los directos de Kick); las mediciones en que el ranking quedó incompleto no cuentan.
- Puesto medio de GTA 6 entre todas las categorías, por día: 19 nov 1,0 · 20 nov 1,0 · 21 nov 1,0 · 22 nov 1,1 · 23 nov 1,0 · 24 nov 1,1 · 25 nov 1,1 · 26 nov 1,7 · 27 nov 2,1 · 28 nov 2,4 · 29 nov 2,7 · 30 nov 2,8 · 1 dic 2,8 · 2 dic 3,3 · 3 dic 4,2 · 4 dic 4,7 · 5 dic 4,5 · 6 dic 5,6 · 7 dic 4,4 · 8 dic 4,3 · 9 dic 4,3 · 10 dic 5,7 · 11 dic 5,6 · 12 dic 5,2 · 13 dic 5,8 · 14 dic 4,9 · 15 dic 5,0 · 16 dic 4,1 · 17 dic 5,5 · 18 dic 5,5 · 19 dic 4,8.

## Pendiente

- Llevar los resultados a la página (con opciones de diseño antes).
- Google Trends da errores 429 seguidos desde el 3 dic: si siguen, sus días saldrán con ⚠.
