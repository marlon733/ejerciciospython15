import json
import os
from rich.console import Console
from rich.table import Table

ARCHIVO_INVENTARIO = "inventario.json"
console = Console()


def cargar_inventario() -> list[dict]:
    """Carga el inventario desde un archivo JSON, si existe; si no, devuelve lista vacía."""
    if not os.path.exists(ARCHIVO_INVENTARIO):
        return []
    with open(ARCHIVO_INVENTARIO, "r", encoding="utf-8") as f:
        try:
            inventario = json.load(f)
            return inventario
        except json.JSONDecodeError:
            return []


def guardar_inventario(inventario: list[dict]):
    """Guarda el inventario en un archivo JSON."""
    with open(ARCHIVO_INVENTARIO, "w", encoding="utf-8") as f:
        json.dump(inventario, f, indent=4, ensure_ascii=False)


def mostrar_inventario(inventario: list[dict]):
    """Muestra el inventario en tabla usando rich."""
    if not inventario:
        console.print("[yellow]El inventario está vacío.[/yellow]")
        return
    tabla = Table(title="Inventario de Productos")
    tabla.add_column("ID", style="cyan", no_wrap=True)
    tabla.add_column("Producto", style="magenta")
    tabla.add_column("Cantidad", justify="right", style="green")
    tabla.add_column("Precio Unitario", justify="right", style="green")

    for prod in inventario:
        tabla.add_row(
            str(prod.get("id", "")),
            prod.get("nombre", ""),
            str(prod.get("cantidad", 0)),
            f"${prod.get('precio', 0):.2f}"
        )
    console.print(tabla)


def agregar_producto(inventario: list[dict], nombre: str, cantidad: int, precio: float):
    """Agrega un nuevo producto al inventario, asignando un ID único."""
    max_id = max((prod.get("id", 0) for prod in inventario), default=0)
    nuevo_producto = {
        "id": max_id + 1,
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio
    }
    inventario.append(nuevo_producto)
    console.print(f"[green]Producto '{nombre}' agregado con ID {nuevo_producto['id']}[/green]")


def vender_producto(inventario: list[dict], id_producto: int, cantidad_vendida: int):
    """Realiza la venta descontando cantidad. Verifica stock disponible."""
    for prod in inventario:
        if prod.get("id") == id_producto:
            if prod.get("cantidad", 0) >= cantidad_vendida:
                prod["cantidad"] -= cantidad_vendida
                console.print(f"[green]Venta realizada: {cantidad_vendida} unidades de '{prod['nombre']}'[/green]")

                if prod["cantidad"] == 0:
                    console.print(f"[yellow]El producto '{prod['nombre']}' se ha agotado.[/yellow]")
                return
            else:
                console.print(
                    f"[red]No hay suficiente stock para vender {cantidad_vendida} unidades. Disponibles: {prod.get('cantidad', 0)}[/red]")
                return
    console.print(f"[red]No se encontró producto con ID {id_producto}[/red]")


def modificar_producto(inventario: list[dict], id_producto: int, nuevo_nombre: str = None, nueva_cantidad: int = None,
                       nuevo_precio: float = None):
    """Modifica datos del producto indicado por ID."""
    for prod in inventario:
        if prod.get("id") == id_producto:
            if nuevo_nombre is not None:
                prod["nombre"] = nuevo_nombre
            if nueva_cantidad is not None:
                prod["cantidad"] = nueva_cantidad
            if nuevo_precio is not None:
                prod["precio"] = nuevo_precio
            console.print(f"[green]Producto con ID {id_producto} modificado correctamente.[/green]")
            return
    console.print(f"[red]No se encontró producto con ID {id_producto}[/red]")


def main():
    inventario = cargar_inventario()
    while True:
        console.print("\n[bold cyan]Gestor de Inventario[/bold cyan]")
        console.print("1. Mostrar Inventario")
        console.print("2. Agregar Producto")
        console.print("3. Vender Producto")
        console.print("4. Modificar Producto")
        console.print("5. Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            mostrar_inventario(inventario)

        elif opcion == "2":
            nombre = input("Nombre del producto: ").strip()
            try:
                cantidad = int(input("Cantidad inicial: ").strip())
                precio = float(input("Precio unitario: ").strip())
                agregar_producto(inventario, nombre, cantidad, precio)
                guardar_inventario(inventario)
            except ValueError:
                console.print("[red]Cantidad debe ser entero y precio número decimal.[/red]")

        elif opcion == "3":
            try:
                id_prod = int(input("ID del producto a vender: ").strip())
                cantidad_v = int(input("Cantidad a vender: ").strip())
                vender_producto(inventario, id_prod, cantidad_v)
                guardar_inventario(inventario)
            except ValueError:
                console.print("[red]ID y Cantidad deben ser números enteros.[/red]")

        elif opcion == "4":
            try:
                id_mod = int(input("ID del producto a modificar: ").strip())
                nuevo_nombre = input("Nuevo nombre (Enter para dejar igual): ").strip()
                nuevo_nombre = nuevo_nombre if nuevo_nombre else None
                cantidad_str = input("Nueva cantidad (Enter para dejar igual): ").strip()
                nueva_cantidad = int(cantidad_str) if cantidad_str else None
                precio_str = input("Nuevo precio (Enter para dejar igual): ").strip()
                nuevo_precio = float(precio_str) if precio_str else None
                modificar_producto(inventario, id_mod, nuevo_nombre, nueva_cantidad, nuevo_precio)
                guardar_inventario(inventario)
            except ValueError:
                console.print("[red]Valores de cantidad y precio deben ser numéricos válidos.[/red]")

        elif opcion == "5":
            console.print("[bold blue]¡Hasta luego![/bold blue]")
            break

        else:
            console.print("[red]Opción inválida, intenta de nuevo.[/red]")


if __name__ == "__main__":
    main()
