"""Prueba 1 del protocolo (resultados/protocolo.md): la clave de 1634 publicada, sin cambios, sobre la copia de la cifra,
frente al claro de la 3591,183 (claro_183_VER.txt si existe; si no, la v1).

Medida: parecido de difflib entre la salida normalizada de la clave y el claro normalizado (renglones 01-08; el encabezamiento no,
porque la 183 lleva otro título). Control negativo 1: 200 claves con los valores barajados entre sus signos (semilla 1633).
Control negativo 2: la salida real frente al principio de nuestra lectura de Doria, 21-12-1585, del mismo largo.
Uso: python3 -I analisis/prueba_control.py . [v1]  -> resultados/prueba_control_VER.txt
"""
import difflib
import random
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
VER = sys.argv[2] if len(sys.argv) > 2 else "v1"
sys.path.insert(0, str(RAIZ / "analisis"))
import aplicar  # noqa: E402


def norm(t):
    t = re.sub(r"\[[^\]]*\]", "", t.lower())
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-zñç]", "", t).replace("h", "").replace("ç", "c").replace("z", "c").replace("ñ", "n")
    t = t.translate(str.maketrans("vuy", "bbi"))
    return re.sub(r"(.)\1+", r"\1", t)


def parecido(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


cuerpo = [g for k, gs in aplicar.lineas(RAIZ / f"transcripcion/cifra_{VER}.txt") if k.isdigit() for g in gs]
claro = norm(" ".join(l.split(":", 1)[1] for l in (RAIZ / f"transcripcion/claro_183_{VER}.txt" if (RAIZ / f"transcripcion/claro_183_{VER}.txt").exists() else RAIZ / "transcripcion/claro_183_v1.txt").read_text(encoding="utf-8").splitlines()
                      if ":" in l and not l.startswith("#") and l.split(":", 1)[0].strip().isdigit()).replace("?", ""))


def salida(clave):
    return norm("".join(clave.get(g.rstrip("?"), "") for g in cuerpo))


real_txt = salida(aplicar.CLAVE)
real = parecido(real_txt, claro)
rng = random.Random(1633)
signos = list(aplicar.CLAVE)
ctrl = []
for _ in range(200):
    v = [aplicar.CLAVE[s] for s in signos]
    rng.shuffle(v)
    ctrl.append(parecido(salida(dict(zip(signos, v))), claro))
ctrl.sort()
t = (RAIZ / "datos/ajenos/doria1585/lectura_v2.txt").read_text(encoding="utf-8")
doria = norm(re.sub(r"\(\w+\)", "", re.sub(r"^\S+\s", "", t, flags=re.M)))[:len(claro)]
neg2 = parecido(real_txt, doria)
con = sum(1 for g in cuerpo if g.rstrip("?") in aplicar.CLAVE)
n = sum(c >= real for c in ctrl)
pasa = n == 0 and real > neg2
out = [f"Prueba 1: clave de 1634 (Vander Galien, key.json, commit af488f1), sin cambios, sobre transcripcion/cifra_{VER}.txt, renglones 01-08.",
       f"Grupos: {len(cuerpo)}; con el mismo nombre en la clave: {con}. Claro de la 183 normalizado: {len(claro)} letras; salida de la clave: {len(real_txt)} letras.",
       f"Parecido real: {real:.3f}",
       f"200 claves barajadas (semilla 1633): mediana {ctrl[100]:.3f}, máxima {ctrl[-1]:.3f}; iguales o mayores que la real: {n}",
       f"Control negativo 2 (salida real frente a Doria 1585, {len(doria)} letras): {neg2:.3f}",
       f"Resultado: {'PASA' if pasa else 'REFUTADA'}",
       "", "Salida normalizada:", real_txt, "", "Claro normalizado:", claro]
(RAIZ / f"resultados/prueba_control_{VER}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out[:6]))
