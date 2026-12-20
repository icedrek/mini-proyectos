# AoC 2026 día 8: Word Pass

Reto de [Advent of Code 2026, día 8](https://adventofcode.com/2026/day/8), en Java.

## El reto

A partir de una palabra semilla se genera una cadena larga repitiendo el proceso de
añadir la cadena invertida a continuación de sí misma. La contraseña es un trozo de
esa cadena: dada una posición de inicio y una longitud, hay que devolver ese fragmento.

- **Parte 1:** obtener la contraseña en la posición indicada.
- **Parte 2:** lo mismo, pero con la posición de inicio desplazada en
  100.000.000.000.000, así que construir la cadena entera deja de ser viable.

Ejemplo del enunciado: con la semilla `abcde`, inicio 60 y longitud 8, la contraseña
es `dceacbed`.

## Conceptos

- `StringBuilder` y su método `reverse()` para construir la cadena.
- `substring()` para recortar el trozo pedido.
- Lectura de la entrada del puzle desde fichero (pendiente en la v1).
- Para la parte 2: seguir cada letra hacia atrás hasta la semilla, aprovechando que
  cada bloque nuevo es copia invertida del anterior y los tamaños crecen como
  1+2+3+… (bloques triangulares).

## Versiones

### v1-original (20 de diciembre de 2026)

Primera versión, tal cual la entregué. La parte 1 es correcta en el ejemplo del
enunciado (`abcde`, inicio 60, longitud 8 → `dceacbed`, verificado replicando la
lógica).

Revisión y pendientes para la v2:

- La semilla está fija en el código (`abcde`) y el inicio y la longitud se piden por
  consola, en vez de leer la entrada real del puzle desde un fichero.
- Si la contraseña cae dentro de la semilla, devuelve la semilla entera en vez del
  trozo pedido (con inicio 1 y longitud 3 da `abcde` en vez de `abc`).
- Sin parte 2: con el inicio desplazado en 100.000.000.000.000 no se puede construir
  la cadena; toca seguir cada letra hacia atrás hasta la semilla.
- Sin pruebas con los ejemplos.
- Usa `Integer` donde bastaría el primitivo `int`.

### v2-corregida (20 de diciembre de 2026)

Versión corregida tras la revisión:

- Lee la entrada real desde `word_pass.txt` por etiquetas (`Seed`,
  `Password start`, `Password length`) y la empaqueta en un `record Password`.
- Corregido el trozo dentro de la semilla: ya devuelve el fragmento pedido
  (inicio 1, longitud 3 → `abc`).
- Parte 1 correcta en el ejemplo del enunciado (`abcde`, inicio 60, longitud 8
  → `dceacbed`, verificado replicando la lógica).

La parte 2 no está incluida: decidí cerrar el reto así el 20 de diciembre de
2026 y pasar al siguiente. Tampoco lleva pruebas con los ejemplos.
