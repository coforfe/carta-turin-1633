"""Aplica la clave de 1634 de Felipe IV a Santa Cruz (Craig Vander Galien, Cyphersolver, targets/santacruz1634/vandergalien/4401/key.json)
a la copia de EST,LEG,3591,181,2.

Uso: python3 -I analisis/aplicar.py . [v1]  -> resultados/salida_literal_VER.txt
Cada grupo sale como grupo=valor; «=?» si el grupo no está en la clave. Con una tabla de correspondencias
(transcripcion/correspondencias.tsv, si existe y se pide con el tercer argumento «con_signos»), los signos especiales de la copia
se leen con el signo de la clave que se les asigna allí.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
CLAVE = {t: v["primary"] for t, v in json.loads((RAIZ / "datos/ajenos/santacruz1634/key.json").read_text(encoding="utf-8"))["key"].items()}


def correspondencias():
    f = RAIZ / "transcripcion/correspondencias.tsv"
    if not f.exists():
        return {}
    filas = [l.split("\t") for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("# ")]  # «#» solo es el signo
    return {a: b for a, b, *_ in filas[1:]}


def lineas(ruta):
    """[(renglón, [grupos])], sin comentarios; lo que va entre corchetes es texto en claro y se quita."""
    out = []
    for l in Path(ruta).read_text(encoding="utf-8").splitlines():
        if l.startswith("#") or ":" not in l:
            continue
        k, c = l.split(":", 1)
        out.append((k.strip(), [t for t in c.split() if not t.startswith("[")]))
    return out


def dec(t, mapa=None):
    """Valor del grupo t (sin «?»), o None si no está en la clave."""
    b = t.rstrip("?")
    if mapa and b in mapa:
        b = mapa[b]
    return CLAVE.get(b)


if __name__ == "__main__":
    VER = sys.argv[2] if len(sys.argv) > 2 else "v1"
    mapa = correspondencias() if len(sys.argv) > 3 and sys.argv[3] == "con_signos" else None
    out = [f"# Salida literal de la clave de 1634 (Vander Galien) sobre transcripcion/cifra_{VER}.txt"
           + (" con transcripcion/correspondencias.tsv" if mapa else "")]
    for k, g in lineas(RAIZ / f"transcripcion/cifra_{VER}.txt"):
        out.append(f"{k}: " + " ".join(f"{t}={dec(t, mapa) if dec(t, mapa) is not None else '?'}" for t in g))
    suf = "_signos" if mapa else ""
    (RAIZ / f"resultados/salida_literal_{VER}{suf}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))
