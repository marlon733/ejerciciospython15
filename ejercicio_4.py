from typing import List, Callable
import re

def aplicar_validador(datos: List, validador: Callable) -> List:
    return [d for d in datos if validador(d)]

def email_valido(email: str) -> bool:
    return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email) is not None

def mayor_a_10(n: int) -> bool:
    return n > 10

def nombre_valido(nombre: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ ]+", nombre.strip()))
def pedir_opcion() -> str:
    print("1. Email\n2. Número \n3. Nombre")
    try:
        tipo = input("Selecciona una opción (1/2/3): ")
        if tipo not in {"1", "2", "3"}:
            raise ValueError("Opción inválida.")
        return tipo
    except ValueError as e:
        print(f"{e}")
        return pedir_opcion()

"""
creamos una funcion que valide los gmail que ingresen los usuario es_email_valido
se crea una funcion para llamada mayor_a_10 para que el valor digitado sera tipo bool devolvien tru si n es mayor a 10 o false si no lo es
se crea una funcion llamada  nombre_valido para que el nombre que se digite cunado en la cadena de texto se quita los espacios permite loss mayusculas y minusculas letras con tilde y coma
se crea una funcion llamada pedir_opcion para que solo le admite las obciones que se le esten mostrando
"""
def main():

    tipo = pedir_opcion()

    datos = []
    print("Ingresa datos (fin para terminar):")
    while True:
        entrada = input("> ")
        if entrada.lower() == "fin":
            break
        datos.append(entrada)

    if tipo == "1":
        resultado = aplicar_validador(datos, email_valido)
    elif tipo == "2":
        nums = [int(d) for d in datos if d.isdigit()]
        resultado = aplicar_validador(nums, mayor_a_10)
    elif tipo == "3":
        resultado = aplicar_validador(datos, nombre_valido)
    else:
        print("Opción inválida.")
        return

    print("Válidos:", resultado)

if __name__ == "__main__":
    main()