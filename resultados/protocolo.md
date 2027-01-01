# Protocolo de la prueba (escrito el 1-1-2027, antes de aplicar la clave a la copia)

## Qué se sabe al escribirlo
- La copia v1 de la cifra (`transcripcion/cifra_v1.txt`) se hizo mirando solo la forma de los signos, sin leer el descifrado entre líneas y sin ninguna clave delante. La copia del claro de la 3591,183 (`transcripcion/claro_183_v1.txt`) ya estaba hecha y leída. Antes de ver ninguna clave, al comparar a ojo la cifra con el claro, se había supuesto que *he* = de, *pon* = lo y *H* = el.
- Después, al buscar en Cyphersolver claves con grupos de tres letras, apareció la clave de 1634 de Felipe IV a Santa Cruz (`targets/santacruz1634/vandergalien/4401/key.json`, Craig Vander Galien, CC BY 4.0). Dice «H 13 113 = el Rey de Francia», y la cifra de Turín empieza por «H 13 113». Se consultaron sus valores para unos 60 grupos al comprobar si servía. **La prueba no es ciega para esos grupos**: mide si la clave, tal como está publicada, da el texto de la 183, no si se podía adivinar.

## Prueba 1: la clave publicada, sin cambios, sobre la copia v1
- Clave: valor principal (`primary`) de cada signo de `key.json`, commit af488f1 de Cyphersolver (blob 8b2ec98f). Copia local en `datos/ajenos/santacruz1634/key.json`, SHA-256 4404321f…
- Solo cuentan los grupos de la copia v1 escritos **con letras y cifras corrientes** cuyo nombre sea idéntico al de la clave. Los signos especiales de la copia (#, Ð, Δ, ℮, β, θ, ♈, ♀, ⊏, m~) no se emparejan con los de la clave en esta prueba; dan hueco. Un grupo con «?» entra con su forma sin «?».
- Texto de comparación: el claro de la 3591,183, renglones 1-7 (sin el título), sin lo escrito entre corchetes y sin signos de duda.
- Normalización de los dos lados: minúsculas, sin acentos, solo letras; h fuera; v y u = b; y = i; z y ç = c; letras dobles como una.
- Medida: parecido de difflib (SequenceMatcher.ratio, sin autojunk) entre la salida de la clave y el claro.
- Control negativo 1: 200 claves barajadas. Se reparten los valores de `key.json` al azar entre sus mismos signos (semilla 1633), y se aplican a la misma copia.
- Control negativo 2: la salida de la clave real comparada con un texto castellano ajeno del mismo largo (el principio de nuestra lectura de Doria, 21-12-1585).
- **Pasa** si el parecido real es mayor que el de las 200 barajadas y mayor que el del control negativo 2. **Queda refutada** si alguna barajada iguala o supera el parecido real, o si lo supera el control negativo 2.

## Después de la prueba
- Correcciones de la copia (v2) solo volviendo a mirar la imagen, por la forma del signo, una a una y con su motivo (`transcripcion/decisiones_v2.tsv`). Nunca solo por el sentido.
- Signos especiales: se anota a qué signo de la clave de Vander Galien creemos que corresponde cada uno y por qué. Es **inferido**, porque no hemos visto sus imágenes.
- Grupos que no están en la clave publicada (números del nomenclátor, variantes): valor inferido del claro y marcado como tal. No cuentan como seguros.
- Recuento por palabras enteras: *segura* si todos sus grupos tienen valor en la clave publicada (o en la correspondencia de signos declarada), no llevan «?» y dan la palabra del claro; las demás son huecos o inferidas.
- El descifrado entre líneas se lee al final, como testigo aparte, y se dice en qué coincide y en qué no.
