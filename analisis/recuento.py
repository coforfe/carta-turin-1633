"""Recuento de palabras cifradas de EST,LEG,3591,181,2 (renglones 01-08) con la clave de 1634 (Vander Galien).

Lee transcripcion/cifra_VER.txt y transcripcion/palabras.tsv (lugar, palabra del claro de la 183, grupos). Comprueba que las palabras
recorren la copia entera y en orden. Las filas con palabra «-» son marcas (nulos, rayas de cierre): no cuentan como palabras.
Una palabra del claro con espacios («Rey de Francia») cuenta tantas palabras como tenga.
Clasificación de cada palabra, en dos cuentas:
  (a) estricta: solo grupos con el mismo nombre en key.json;
  (b) con las correspondencias inferidas de signos especiales (transcripcion/correspondencias.tsv).
  segura      todos sus grupos tienen valor, ninguno lleva «?», y la clave da la palabra del claro;
  no coincide todos tienen valor, pero la clave da otra cosa (se dice qué);
  hueco       algún grupo sin valor o dudoso.
Comparación: minúsculas, sin acentos, sin h; v = u = b; y = i; z = ç = c; letras dobles como una.
Uso: python3 -I analisis/recuento.py . [v2]  -> resultados/recuento_VER.txt y resultados/palabras_VER.tsv
"""
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
VER = sys.argv[2] if len(sys.argv) > 2 else "v2"
sys.path.insert(0, str(RAIZ / "analisis"))
import aplicar  # noqa: E402


def norm(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-zñç]", "", t).replace("h", "").replace("ç", "c").replace("z", "c").replace("ñ", "n")
    return re.sub(r"(.)\1+", r"\1", t.translate(str.maketrans("vuy", "bbi")))


def clase(grupos, mapa):
    vals = [aplicar.dec(g, mapa) for g in grupos]
    if any(v is None for v in vals) or any(g.endswith("?") for g in grupos):
        return "hueco", vals
    return "ok", vals


plano = [(k, g) for k, gs in aplicar.lineas(RAIZ / f"transcripcion/cifra_{VER}.txt") if k.isdigit() for g in gs]
mapa = aplicar.correspondencias()
filas, p = [], 0
for l in (RAIZ / "transcripcion/palabras.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    if not l.strip() or l.startswith("#"):
        continue
    lugar, w, gs = l.split("\t")
    gs = gs.split()
    if [x[1] for x in plano[p:p + len(gs)]] != gs or plano[p][0] != lugar:
        sys.exit(f"{lugar} {w}: la copia tiene {plano[p:p + len(gs)]}, no {gs}")
    p += len(gs)
    if w == "-":
        continue
    fila = [lugar, w, " ".join(gs)]
    for m in (None, mapa):
        c, vals = clase(gs, m)
        txt = " ".join(v if v is not None else "?" for v in vals)
        if c == "ok":
            c = "segura" if norm(txt) == norm(w) else "no coincide"
        fila += [txt, c]
    filas.append(fila)
if p != len(plano):
    sys.exit(f"faltan palabras desde {plano[p]}")


def pct(a, b):
    return f"{a} de {b} ({int(1000 * a / b) / 10} %)"


n = lambda f: len(f[1].split())  # noqa: E731
N = sum(n(f) for f in filas)
a = sum(n(f) for f in filas if f[4] == "segura")
b = sum(n(f) for f in filas if f[6] == "segura")
o = [f"Recuento de palabras cifradas, renglones 01-08 de la 181,2, copia {VER}. Porcentajes truncados.",
     f"Palabras cifradas: {N} ({len(filas)} unidades; «Rey de Francia» y «Señor Cardenal» son un solo grupo cada una).",
     f"(a) seguras con la clave de 1634 tal como está publicada: {pct(a, N)}",
     f"(b) seguras también con las correspondencias inferidas de signos especiales: {pct(b, N)}",
     "", "No seguras en (b):"]
o += [f"    {f[6]}: {f[0]} {f[1]} <- {f[2]} = {f[5]}" for f in filas if f[6] != "segura"]
(RAIZ / f"resultados/palabras_{VER}.tsv").write_text(
    "lugar\tpalabra\tgrupos\tclave_publicada\testado_a\tcon_correspondencias\testado_b\n" + "".join("\t".join(f) + "\n" for f in filas),
    encoding="utf-8")
(RAIZ / f"resultados/recuento_{VER}.txt").write_text("\n".join(o) + "\n", encoding="utf-8")
print("\n".join(o))
