# Duelo de dados contra la computadora

Segundo proyecto en Python: un duelo de dados por consola contra la computadora. En cada una de las cinco rondas se pulsa Enter para lanzar el dado, se ve también la tirada rival y quién suma el punto, hasta proclamar al ganador final.

## El reto

- Jugar exactamente 5 rondas numeradas, esperando a pulsar Enter antes de cada tirada, mostrando la tirada propia y la de la computadora, ambas entre 1 y 6.
- Tras cada ronda, anunciar si se gana, se pierde o hay empate, y mostrar el marcador actualizado; en caso de empate nadie suma.
- Al acabar las 5 rondas, mostrar el marcador final y un mensaje distinto según se gane, se pierda o haya empate.
- Extra: cuando alguien saca un 6, mostrar un mensaje especial de celebración para esa tirada.
- Extra: al terminar, preguntar si se quiere revancha; con «s» empieza otra partida con el marcador a cero y con «n» se despide y termina.

## Conceptos practicados

- Bucle `for` con `range()` para un número fijo de rondas.
- `random.randint` para las tiradas.
- Variables contadoras para el marcador.
- Condicionales `if`/`elif`/`else` para decidir cada ronda y el final.
- Funciones que devuelven valores con `return`.

## Cómo ejecutarlo

```bash
python v1-original/main.py
```

## Versiones

### v1-original — entregada el 13 de diciembre de 2026

Primera versión, tal cual se entregó para revisión. Incluye dados ASCII con animación al tirar, cabecera con ronda y marcador, limpieza de la consola en cada ronda y revancha con el marcador reiniciado.

Revisión de la v1:

- Funciona sin errores: partida completa jugada y comprobados ganar, perder y empatar una ronda, y los tres finales posibles.
- Pendiente para la v2: mostrar el marcador actualizado justo al cerrar cada ronda, y no pedir Enter de «siguiente ronda» tras la quinta.
- Pendiente para la v2: añadir el mensaje especial de celebración cuando alguien saca un 6.
- Pendiente para la v2: mostrar también el valor numérico de cada tirada, no solo los puntos del dado.
- Pendiente para la v2: limpiar el código muerto (la primera versión de `DADOS` entre comillas y `inicio_juego()`, que no se usa) y los nombres que ocultan la propia función `tirada` o el builtin `round`.

### v2-corregida — entregada el 14 de diciembre de 2026

Versión con las correcciones de la revisión de la v1 aplicadas:

- El marcador se actualiza en la propia cabecera al cerrar cada ronda, reescribiendo su línea con secuencias ANSI (`actualizar_puntuacion()`), en lugar de esperar a la cabecera siguiente.
- Ya no se pide Enter de «siguiente ronda» tras la quinta: se anuncia el fin de la partida y se pasa a la puntuación final.
- Mensajes especiales cuando alguien saca un 6, distintos para el usuario y para el ordenador.
- Cada tirada muestra también su valor numérico, no solo los puntos del dado.
- Código muerto eliminado (la primera versión de `DADOS` entre comillas e `inicio_juego()`) y nombres corregidos: `ronda` en lugar de `round`, `valor_dado` en lugar de la variable local `tirada`, y `pintar_dado()` ya no recibe el parámetro `cara` que sobrescribía.
- Anotaciones de tipos en `cabecera()` y `tirada()`, y acento en «PUNTUACIÓN FINAL».

Comprobado jugando una partida completa: victoria 3-1 con un 6 del usuario celebrado y marcador correcto tras cada ronda.
