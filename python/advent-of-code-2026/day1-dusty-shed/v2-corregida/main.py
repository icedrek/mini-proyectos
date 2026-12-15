"""
--- Día 1: Cobertizo polvoriento ---
«¿Sabes que hemos tenido un tiempo terrible?», pregunta la elfa, cuyo sombrero casi sale volando mientras te guía hacia las afueras del complejo del Polo Norte. «Los aviones llevan un tiempo sin poder volar, lo que significa que nos estamos quedando sin suministros. Si no conseguimos piezas nuevas pronto, ¡no tendremos tiempo de hacer todos los regalos de Navidad !».
Te guía doblando una esquina hacia un edificio al que nunca has entrado. «Claro, no siempre hemos usado aviones». Casi tropiezas con una larga pieza de metal mientras ella abre lentamente una puerta oxidada en un lateral del edificio. Tu vista tarda unos instantes en acostumbrarse a la oscuridad; al principio, solo distingues polvo y telarañas.
«Eso nos lleva a nuestro plan B». Finalmente logras resolver el misterio de la enorme máquina en medio de la habitación: ¡es un tren navideño gigante! Los elfos se apresuran a limpiar, organizar, cargar y preparar el tren para su partida inmediata.
El Elfo te guía con cuidado a través del caos. «Hay una antigua red ferroviaria que llega a suficientes instalaciones importantes cerca de aquí como para conseguir lo que necesitamos, si te das prisa». Claramente, los Elfos ya han decidido que irás en esta misión.
Para salvar la Navidad, los elfos necesitan que regreses con los suministros que necesitan antes del 12 de diciembre .
Consigue estrellas resolviendo puzles. Cada día habrá dos puzles disponibles; el segundo se desbloquea al completar el primero. Cada puzle otorga una estrella . ¡Buena suerte!
Solo quedan seis tipos de objetos que los elfos deben encontrar y cargar en el tren antes de que pueda partir. Todas las cajas, tanques, contenedores y recipientes están etiquetados con el número de identificación del tipo de objeto que contienen; los elfos incluso han encontrado una lista con el número de identificación de cada contenedor (tu entrada para el acertijo) para que la consultes.
Lamentablemente, aunque es evidente que aquí existía un sistema de gestión de inventario muy cuidadoso, parece que esos registros se han perdido, por lo que nadie recuerda qué significa realmente cada ID.
Te acercas a un grupo de elfos que buscan artilugios, cachivaches y aparatos . No han tenido suerte buscando entre los cientos de cajas, pero uno de los elfos parece recordar que antes tenían muchos aparatos, cachivaches y artilugios.
Quizás haya una forma más rápida de encontrar lo que buscan: identificar los tres identificadores más comunes en la lista. Por ejemplo:
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
En esta lista, los tres identificadores más comunes son 76, 57, y 43. ¡Sin duda, estos son los identificadores de los artilugios, aparatos y dispositivos! (Al multiplicar estos identificadores se obtiene 186276).

Analiza tu lista de identificadores. ¿Qué obtienes si multiplicas los tres identificadores que aparecen con mayor frecuencia?
"""

from collections import Counter
from functools import reduce
from operator import mul


def read_file(file_name: str) -> list[int]:
    with open(file_name, "r") as f:
        output: list[int] = [int(line.rstrip("\n")) for line in f]

    return output


def main():
    # obtener la lista desde el fichero
    id_list: list[int] = read_file("LIST1.txt")

    # Devulve un diccionario
    ord_dict: dict = Counter(id_list)

    # Devuelve un entero, resultado de multiplicar las 3 claves mas usadas del diccionario anterior
    f_more_freq = lambda d: reduce(mul, (k for k, _ in d.most_common(3)), 1)
    prod_ids_more_freq = f_more_freq(ord_dict)

    # Devuelve un entero, resultado de multiplicar las 3 claves menos usadas del diccionario anterior
    f_less_freq: int = lambda d: reduce(mul, (k for k, _ in d.most_common()[:-4:-1]), 1)
    prod_ids_less_freq = f_less_freq(ord_dict)

    print(prod_ids_more_freq, prod_ids_less_freq)


if __name__ == "__main__":
    main()
    # test()
