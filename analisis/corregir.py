"""Aplica las correcciones de transcripcion/decisiones_v2.tsv (pieza «cifra») a transcripcion/cifra_v1.txt y escribe cifra_v2.txt.
La v1 no se toca. Cada decisión dice qué grupo había en la v1; si no coincide, se para.
La corrección del claro (pieza «claro») se hace a mano en claro_183_v2.txt; aquí solo se comprueba que la v2 la lleva.
Uso: python3 -I analisis/corregir.py .
"""
import sys
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
T = RAIZ / "transcripcion"
dec = [l.split("\t") for l in (T / "decisiones_v2.tsv").read_text(encoding="utf-8").splitlines()[1:]
       if l.strip() and not l.startswith("#")]
lineas = (T / "cifra_v1.txt").read_text(encoding="utf-8").splitlines()
cambios = 0
for pieza, lugar, n, antes, despues, _ in dec:
    if pieza != "cifra":
        if despues not in (T / "claro_183_v2.txt").read_text(encoding="utf-8"):
            sys.exit(f"claro_183_v2.txt no lleva «{despues}»")
        continue
    i = next(k for k, l in enumerate(lineas) if l.startswith(lugar + ":"))
    lug, grupos = lineas[i].split(":", 1)
    g = grupos.split()
    if g[int(n) - 1] != antes:
        sys.exit(f"{lugar} {n}: la v1 tiene {g[int(n) - 1]}, no {antes}")
    g[int(n) - 1] = despues
    lineas[i] = lug + ": " + " ".join(g)
    cambios += 1
cab = [f"# Versión 2: la v1 con las {cambios} correcciones de decisiones_v2.tsv (1-1-2027)."]
(T / "cifra_v2.txt").write_text("\n".join(cab + lineas) + "\n", encoding="utf-8")
print(cambios, "cambios")
