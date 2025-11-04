from functools import reduce

""" Función para procesar números ingresados por el usuario"""
def procesar_numeros(entrada_numero):
    try:
        numeros = [int(n.strip()) for n in entrada_numero.split(",")]
        suma = reduce(lambda x, y: x + y, numeros)
        return suma

    except ValueError:
        print(" Error: asegúrate de ingresar solo números separados por comas.")

""" Función para procesar números ingresados por el usuario"""
def procesar_texto(texto):

    palabras = [p.strip() for p in texto.split(",")]
    frase = reduce(lambda x, y: x + y, palabras)
    return frase
""" Funcio en la cual se ejecuta el programa"""
def main():
    entrada_numero = input("Ingresa números separados por comas: ")
    texto = input("Ingresa palabras o frases separadas por comas: ")
    print(f" La suma total es:{procesar_numeros(entrada_numero)}")
    print(f" La frece es:{procesar_texto(texto)}")
if __name__ == "__main__":
    main()
