#!/bin/bash
# Aviso al abrir un chat (SessionStart: startup, resume y clear) o al correrlo a mano (otras IA):
# dice cuándo se guardaron por última vez el plan y el estado y si quedó algo sin guardar, para que
# un chat nuevo sepa si lo que va a leer está al día. Usa la fecha del último commit de cada archivo.
# No usa internet ni gasta tokens, no cambia nada y nunca falla.
# Uso: bash .claude/hooks/aviso-inicio.sh
cat >/dev/null 2>&1 </dev/null
raiz=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
cd "$raiz" 2>/dev/null || exit 0

hoy=$(date +%F)
cuando() { # "AAAA-MM-DD (hace N días)" del último commit que tocó el archivo
    local f a b n
    f=$(git log -1 --format=%cs -- "$1" 2>/dev/null)
    [ -n "$f" ] || { echo "sin commits"; return; }
    a=$(date -d "$f" +%s 2>/dev/null) || { echo "$f"; return; }
    b=$(date -d "$hoy" +%s 2>/dev/null) || { echo "$f"; return; }
    n=$(( (b - a) / 86400 ))
    case "$n" in 0) echo "$f (hoy)";; 1) echo "$f (hace 1 día)";; *) echo "$f (hace $n días)";; esac
}

echo "Aviso de inicio (hoy es $hoy):"
echo "- PLAN.md se guardó por última vez: $(cuando PLAN.md)"
echo "- ESTADO_ACTUAL.md se guardó por última vez: $(cuando ESTADO_ACTUAL.md)"
sin=$(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')
[ "${sin:-0}" -gt 0 ] && echo "- Hay $sin archivo(s) sin guardar (commit): el chat anterior pudo cortarse a medias. Revisar con git status antes de seguir."
echo "La fecha es la de la copia local (sin git pull). Si algo está viejo, no te fíes de él sin comprobarlo y dilo a Bruno."
exit 0
