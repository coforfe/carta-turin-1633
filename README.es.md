# Capítulo en cifra de una carta de Turín, 1633: la clave real de 1634, un año antes

*Archivo General de Simancas, Estado, legajo 3591 (Génova), piezas 181,2 (la cifra) y 183 (su descifrado de la época).*

[English](README.md)

| | |
|:--|:--|
| **Pieza en cifra** | EST,LEG,3591,181,2, [PARES 6174713](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/6174713): «Capítulo cifrado de carta proveniente de Turín…», 1633 |
| **Descifrado de la época** | EST,LEG,3591,183, [PARES 3681402](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3681402): «Cap.º de la carta descifrada de Turín» |
| **Clave** | Clave de 1634 de Felipe IV al marqués de Santa Cruz, reconstruida por **Craig Vander Galien** (Cyphersolver, `targets/santacruz1634`), usada sin cambios |
| **Palabras cifradas** | 59 |
| **Seguras con la clave publicada** | 31 (52,5 %) |
| **Con correspondencias de signos inferidas** | 40 (67,7 %) |
| **Con las palabras de la copia en claro de la época** | 59 (100 %) |
| **Aviso en Cyphersolver** | [#5956](https://github.com/dbourdeau/cyphersolver/issues/5956) |

## Lo que dice

> El Rey de Francia ha escrito a Madama que presto pensaba venir a León [Lyon]. De ello hacen franceses tanto ruido; si bien no es de todo punto cierto, no dejan de afirmarlo, por lo que entienden ser necesaria la vecindad de su Rey para mantener en devoción los aliados, que con la venida del señor Cardenal aflojan del partido.

- «Madama» es, con toda probabilidad, Cristina de Francia, duquesa de Saboya en Turín y hermana de Luis XIII (**inferido**: el capítulo viene de Turín).
- «El señor Cardenal» es el Cardenal-Infante don Fernando, que llegó a Italia en 1633 camino de Flandes. Lo dice la ficha de PARES, y el grupo 146 lleva encima, entre líneas, «S.r Card.l».
- Lo que preocupaba: que Luis XIII se acercara a Lyon para sostener a sus aliados de Italia, que flaqueaban con la llegada del Cardenal-Infante.

## Qué está comprobado, qué es inferido y qué no está verificado

**Comprobado** (visto en el visor de PARES el 1-1-2027, o medido aquí y repetible):
- La 181,2 es un capítulo de 8 renglones de cifra, 129 grupos, con dos renglones de encabezamiento. Sobre cada renglón hay un descifrado entre líneas, tachado, y una raya diagonal cruza toda la cifra. La 183 da el texto en claro.
- La clave de 1634 publicada lee este capítulo. La cifra empieza por «H 13 113», que en esa clave es «el Rey de Francia».
- Prueba de control (`resultados/prueba_control_v2.txt`): la salida de la clave, sin cambios, se parece al claro de la 183 en 0,856. Con 200 claves barajadas, el máximo es 0,353; frente a un texto ajeno, 0,298. Con la copia v1, sin corregir, ya pasaba: 0,803 frente a 0,353.
- Recuento por palabras enteras (`resultados/recuento_v2.txt`): 31 de 59 seguras con la clave tal como está publicada.
- El descifrado entre líneas confirma dos números que no están en la clave publicada: sobre 36 pone «neces.º» y sobre 146, «S.r Card.l».

**Inferido** (con su motivo):
- 9 palabras más salen si se acepta que siete signos especiales de nuestra copia son los que Vander Galien llama Xeq (a), Darc (p), DEL (n), mbar (r), Lloop (a), n4 (c) y Vbig (nulo). Su valor da la palabra de la 183, pero no hemos visto sus imágenes (`transcripcion/correspondencias.tsv`).
- Valores que no están en la clave que usamos (`4401`) y que da la 183: 146 = señor Cardenal, 36 = necesario, 17 = l, 4r = en, tar = xa, tel = se, m = r, β = n, θ = f y pa = la. Varios siguen el patrón de la clave (*tar* = xa como *ter* = xe). **Corrección (1-1-2027, aviso #5956):** otros tres que dábamos como nuevos ya están en otras claves de la misma carpeta de Cyphersolver: 108 = rey (`4403`, `5484`), ir = fi (`5484`) y tun = ru (`4399`, `4402`, `4403`). Lo comprobamos en sus `key.json`.
- **El 17.** En las claves `4402`, `4403` y `5484` el 17 vale *v*, y allí *l* es el 13. Aquí sale dos veces, las dos en «he 17» = *del* («del S[eño]r Card[ena]l», «afloxan del partido»). Lo volvimos a mirar en la imagen el 1-1-2027, con unas 15 veces de aumento. Las dos veces es el mismo signo: un 1 y una figura como un 7 cuya cabeza se cierra en un lazo pequeño, con rabo corto. No es el 13 del renglón 1 («H 13 113»), que lleva los dos senos del 3. Dejamos la copia como está (17) y el valor *l* que pide la 183. Puede ser un signo distinto, un 7 con lazo que las claves publicadas no separan, o un uso propio de esta carta. Sigue siendo inferido.
- Dos deslices del que cifró: «Madana» (*ad* = na) por «Madama», y «tato», sin la n, por «tanto». La 183 además añade un «el» (*el tanto ruido*) que no está en la cifra.
- La fecha, 1633, es la de PARES y la del contexto: la hoja no lleva fecha. Si es así, la clave «de 1634» ya se usaba en 1633, en una carta que llegó de Turín y se archivó con la correspondencia de Francisco de Melo, embajador extraordinario en Génova.

**NO VERIFICADO:**
- El encabezamiento en cifra («Capitulo» + 12 grupos) se lee solo en parte: «de la … de …rado de Turín».
- No hemos leído entero el descifrado entre líneas, porque está tachado. Solo se han comparado los grupos 36, 108 y 146.
- La carta de la que sale el capítulo y quién la escribió.

## La clave y cómo se aplicó

Es un silabario. Cada sílaba tiene un grupo de dos o tres letras y se conserva la vocal: en *pan, pen, pin, pon* = la, le, li, lo, el marco p–n vale l; en *xar, xer, xir, xor* = ta, te, ti, to, el marco x–r vale t. Hay grupos para letras sueltas y números para nombres (113 = rey de Francia). Esa tabla la reconstruyó Craig Vander Galien con las cartas de Felipe IV al marqués de Santa Cruz de 1634-1635 y sus descifrados de la época.

Pasos:
1. Copiar los grupos por su forma, sin leer el interlineado ni tener ninguna clave delante (`transcripcion/cifra_v1.txt`, commit b755a3b).
2. Escribir el protocolo antes de aplicar la clave (`resultados/protocolo.md`, commit 6652649).
3. Aplicarla sin cambios.
4. Corregir 13 grupos de la copia volviendo a mirar la imagen, por la forma (`transcripcion/decisiones_v2.tsv`). Ejemplo: en esta mano la r tiene forma de v (*xor*, *fir*), así que *ril* y *rol* son *sil* y *sol*.
5. Contar.

## Archivos
- `transcripcion/`: copias v1 y v2 de la cifra y del claro, decisiones, correspondencias de signos y reparto en palabras.
- `analisis/`: `aplicar.py`, `prueba_control.py`, `corregir.py` y `recuento.py`. Se ejecutan con `python3 -I analisis/<programa>.py . v2`.
- `resultados/`: protocolo, salidas literales, prueba de control y recuento.
- No se ha descargado ninguna imagen: todo se ha mirado en el visor de PARES.

## Trabajo de otras personas
- **Craig Vander Galien**: la clave de 1634 (`targets/santacruz1634/vandergalien/4401/key.json` en [Cyphersolver](https://github.com/dbourdeau/cyphersolver), commit af488f1; edición en https://github.com/CraigVG/santa-cruz-1632-1634-ciphers, CC BY 4.0). Sin esa tabla, esto sería otra cosa.
- **Brice Dudout**: la clave A de Santa Cruz (`santacruz1630`, K6A), de la misma familia, y el inventario de los papeles de Santa Cruz que cita Vander Galien.
- Cyphersolver, cribado del 4-11-2026 (`research/vetting_2026-11-04`): ya describía las dos piezas y el descifrado de la época.
- No hemos encontrado ninguna lectura anterior de este capítulo con su clave.

## Licencia
Textos y tablas: CC BY 4.0 (`LICENSE-CC-BY-4.0.md`). Código: MIT (`LICENSE`). Imágenes: Ministerio de Cultura, Archivo General de Simancas, vía PARES.
