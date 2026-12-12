from enum import Enum
from random import choice

STORY_INIT = [
    ["Había una vez un chico llamado", "que vivía en", "tenía un", "llamado", "y un"],
    ["Una mañana,", "despertó en", "De pronto apareció su", "llamado", "llevando un"],
    [
        "Un día,",
        "se encontraba en",
        "Cuando de repente apareció su",
        "que se llamaba",
        "con un",
    ],
]

STORY_MIDDLE = [
    [
        "Lanzaron el",
        "muy fuerte,",
        "salió corriendo a buscarlo y como tardaba en volver",
        "fué en su busca",
    ],
    ["De repente el", "comenzó a vibrar, ", "se asusto y", "tuvo que calmarlo"],
]

GIROS = [
    "De repente, un giro inesperado ocurrió:",
    "Mientras tanto, un giro inesperado ocurrió:",
    "En ese momento, un giro inesperado ocurrió:",
    "Sin previo aviso, un giro inesperado ocurrió:",
]


class STORY_END(Enum):
    funny = ("El ", "Se convirtió en un helado gigante")
    happy = ("Todo acabo bien, cogieron el ", "y volvierno a casa")
    epic = ("El ", "Resulto ser un objeto mágico para salvar al mundo")
    normal = ("El ", "Se rompió y tuvieron que comprar otro")


def welcome() -> None:
    print("Bienvenido al generador de historias-locas!")
    print(
        "Vamos a crear una historia a partir de tus respuestas a las siguientes preguntas."
    )


def request_data(prompt: str, defecto: str) -> str:
    respuesta = input(prompt).strip()
    return respuesta or defecto


def request_end() -> STORY_END:
    end_option: str = request_data(
        "como prefieres el final de la historia? (1) gracioso (2) feliz (3) épico (4) normal: ",
        "1",
    )

    match end_option:
        case "1":
            end = STORY_END.funny
        case "2":
            end = STORY_END.happy
        case "3":
            end = STORY_END.epic
        case "4":
            end = STORY_END.normal
        case _:
            end = STORY_END.funny

    return end


def inputs() -> tuple[str, str, str, str, str]:
    name: str = request_data(
        "Como se llama el protagonista de nuestra historia?: ", "Gabi"
    )
    place: str = request_data("Donde transcurre la historia?: ", "la ciudad")
    pet: str = request_data("Que animal es su mascota?: ", "cabra")
    pet_name: str = request_data("Cual es el nombre de su mascota?: ", "Bobby")
    tool: str = request_data("Ingrese un objeto?: ", "martillo")

    return name, place, pet, pet_name, tool


def story(
    name: str, place: str, pet: str, pet_name: str, tool: str, end: STORY_END
) -> None:

    story_template = choice(STORY_INIT)
    print(f"{story_template[0]} {name} {story_template[1]} {place}.")
    print(
        f"{story_template[2]} {pet} {story_template[3]} {pet_name} {story_template[4]} {tool}."
    )

    story_template = choice(STORY_MIDDLE)
    print(
        f"{story_template[0]} {tool} {story_template[1]} {pet_name} {story_template[2]} {name} {story_template[3]}."
    )

    print(choice(GIROS))

    print(f"{end.value[0]} {tool} {end.value[1]}")


def main():
    welcome()
    inputs_data = inputs()
    end = request_end()

    while True:
        story(*inputs_data, end)
        respuesta = request_data("¿Quieres otra historia? (s/n): ", "n").lower()

        if respuesta not in {"s", "sí", "si"}:
            print("¡Gracias por jugar! Te espero en la próxima aventura.")
            break

        if (
            request_data(
                "Quieres cambiar los datos de la historia? (s/n): ", "n"
            ).lower()
            == "s"
        ):
            inputs_data = inputs()

        end = request_end()


if __name__ == "__main__":
    main()
