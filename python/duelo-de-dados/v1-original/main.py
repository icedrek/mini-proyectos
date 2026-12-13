import os
import random
import subprocess
import time

"""
DADOS = [
    [
        "/-------\\",
        "|       |",
        "|   O   |",
        "|       |",
        "\\-------/",
    ],
    [
        "/-------\\",
        "| O     |",
        "|       |",
        "|     O |",
        "\\-------/",
    ],
    [
        "/-------\\",
        "| O     |",
        "|   O   |",
        "|     O |",
        "\\-------/",
    ],
    [
        "/-------\\",
        "| O   O |",
        "|       |",
        "| O   O |",
        "\\-------/",
    ],
    [
        "/-------\\",
        "| O   O |",
        "|   O   |",
        "| O   O |",
        "\\-------/",
    ],
    [
        "/-------\\",
        "| O   O |",
        "| O   O |",
        "| O   O |",
        "\\-------/",
    ],
]
"""

DADOS = [
    "/-------\\ \n|       |\n|   O   |\n|       |\n\\-------/\n",
    "/-------\\ \n| O     |\n|       |\n|     O |\n\\-------/\n",
    "/-------\\ \n| O     |\n|   O   |\n|     O |\n\\-------/\n",
    "/-------\\ \n| O   O |\n|       |\n| O   O |\n\\-------/\n",
    "/-------\\ \n| O   O |\n|   O   |\n| O   O |\n\\-------/\n",
    "/-------\\ \n| O   O |\n| O   O |\n| O   O |\n\\-------/\n",
]


def limpiar_consola():
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "cls"], check=False)
    else:
        subprocess.run(["clear"], check=False)


def cabecera(round, puntuacion_usuario, puntuacion_ordenador):
    print("##################################")
    print("# ¡Bienvenido al juego de dados! #")
    print("##################################\n")
    print(f"          RONDA {round}")
    print("----------------------------------")
    print(f"    USUARIO: {puntuacion_usuario} - ORDENADOR: {puntuacion_ordenador}\n")


def inicio_juego():
    puntuacion_usuario = 0
    puntuacion_ordenador = 0

    limpiar_consola()

    return puntuacion_usuario, puntuacion_ordenador


def tirada(usuario=True):
    if usuario:
        input("TU TURNO. Pulsa ENTER para tirar el dado...")
    else:
        print("Turno del ordenador...")

    tirada = random.randint(1, 6)
    pintar_dado(DADOS, tirada)

    return tirada


def pintar_dado(
    cara: list[str], valor: int, iteraciones: int = 8, retardo: float = 0.15
) -> None:
    # Guardamos la posición justo antes de pintar el dado por primera vez
    # \033[s guarda el cursor y \033[u lo devuelve a esa posición
    print("\033[s", end="", flush=True)

    for i in range(iteraciones):
        cara = random.choice(DADOS)
        # \033[u vuelve al inicio del bloque del dado y \033[J borra desde ahí hacia abajo
        print(f"\033[u\033[J{cara}", end="", flush=True)
        if i < iteraciones - 1:
            time.sleep(retardo)

    cara = DADOS[valor - 1]
    # \033[u vuelve al inicio del bloque del dado y \033[J borra desde ahí hacia abajo
    print(f"\033[u\033[J{cara}", end="", flush=True)
    print()  # Salto de línea final limpio


def fin_ronda(
    tirada_usuario, tirada_ordenador, puntuacion_usuario, puntuacion_ordenador
):
    if tirada_usuario > tirada_ordenador:
        print("¡Has ganado esta ronda!")
        puntuacion_usuario += 1
    elif tirada_usuario < tirada_ordenador:
        print("El ordenador ha ganado esta ronda.")
        puntuacion_ordenador += 1
    else:
        print("¡EMPATE!")

    return puntuacion_usuario, puntuacion_ordenador


def fin_juego(puntuacion_usuario, puntuacion_ordenador):
    limpiar_consola()

    print("##################################")
    print("#       ¡JUEGO  TERMINADO!       #")
    print("##################################\n")
    print(f"        PUNTUACION FINAL")
    print("----------------------------------")
    print(f"    USUARIO: {puntuacion_usuario} - ORDENADOR: {puntuacion_ordenador}\n")

    if puntuacion_usuario > puntuacion_ordenador:
        print("🎉 ¡FELICIDADES! Has ganado el juego.🎉")
    elif puntuacion_usuario < puntuacion_ordenador:
        print("El ordenador ha ganado el juego. ¡Más suerte la próxima vez!")
    else:
        print("¡El juego ha terminado en empate!")


def juego(rondas=5, puntuacion_usuario=0, puntuacion_ordenador=0):
    for ronda in range(1, rondas + 1):
        limpiar_consola()
        cabecera(ronda, puntuacion_usuario, puntuacion_ordenador)

        tirada_usuario = tirada(usuario=True)
        tirada_ordenador = tirada(usuario=False)

        puntuacion_usuario, puntuacion_ordenador = fin_ronda(
            tirada_usuario, tirada_ordenador, puntuacion_usuario, puntuacion_ordenador
        )

        input("Pulsa ENTER para continuar a la siguiente ronda...")

    return puntuacion_usuario, puntuacion_ordenador


def main():
    while True:
        puntuacion_usuario, puntuacion_ordenador = juego()

        fin_juego(puntuacion_usuario, puntuacion_ordenador)

        reiniciar = input("\n¿Quieres probar otra vez? (s/n): ").strip().lower()
        if reiniciar not in ("s", "si", "sí"):
            print("\nGRACIAS POR JUGAR!!!. ¡Hasta la próxima!")
            break


if __name__ == "__main__":
    main()
