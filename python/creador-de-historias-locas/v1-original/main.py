from enum import Enum
from random import choice

STORY_INIT = [
    ["Había una vez un chico llamado", "que vivía en", "tenía un", "llamado", "y un"],
    ["Una mañana, ", "despertó en", "De pronto apareció su", "llamado", "llevando un"],
    [
        "Un día, ",
        "se encontraba en",
        "Cuando de repente apareció su",
        "que se llamaba",
        "con un",
    ],
]

STORY_MIDDLE = [
    [
        "cogió el",
        "y lo lanzó muy fuerte, ",
        "salió corriendo a buscarlo y como tardaba en volver",
        "fué en su busca.",
    ],
    ["De repente el", "comenzó a vibrar, ", "se asusto y", "tuvo que calmarlo."],
]

STORY_END = Enum(
    "STORY_END",
    [
        ("funny", ["Al final el ", "Se convirtió en un helado gigante"]),
        ("happy", ["Al final todo acabo bien, cogieron el ", "y volvierno a casa."]),
    ],
)


def welcome() -> None:
    print("Bienvenido al generador de historias-locas!")
    print(
        "Vamos a crear una historia a partir de tus respuestas a las siguientes preguntas."
    )


def inputs() -> tuple[str, str, str, str, str]:
    name: str = input("Como se llama el protagonista de nuestra historia?: ")
    if name == "":
        name = "Gabi"
    place: str = input("Donde transcurre la historia?: ")
    if place == "":
        place = "la ciudad"
    pet: str = input(f"{name} tiene una mascota, que animal es?: ")
    if pet == "":
        pet = "cabra"
    pet_name: str = input("Cual es el nombre de su mascota?: ")
    if pet_name == "":
        pet_name = "Bobby"
    tool: str = input("Ingrese un objeto: ")
    if tool == "":
        tool = "martillo"

    print("como prefieres el final de la historia? (1) gracioso o (2) feliz")
    end_option: str = input("Ingrese 1 o 2: ")

    if end_option == "1":
        end = STORY_END.funny
    elif end_option == "2":
        end = STORY_END.happy
    else:
        end = STORY_END.funny

    return name, place, pet, pet_name, tool, end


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

    print(f"{end.value[0]} {tool} {end.value[1]}")


def main():
    welcome()
    inputs_data = inputs()

    while True:
        story(*inputs_data)
        if input("Quieres otra historia? (s/n): ").lower() != "s":
            break
        if input("Quieres cambiar los datos de la historia? (s/n): ").lower() == "s":
            inputs_data = inputs()


if __name__ == "__main__":
    main()
