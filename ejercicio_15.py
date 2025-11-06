import json
import os
from typing import List, Optional, Dict
from rich.console import Console
from rich.table import Table

console = Console()
ARCHIVO_BIBLIOTECA = "biblioteca.json"


def cargar_estado() -> List[Dict[str, Optional[str]]]:
    if not os.path.exists(ARCHIVO_BIBLIOTECA):
        return []
    try:
        with open(ARCHIVO_BIBLIOTECA, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        console.print("[red]Error al leer el archivo JSON. El archivo puede estar corrupto.[/red]")
        return []


def guardar_estado(libros: List[Dict[str, Optional[str]]]) -> None:
    with open(ARCHIVO_BIBLIOTECA, "w", encoding="utf-8") as f:
        json.dump(libros, f, indent=4, ensure_ascii=False)


def generar_nuevo_id(libros: List[Dict[str, Optional[str]]]) -> str:
    """
    Genera un ID nuevo y único para un libro a partir del máximo ID existente.
    Los ID se asumen numéricos.
    """
    max_id = 0
    for libro in libros:
        try:
            libro_id = int(libro.get("libro_id", "0"))
            if libro_id > max_id:
                max_id = libro_id
        except ValueError:
            continue
    return str(max_id + 1).zfill(3)  # rellena con ceros a 3 dígitos


def agregar_libro(libros: List[Dict[str, Optional[str]]]) -> None:
    """
    Permite al usuario agregar un nuevo libro al inventario
    El libro recibirá un ID automático único
    """
    console.print("\n[bold green]Agregar nuevo libro a la biblioteca[/bold green]")
    titulo = input("Ingrese el título del libro: ").strip()
    if not titulo:
        console.print("[red]El título no puede estar vacío.[/red]")
        return

    nuevo_id = generar_nuevo_id(libros)
    nuevo_libro = {
        "libro_id": nuevo_id,
        "titulo": titulo,
        "prestado_a": None
    }
    libros.append(nuevo_libro)
    guardar_estado(libros)
    console.print(f"[green]Libro '{titulo}' agregado con ID {nuevo_id}.[/green]")


def prestar_libro(libro_id: str, nombre_aprendiz: str, libros: List[Dict[str, Optional[str]]]) -> bool:
    """ Marca un libro con un ID como prestado a un aprendiz especificado,
        si el libro está disponible"""

    for libro in libros:
        if libro.get("libro_id") == libro_id:
            if libro.get("prestado_a") is None:
                libro["prestado_a"] = nombre_aprendiz
                return True
            else:
                return False
    return False


def devolver_libro(libro_id: str, libros: List[Dict[str, Optional[str]]]) -> bool:

    """Marca un libro con un ID dado como disponible, no prestado"""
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
    Busca y devuelve libros cuyo título contenga el texto de búsqueda
    sin diferenciar mayúsculas/minúsculas."""
    resultado = []
    query_lower = query.lower()
    for libro in libros:
        titulo = libro.get("titulo", "").lower()
        if query_lower in titulo:
            resultado.append(libro)
    return resultado


def ver_libros_prestados(libros: List[Dict[str, Optional[str]]]) -> List[Dict[str, Optional[str]]]:

    """ Devuelve la lista de libros que están actualmente prestados"""
    return [libro for libro in libros if libro.get("prestado_a") is not None]


def mostrar_libros(libros: List[Dict[str, Optional[str]]], titulo_tabla: str) -> None:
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
    Controla el ciclo principal del programa mostrando un menú para que el usuario
    realice operaciones sobre la biblioteca agregar, prestar, devolver, buscar, ver prestados"""
    libros = cargar_estado()

    while True:
        console.print("\n[bold blue] Mini Sistema de Biblioteca[/bold blue]")
        console.print("1. Agregar libro")
        console.print("2. Prestar libro")
        console.print("3. Devolver libro")
        console.print("4. Buscar libro por título")
        console.print("5. Ver libros prestados")
        console.print("6. Salir")
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            agregar_libro(libros)

        elif opcion == "2":
            libro_id = input("Ingrese ID del libro a prestar: ").strip()
            aprendiz = input("Ingrese nombre del aprendiz: ").strip()
            if prestar_libro(libro_id, aprendiz, libros):
                guardar_estado(libros)
                console.print("[green]Libro prestado correctamente.[/green]")
            else:
                console.print("[red]No se pudo prestar el libro (puede que esté ya prestado o no exista).[/red]")

        elif opcion == "3":
            libro_id = input("Ingrese ID del libro a devolver: ").strip()
            if devolver_libro(libro_id, libros):
                guardar_estado(libros)
                console.print("[green]Libro devuelto correctamente.[/green]")
            else:
                console.print("[red]No se pudo devolver el libro (puede que no esté prestado o no exista).[/red]")

        elif opcion == "4":
            query = input("Ingrese texto para buscar en los títulos: ").strip()
            resultados = buscar_libro(query, libros)
            mostrar_libros(resultados, f"Resultados de búsqueda para '{query}'")

        elif opcion == "5":
            prestados = ver_libros_prestados(libros)
            mostrar_libros(prestados, "Libros actualmente prestados")

        elif opcion == "6":
            console.print("[bold green]Saliendo del sistema. saliste[/bold green]")
            break

        else:
            console.print("[red]Opción inválida. Intente nuevamente.[/red]")


if __name__ == "__main__":
    menu()
