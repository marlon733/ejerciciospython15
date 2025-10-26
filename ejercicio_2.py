from typing import Tuple, Dict


def crear_perfil(nombre: str, edad: int, *hobbies: str, **redes_sociales: str) -> str:
    """
   se genera un perfil donde se podra agrgar diferente informacion de usuario
   las cuales seran

    Parámetros:
    - nombre (str): Nombre del usuario.
    - edad (int): Edad del usuario.
    - *hobbies (str): Lista de hobbies del usuario.
    - **redes_sociales (str): Diccionario de redes sociales con el nombre de la red como clave y el usuario como valor.


    """
    perfil = f"\n Nombre: {nombre}\nEdad: {edad}\n"

    if hobbies:
        perfil += "Hobbies:\n"
        for hobby in hobbies:
            perfil += f"  - {hobby}\n"
    else:
        perfil += " Hobbies: No especificados\n"

    if redes_sociales:
        perfil += "Redes Sociales:\n"
        for red, usuario in redes_sociales.items():
            perfil += f"  - {red}: {usuario}\n"
    else:
        perfil += "Redes Sociales: No especificadas\n"

    return perfil
""" 
Retorna:
Perfil formateado con toda la información.
    """

def main():
    print("CREA TU PERFIL DE USUARIOS")

    while True:
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))

        hobbies = []
        print("Ingresa hobbies (escribe 'SALIR' para terminar):")
        while True:
            hobby = input("  Hobby: ")
            if hobby.lower() == "salir":
                break
            hobbies.append(hobby)

        redes = {}
        print("Ingresa redes sociales (escribe 'SALIR' como nombre de red para terminar):")
        while True:
            red = input("  Nombre de la red: ")
            if red.lower() == "SALIR":
                break
            usuario = input(f"  Usuario en {red}: ")
            redes[red] = usuario

        perfil = crear_perfil(nombre, edad, *hobbies, **redes)
        print(perfil)

        continuar = input("¿Deseas crear otro perfil? (s/n): ")
        if continuar.lower() != "s":
            print("ya creaste tus perfiles")
            break


if __name__ == "__main__":
    main()