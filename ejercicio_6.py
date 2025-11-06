from typing import List, Dict


def aplicar_descuento(productos: List[Dict[str, float]]) -> List[float]:
    """
    Aplica un 10% de descuento a los precios de una lista de productos usando map y lambda
        productos (List[Dict[str, float]]): Lista de diccionarios con 'nombre' y 'precio'

       List[float]: Lista de precios con descuento aplicado (10% menos).
    """
    return list(map(lambda p: p["precio"] * 0.9, productos))


def main():
    productos = [
        {"nombre": "Camisa", "precio": 50000},
        {"nombre": "Pantalón", "precio": 80000},
        {"nombre": "Zapatos", "precio": 120000}
    ]
    precios_con_descuento = aplicar_descuento(productos)
    print("Precios con 10% de descuento:")
    for i, precio in enumerate(precios_con_descuento):
        print(f"  {productos[i]['nombre']}: ${precio:,.0f}")


if __name__ == "__main__":
    main()