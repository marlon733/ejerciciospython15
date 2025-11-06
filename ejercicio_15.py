import json
import os
from typing import List, Optional, Dict
from rich.console import Console
from rich.table import Table

console = Console()
ARCHIVO_BIBLIOTECA = "biblioteca.json"


def cargar_estado() -> List[Dict[str, Optional[str]]]:
    """
    Carga el estado de los libros desde el archivo JSON.

    Returns:
        List[Dict[str, Optional[str]]]: Lista de libros con su estado.
    """
    if not os.path.exists(ARCHIVO_BIBLIOTECA):
        return []
    try:
        with open(ARCHIVO_BIBLIOTECA, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        console.print("[red]Error al leer el archivo JSON. El archivo puede estar corrupto.[/red]")
        return []


def guardar_estado(libros: List[Dict[str, Optional[str]]]) -> None:
    """
    Guarda el estado actualizado de los libros en el archivo JSON.

    Args:
        libros (List[Dict[str, Optional[str]]]): Lista de libros con estado actualizado.
    """
    with open(ARCHIVO_BIBLIOTECA, "w", encoding="utf-8") as f:
        json.dump(libros, f, indent=4, ensure_ascii=False)


def prestar_libro(libro_id: str, nombre_aprendiz: str, libros: List[Dict[str, Optional[str]]]) -> bool:
    """
    Marca un libro como prestado a un aprendiz si está disponible.

    Args:
        libro_id (str): ID del libro a prestar.
        nombre_aprendiz (str): Nombre del aprendiz que recibe el libro.
        libros (List[Dict[str, Optional[str]]]): Lista de libros actual.

    Returns:
        bool: True si el préstamo fue exitoso, False si el libro no está disponible o no existe.
    """
    for libro in libros:
        if libro.get("libro_id") == libro_id:
            if libro.get("prestado_a") is None:
                libro["prestado_a"] = nombre_aprendiz
                return True
            else:
                return False
    return False


def devolver_libro(libro_id: str, libros: List[Dict[str, Optional[str]]]) -> bool:
    """
    Marca un libro como disponible (prestado_a = None).

    Args:
        libro_id (str): ID del libro a devolver.
        libros (List[Dict[str, Optional[str]]]): Lista de libros actual.

    Returns:
        bool: True si la devolución fue exitosa, False si el libro no existe o no estaba prestado.
    """
    for libro in libros:
        if libro.get("libro_id") == libro_id:
            if libro.get("prestado_a") is not None:
                libro["prestado_a"] = None
                return True
            else:
                return False
    return False


def buscar_libro(query: str, libros: List[Dict[str, Optional[str]]]) -> List[Dict[str, Optional[str]]]:
    """
    Busca libros por coincidencia parcial en el título (case insensitive).

    Args:
        query (str): Texto a buscar en los títulos.
        libros (List[Dict[str, Optional[str]]]): Lista de libros para buscar.

    Returns:
        List[Dict[str, Optional[str]]]: Lista de libros que coinciden con la búsqueda.
    """
    resultado = []
    query_lower = query.lower()
    for libro in libros:
        titulo = libro.get("titulo", "").lower()
        if query_lower in titulo:
            resultado.append(libro)
    return resultado


def ver_libros_prestados(libros: List[Dict[str, Optional[str]]]) -> List[Dict[str, Optional[str]]]:
    """
    Devuelve la lista de libros que están actualmente prestados.

    Args:
        libros (List[Dict[str, Optional[str]]]): Lista completa de libros.

    Returns:
        List[Dict[str, Optional[str]]]: Sublista de libros prestados.
    """
    return [libro for libro in libros if libro.get("prestado_a") is not None]


def mostrar_libros(libros: List[Dict[str, Optional[str]]], titulo_tabla: str) -> None:
    """
    Muestra una lista de libros en forma de tabla con la librería rich.

    Args:
        libros (List[Dict[str, Optional[str]]]): Lista de libros a mostrar.
        titulo_tabla (str): Título para la tabla.
    """
    if not libros:
        console.print(f"[yellow]No hay libros para mostrar en '{titulo_tabla}'[/yellow]")
        return

    tabla = Table(title=titulo_tabla)
    tabla.add_column("ID", style="cyan", no_wrap=True)
    tabla.add_column("Título", style="magenta")
    tabla.add_column("Prestado a", style="green", justify="center")

    for libro in libros:
        tabla.add_row(
            libro.get("libro_id", ""),
            libro.get("titulo", ""),
            libro.get("prestado_a") if libro.get("prestado_a") else "-"
        )

    console.print(tabla)


def menu() -> None:
    """
    Función principal que despliega el menú y gestiona las operaciones del sistema.
    """
    libros = cargar_estado()

    while True:
        console.print("\n[bold blue]--- Mini Sistema de Biblioteca ---[/bold blue]")
        console.print("1. Prestar libro")
        console.print("2. Devolver libro")
        console.print("3. Buscar libro por título")
        console.print("4. Ver libros prestados")
        console.print("5. Salir")
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            libro_id = input("Ingrese ID del libro a prestar: ").strip()
            aprendiz = input("Ingrese nombre del aprendiz: ").strip()
            if prestar_libro(libro_id, aprendiz, libros):
                guardar_estado(libros)
                console.print("[green]Libro prestado correctamente.[/green]")
            else:
                console.print("[red]No se pudo prestar el libro (puede que esté ya prestado o no exista).[/red]")

        elif opcion == "2":
            libro_id = input("Ingrese ID del libro a devolver: ").strip()
            if devolver_libro(libro_id, libros):
                guardar_estado(libros)
                console.print("[green]Libro devuelto correctamente.[/green]")
            else:
                console.print("[red]No se pudo devolver el libro (puede que no esté prestado o no exista).[/red]")

        elif opcion == "3":
            query = input("Ingrese texto para buscar en los títulos: ").strip()
            resultados = buscar_libro(query, libros)
            mostrar_libros(resultados, f"Resultados de búsqueda para '{query}'")

        elif opcion == "4":
            prestados = ver_libros_prestados(libros)
            mostrar_libros(prestados, "Libros actualmente prestados")

        elif opcion == "5":
            console.print("[bold green]Saliendo del sistema. ¡Hasta luego![/bold green]")
            break

        else:
            console.print("[red]Opción inválida. Intente nuevamente.[/red]")


if __name__ == "__main__":
    menu()
