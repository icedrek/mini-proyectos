'''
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
'''
LIST1 = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
LIST2 = [59, 57, 55, 57, 76, 76, 57, 45, 41, 57, 43, 76, 45, 78, 57, 45, 51, 76, 40, 40, 76]
LIST3 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 1, 9, 9, 0, 0, 1, 3, 4, 9, 1]
LIST4 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 2, 1, 1, 9, 9, 2, 0, 1, 3, 4, 9, 1]


def obtener_diccionario(l_input: list) -> dict:
    list_map = {}
    
    for l in l_input:
        if l in list_map:
            list_map[l] += 1
        else:
            list_map[l] = 1
      
    return dict(sorted(list_map.items(), key=lambda item: item[1], reverse=True))


def get_result(d: dict) -> int:
    output = 1
    for k in list(d.keys())[:3]:
        output *= k
    
    return output


def main():
    # Devulve un diccionario, ordenado por valores de mayor a menor
    ord_dict = obtener_diccionario(LIST4)
    
    # Devuelve un entero, resultado de multiplicar las 3 primeras claves del diccionario anterior
    resultado = get_result(ord_dict)
            
    print(resultado)


def test():
    assert obtener_diccionario(LIST1) == {57: 6, 43: 5, 76: 4, 78: 3, 45: 2, 55: 1}, f'Deberia ser: {obtener_diccionario(LIST1)}'
    assert obtener_diccionario(LIST2) == {57: 5, 76: 5, 45: 3, 40: 2, 59: 1, 55: 1, 41: 1, 43: 1, 78: 1, 51: 1}, f'Deberia ser: {obtener_diccionario(LIST2)}'
    assert obtener_diccionario(LIST3) == {1: 5, 9: 4, 0: 3, 3: 2, 4: 2, 2: 1, 5: 1, 6: 1, 7: 1, 8: 1}, f'Deberia ser: {obtener_diccionario(LIST3)}'
    assert obtener_diccionario(LIST4) == {1: 5, 9: 4, 2: 3, 3: 2, 4: 2, 5: 1, 6: 1, 7: 1, 8: 1, 0: 1}, f'Deberia ser: {obtener_diccionario(LIST4)}'
    
    assert get_result(obtener_diccionario(LIST1)) == 186276, f'Deberia ser: {get_result(obtener_diccionario(LIST1))}'
    assert get_result(obtener_diccionario(LIST2)) == 194940, f'Deberia ser: {get_result(obtener_diccionario(LIST2))}'
    assert get_result(obtener_diccionario(LIST3)) == 0, f'Deberia ser: {get_result(obtener_diccionario(LIST3))}'
    assert get_result(obtener_diccionario(LIST4)) == 18, f'Deberia ser: {get_result(obtener_diccionario(LIST4))}'
    
    print('\n*** TEST PASSED ✅ ***\n')

if __name__ == '__main__':
    #main()
    test()
