# Advent of Code 2026 — Día 2: Fulminating Farmland

Segundo reto de la cola de Advent of Code 2026, en Kotlin. Enunciado: <https://adventofcode.com/2026/day/2>

## El reto

Un robot sigue un programa de colores (`r`, `o`, `y`, `g`, `b`, `v`) sobre una serie de puntos que repiten ese ciclo de seis. Empieza en un punto rojo y cada instrucción lo lleva al siguiente punto del color indicado; pedir el color en el que ya está cuesta una vuelta completa de 6. Parte 1: distancia total del programa tal cual viene. Parte 2: reordenando el programa usando cada letra una vez, la distancia más larga posible.

Ejemplos del enunciado para la parte 1: `obbvb` → 16, `roygbv` → 11, `vbgyor` → 30 y `vvvvvv` → 35.

## Conceptos practicados

- Índices dentro de un ciclo con `indexOf()`.
- Condicionales para calcular el salto entre dos posiciones del ciclo, incluido el salto que da la vuelta.
- Pruebas con los ejemplos del enunciado.

## Versiones

### v1-original — entregada el 19 de diciembre de 2026

Primera versión, tal cual se entregó para revisión. Resuelve la parte 1 sobre los cuatro ejemplos escritos en el código, con el enunciado incluido como comentario.

Revisión de la v1:

- El cálculo de la parte 1 es correcto: reproduce los cuatro ejemplos del enunciado (16, 11, 30 y 35) y los casos de una sola instrucción (`r` → 6, `o` → 1, `v` → 5). No se pudo compilar en el entorno de revisión por no haber Kotlin instalado; la lógica se verificó replicándola.
- Pendiente para la v2: leer el programa real desde un fichero de entrada en lugar de los ejemplos fijos, y que `main()` resuelva esa entrada.
- Pendiente para la v2: resolver también la parte 2, reordenar el programa para maximizar la distancia.
- Pendiente para la v2: el fichero mezcla `fun main()` con llamadas sueltas al final (`main()` y `test(lInputs)`), que solo valen en un script `.kts`; en un `.kt` normal no compila. Dejar un único `main()` que llame a las pruebas y resuelva la entrada.
- Mejoras: la distancia entre dos colores se puede unificar en una fórmula con módulo, `(nuevo - actual + 5) % 6 + 1`, que también cubre la primera instrucción partiendo del rojo; las pruebas quedan más claras como pares entrada/esperado con `check()` que con la cadena de `if/else if` comparando contra `lInputs[0..3]`.

### v2-corregida — entregada el 20 de diciembre de 2026

Versión corregida tras la revisión de la v1, tal cual se entregó. Qué cambió:

- Un único `main()`, sin las llamadas sueltas de script al final del fichero.
- Lee el programa real desde `input_day2.txt` (con aviso si el fichero no existe) en lugar de resolver solo los ejemplos fijos.
- Las pruebas son un mapa entrada → esperado (`"obbvb" to 16`, `"roygbv" to 11`, `"vbgyor" to 30`, `"vvvvvv" to 35`) recorrido en un bucle, en lugar de la cadena de `if/else if`.
- El salto entre colores se calcula con módulo, `(nuevo - actual).mod(6)`, con el caso de mismo color costando la vuelta completa de 6; la secuencia vacía devuelve 0.
- La parte 1 es correcta: reproduce los cuatro ejemplos del enunciado (16, 11, 30 y 35). Como en la v1, la lógica se verificó replicándola, sin compilar Kotlin en el entorno de revisión.

La parte 2 (reordenar el programa para maximizar la distancia) no se incluyó: Gabi decidió cerrar el reto así el 20 de diciembre de 2026 y pasar al siguiente de la cola.
