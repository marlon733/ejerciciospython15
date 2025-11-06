import csv
import json
import os
from rich.console import Console
from rich.panel import Panel

console = Console()

ARCHIVO_ESTUDIANTES = "estudiantes.csv"
ARCHIVO_CURSOS = "cursos.json"


def leer_csv(nombre_archivo: str) -> list[dict]:
    """
    Lee un archivo CSV y devuelve una lista de diccionarios,
    donde cada diccionario representa un estudiante con campos 'C1', 'C2' y 'C3'.

        nombre_archivo (str): Nombre del archivo CSV a leer.


    """
    estudiantes = []
    if not os.path.exists(nombre_archivo):
        return estudiantes
    with open(nombre_archivo, mode='r', encoding='utf-8') as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            estudiantes.append(fila)
    return estudiantes


def guardar_csv(nombre_archivo: str, estudiantes: list[dict]):
    """
    Guarda una lista de estudiantes en un archivo CSV
    con los campos 'C1', 'C2' y 'C3'.


    """
    with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as archivo:
        campos = ['C1', 'C2', 'C3']
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        for est in estudiantes:
            escritor.writerow(est)


def leer_json(nombre_archivo: str) -> dict:
    """
    Lee un archivo JSON que contiene un diccionario donde las claves son nombres
    de estudiantes y los valores listas de cursos asociados.


    """
    if not os.path.exists(nombre_archivo):
        return {}
    try:
        with open(nombre_archivo, mode='r', encoding='utf-8') as archivo:
            cursos = json.load(archivo)
        return cursos
    except json.JSONDecodeError:
        console.print(f"[red]Error al decodificar JSON en '{nombre_archivo}'[/red]")
        return {}


def guardar_json(nombre_archivo: str, datos: dict):
    """
    Guarda un diccionario de datos en un archivo JSON con indentación legible.


    """
    with open(nombre_archivo, mode='w', encoding='utf-8') as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


def generar_reporte(estudiantes: list[dict], cursos: dict) -> str:
    """
    Genera un reporte textual donde para cada estudiante se listan los cursos tomados.


    """
    reporte_lines = []
    for est in estudiantes:
        nombre_est = est.get("C1", "Desconocido")
        cursos_tomados = cursos.get(nombre_est, [])
        if cursos_tomados:
            cursos_str = ", ".join(str(curso) for curso in cursos_tomados)
        else:
            cursos_str = "No hay registros de cursos."
        linea = f"Estudiante: {nombre_est}\nCursos: {cursos_str}\n"
        reporte_lines.append(linea)
    return "\n".join(reporte_lines)


def guardar_reporte(nombre_archivo: str, texto: str):
    """
    Guarda un texto en un archivo de texto plano.


    """
    with open(nombre_archivo, mode='w', encoding='utf-8') as f:
        f.write(texto)


def agregar_estudiante_interactivo(estudiantes: list[dict]):
    """
    Permite al usuario agregar múltiples estudiantes de forma interactiva.
    Cada estudiante debe incluir  (nombre), edad (entero) y nota (decimal)

    """
    while True:
        console.print("\n[bold green]Agregar nuevo estudiante[/bold green]")
        nombre = input("Ingrese nombre : ").strip()
        if not nombre:
            console.print("[yellow]Nombre no puede estar vacío.[/yellow]")
            continue

        try:
            c2 = int(input("Ingrese la edad : ").strip())
            c3 = float(input("Ingrese la nota: ").strip())
            estudiantes.append({'C1': nombre, 'C2': c2, 'C3': c3})
            console.print("[green]Estudiante agregado correctamente.[/green]")
        except ValueError:
            console.print("[red]Error: edad debe ser entero y nota decimal.[/red]")
            continue

        mas = input("¿Desea agregar otro estudiante? (s/n): ").strip().lower()
        if mas != 's':
            break


def agregar_cursos_interactivo(cursos: dict):
    """
    Permite al usuario agregar o modificar cursos para estudiantes.
    Pide el nombre del estudiante y lista de cursos separados por coma
        cursos (dict): Diccionario donde se almacenan los cursos por estudiante
    """
    while True:
        console.print("\n[bold green]Agregar o modificar cursos de un estudiante[/bold green]")
        nombre_est = input("Ingrese nombre del estudiante : ").strip()
        if not nombre_est:
            console.print("[yellow]El nombre no puede estar vacío.[/yellow]")
            continue

        cursos_actuales = cursos.get(nombre_est, [])
        console.print(f"Cursos actuales de {nombre_est}: {cursos_actuales if cursos_actuales else 'Ninguno'}")

        cursos_nuevos = input("Ingrese cursos separados por coma: ").strip()
        if cursos_nuevos:
            lista_cursos = [curso.strip() for curso in cursos_nuevos.split(',') if curso.strip()]
            cursos[nombre_est] = lista_cursos
            console.print(f"[green]Cursos actualizados para {nombre_est}.[/green]")
        else:
            console.print("[yellow]No se ingresaron cursos. No se modificó nada.[/yellow]")

        mas = input("¿Desea modificar cursos de otro estudiante? (s/n): ").strip().lower()
        if mas != 's':
            break


def main():
    estudiantes = leer_csv(ARCHIVO_ESTUDIANTES)
    cursos = leer_json(ARCHIVO_CURSOS)

    while True:
        console.print("\n[bold cyan]Gestor y Reporte de Estudiantes y Cursos[/bold cyan]")
        console.print("1. Agregar estudiantes")
        console.print("2. Agregar/modificar cursos de estudiantes")
        console.print("3. Generar y mostrar reporte")
        console.print("4. Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == '1':
            agregar_estudiante_interactivo(estudiantes)
            guardar_csv(ARCHIVO_ESTUDIANTES, estudiantes)

        elif opcion == '2':
            agregar_cursos_interactivo(cursos)
            guardar_json(ARCHIVO_CURSOS, cursos)

        elif opcion == '3':
            reporte = generar_reporte(estudiantes, cursos)
            console.print(Panel(reporte, title="Reporte de Cursos por Estudiante"))
            guardar_reporte("reporte.txt", reporte)
            console.print("[green]Reporte guardado en 'reporte.txt'.[/green]")

        elif opcion == '4':
            console.print("[bold blue]¡Hasta luego![/bold blue]")
            break

        else:
            console.print("[red]Opción inválida. Intenta de nuevo.[/red]")


if __name__ == "__main__":
    main()
