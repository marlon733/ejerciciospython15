def crear_contador():
    """
    se hace un contador idependiente para que se aumente cada vez que lo llaman.


    - Una función incrementar es la funcion anidada que al llamarse aumenta y devuelve el conteo.
    """
    conteo = 0

    def incrementar():
        nonlocal conteo
        conteo += 1
        return conteo

    return incrementar

def main():
    print("=== Prueba de contadores independientes ===")

    contador_a = crear_contador()
    contador_b = crear_contador()

    print("Contador A:")
    print(contador_a())
    print(contador_a())
    print(contador_a())


    print("Contador B:")
    print(contador_b())
    print(contador_b())


    print("Contador A nuevamente:")
    print(contador_a())

""" 
se crea dos contadores diferentes

"""
if __name__ == "__main__":
    main()