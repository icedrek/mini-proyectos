# Advent of Code 2026 — Día 1: Dusty Shed

Primer reto de la cola de Advent of Code 2026, en Python. Enunciado: <https://adventofcode.com/2026/day/1>

## El reto

Hay una lista de identificadores de contenedores, uno por línea. Parte 1: multiplicar los tres identificadores que aparecen con mayor frecuencia. Parte 2: multiplicar los tres que aparecen con menor frecuencia. En el ejemplo del enunciado, la parte 1 da 57 × 43 × 76 = 186276.

## Conceptos practicados

- Conteo de frecuencias con un diccionario.
- Ordenación por valor con `sorted()` y una función `lambda`.
- Pruebas con `assert` sobre varias listas, incluida la del ejemplo.

## Cómo ejecutarlo

```bash
python v1-original/day1.py
cd v2-corregida && python main.py
```

Tal cual está entregada, la v1 ejecuta sus pruebas (`test()`) y muestra `TEST PASSED`. La v2 lee `LIST1.txt` (la lista del ejemplo) desde su propia carpeta e imprime los resultados de las dos partes: `186276 193050`.

## Versiones

### v1-original — entregada el 14 de diciembre de 2026

Primera versión, tal cual se entregó para revisión. Resuelve la parte 1 sobre listas escritas en el propio código, con el enunciado incluido como comentario y pruebas para cuatro listas.

Revisión de la v1:

- El algoritmo de la parte 1 es correcto: con la lista del ejemplo obtiene {57: 6, 43: 5, 76: 4, 78: 3, 45: 2, 55: 1} y el producto 186276 que pide el enunciado. Las pruebas pasan.
- Pendiente para la v2: leer la entrada real del puzle desde un archivo en lugar de listas fijas, y que `main()` resuelva esa entrada (ahora usa `LIST4` y ni siquiera se llama: se ejecuta `test()`).
- Pendiente para la v2: resolver también la parte 2, los tres identificadores menos frecuentes.
- Pendiente para la v2: las pruebas comparan diccionarios con `==`, que en Python ignora el orden de las claves, así que no comprueban que la ordenación sea la esperada; y el mensaje de los `assert` muestra el valor obtenido, no el esperado.
- Mejora opcional: `collections.Counter` hace el conteo y `most_common(3)` da directamente los tres más frecuentes; `math.prod()` multiplica la lista sin bucle manual.

### v2-corregida — entregada el 15 de diciembre de 2026

Versión con las correcciones de la revisión y las mejoras opcionales aplicadas:

- Lee la entrada desde `LIST1.txt`, convirtiendo cada línea a `int` al leer, con lo que desaparece la mezcla de claves `str`/`int` que en una versión intermedia dejaba todas las frecuencias a 1.
- Resuelve las dos partes: tres identificadores más frecuentes y tres menos frecuentes.
- El conteo manual se sustituye por `collections.Counter` y `most_common()`, y el producto se calcula con `functools.reduce()` y `operator.mul`.
- `main()` es lo que se ejecuta; las listas de prueba de la v1 ya no están en el código.

Comprobado ejecutándola con `LIST1.txt`: imprime `186276 193050`, los resultados esperados de las dos partes para el ejemplo.
