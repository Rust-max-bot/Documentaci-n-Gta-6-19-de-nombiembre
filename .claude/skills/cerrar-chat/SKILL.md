---
name: cerrar-chat
description: Deja el proyecto listo para seguir en otro chat sin perder nada. Úsala cuando Bruno diga que va a cerrar el chat o abrir uno nuevo, que el chat está lento o largo, o escriba "cerrar chat".
---

# Cerrar el chat sin perder progreso

Se usa cuando Bruno corta este chat y sigue en otro. Un chat nuevo no recuerda nada: solo ve los
archivos. Esta skill hace que los archivos digan todo lo necesario. Al abrir el chat nuevo,
`.claude/hooks/aviso-inicio.sh` avisa si quedó algo sin guardar o si el estado está viejo.

## Pasos

1. **Estado de Git.** `git status`. Lo terminado y verificado se guarda (ver "Guardado al terminar
   cada paso" en `CLAUDE.md`). Lo que quedó **a medias** no se sube: se describe en el paso 2 y se le
   dice a Bruno (en la nube se pierde al cerrar; avisarlo). Nunca `--force`. Parar los servidores o
   procesos que este chat haya dejado corriendo.
2. **Reescribir "Dónde quedamos" de `ESTADO_ACTUAL.md`** (unas 10 líneas, reescritas, no
   acumuladas), con:
   - **Siguiente paso literal:** una frase que un chat nuevo pueda ejecutar sin preguntar.
   - **Lo que solo está en la conversación:** decisiones a medias, qué se probó y falló, qué falta
     comprobar, qué se descartó y por qué, y qué se espera de Bruno.
   - Archivos sin guardar o ramas abiertas, si los hay.

   El repositorio es público: nada personal, ni rutas del PC, ni lo marcado como `<privado>`.
3. **Comprobar los otros archivos de relevo:** `PLAN.md` (avance, tarea nueva o decisión tomada),
   "Pendiente de Bruno" y "Últimos cambios" de `ESTADO_ACTUAL.md`, y `CLAUDE.md` o `.claude/rules/`
   si cambió una regla. Corregir solo lo que falte.
4. **Si el chat cambió código** (`.js`, `.py`, `.sh`): `graphify update .` en el mismo commit. Si
   cambió la página y no se probó, decirlo en el paso 2.
5. **Guardar y subir:** commit, `git fetch`, `git pull --rebase` y push. Comprobar con
   `git status -sb` que no quedó nada sin subir.
6. **Decir a Bruno,** en pocas líneas: qué quedó guardado, qué no (y por qué) y cómo seguir: abrir
   un chat nuevo en esta carpeta y escribir "continúa".

## Qué no hace

No empieza trabajo nuevo, no pregunta de más y no crea archivos de resumen: todo va en los archivos
que ya existen.
