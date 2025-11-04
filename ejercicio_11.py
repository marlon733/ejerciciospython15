from rich.console import Console
from rich.table import Table

""" Es el archivo donde se guardara toda la informacion"""
ARCHIVO_TAREAS = "tareas.txt"

""" Abre el erchivo txt en modo agregar,se escribe una nueva tarea y al final se imprime un mensaje
 donde avisa que se agrego"""
def agregar_tarea(tarea: str):
    with open(ARCHIVO_TAREAS, "a", encoding="utf-8") as archivo:
        archivo.write(tarea + "\n")
    print("✅ Tarea agregada.")

"""Abre eñ archivo em modo lector,para ver todo las lineas """
def ver_tareas() -> list[str]:
    try:
        with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as archivo:
            return [linea.strip() for linea in archivo.readlines()]
    except FileNotFoundError:
        return []


def main():
    console = Console()
    while True:
        print("\nGestor de Tareas")
        console.print("1. Ver tareas", style="bold green")
        console.print("2. Agregar tarea", style="bold red")
        console.print("3. Salir", style="bold cyan underline")
        opcion = input("Selecciona una opción (1-3): ")

        if opcion == "1":
            tareas = ver_tareas()
            if tareas:
                tabla = Table(title="Lista de Tareas",style="bold blue")
                tabla.add_column("N°", justify="right", style="bold green")
                tabla.add_column("Tarea", justify="left", style="bold red")
                for i, tarea in enumerate(tareas, start=1):
                    tabla.add_row(str(i), tarea)
                console.print(tabla)
            else:
                console.print(" No hay tareas registradas.", style="bold yellow")

        elif opcion == "2":
            nueva = input("Escribe la nueva tarea: ")
            if nueva.strip():
                agregar_tarea(nueva.strip())
            else:
                print("por favor ingresa una tarea.")

        elif opcion == "3":
            print("muchas gracias")
            break
        else:
            print(" Opción inválida")

# Ejecutar el programa
if __name__ == "__main__":
    main()