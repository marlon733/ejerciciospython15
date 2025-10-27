

tasa_iva = 0.19

def calcular_iva(precio_base: float) -> float:
    return precio_base * tasa_iva
def actualizar_tasa_iva(nueva_tasa: float):
    global tasa_iva
    tasa_iva = nueva_tasa
    print(f" actualizada a {tasa_iva:.2f}")



"""
funcion calcular_iva es la que nos ayuda hacer el calculo del iva que se digite

funcion actualizar_taza_iva,la cual es la que hacer que se modifique la taza por la que ingresan
ya que tasa_iva la comvertimos en una variable global la cual se puede modificar
"""
def main():
    print("calculador del iva")
    try:
        precio = float(input("Ingresa el precio base: "))
        print(f"IVA con tasa actual ({tasa_iva:.2f}): {calcular_iva(precio):,.2f}")

        cambiar = input("¿Deseas cambiar la tasa de IVA? (si/no): ").lower()
        if cambiar == "si":
            nueva = float(input("Ingresa la nueva tasa : "))
            actualizar_tasa_iva(nueva)
            print(f"Nuevo IVA: {calcular_iva(precio):,.2f}")
        else:
            print("No se modificó la tasa. Fin del cálculo")

    except ValueError:
        print("Entrada inválida, Asegúrate de ingresar números válidos")
if __name__ == "__main__":
    main()