from typing import Any

def explorar_estructura(elemento: Any, profundidad: int = 1) -> None:
    if isinstance(elemento, dict):
        for clave, valor in elemento.items():
            explorar_estructura(valor, profundidad + 1)
    elif isinstance(elemento, list) or isinstance(elemento, tuple) or isinstance(elemento, set):
        for item in elemento:
            explorar_estructura(item, profundidad + 1)
    else:
        print(f"Valor: {elemento}, Profundidad: {profundidad}")

estructura = [1, [2, 3], {"a": 4, "b": [5, {"c": 6}]}]
explorar_estructura(estructura)