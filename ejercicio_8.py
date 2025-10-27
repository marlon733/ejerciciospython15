def procesar_texto(texto: str):
    palabras_filtradas = [p for p in texto.upper().split() if len(p) > 5 and p.isupper()]
    longitudes = {p: len(p) for p in palabras_filtradas}
    return palabras_filtradas, longitudes
"""
usamos upper para que comvierta las palabras en mayusculas
usando split para dividir la cadena en cada espacio 
en la funcion_texto, hacemos una list comprehecion donde verifica que tenga mas de 5 letras  pra que pase la codicion
se incluye en la variable lista_filtrada
"""
def main():
    texto = input("Ingresa un texto largo: ")
    palabras, longitudes = procesar_texto(texto)
    print("\nPalabras filtradas:", palabras)
    print(" Longitudes:", longitudes)
if __name__ == "__main__":
    main()