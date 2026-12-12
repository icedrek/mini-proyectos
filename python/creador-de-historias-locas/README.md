# Creador de historias locas

Primer proyecto en Python: un programa de consola que hace unas preguntas divertidas y, con las respuestas, inventa una mini historia diferente cada vez.

## El reto

- Saludar y pedir al menos cuatro datos: un nombre, un lugar, un animal y un objeto.
- Mostrar una historia de al menos tres frases que use los datos introducidos.
- Incluir un giro sorpresa elegido al azar de una lista con al menos cuatro opciones distintas.
- Si una respuesta se deja vacía, usar un valor por defecto divertido.
- Preguntar si se quiere otra historia: repetir si la respuesta es afirmativa y despedirse si no lo es.

## Conceptos practicados

- Entrada con `input()` y salida con `print()` y f-strings.
- Listas y elección al azar con `random.choice()`.
- Decisiones con `if`/`else` para los valores por defecto.
- Bucle `while` para repetir el juego.
- Organización del programa en funciones pequeñas.

## Cómo ejecutarlo

```bash
python v1-original/main.py
```

## Versiones

### v1-original — entregada el 12 de diciembre de 2026

Primera versión, tal cual se entregó para revisión. Además de lo pedido, añade el nombre de la mascota, permite elegir entre un final gracioso o uno feliz y, al repetir, deja conservar o cambiar los datos de la historia.

Revisión de la v1:

- Funciona sin errores con datos normales, con respuestas vacías y con una opción de final no válida.
- Pendiente para la v2: ampliar el giro sorpresa a al menos cuatro opciones elegidas al azar.
- Pendiente para la v2: añadir la despedida al terminar y aceptar respuestas como «sí» además de «s».
- Pendiente para la v2: corregir la anotación de tipos de `inputs()`, que devuelve seis valores y el último es un `STORY_END`.
- Pendiente para la v2: pulir espacios y puntos duplicados, la concordancia de género y la ortografía de las plantillas y preguntas.

### v2-corregida — pendiente

Se añadirá cuando se apliquen las correcciones de la revisión, explicando aquí qué cambió respecto a la v1.
