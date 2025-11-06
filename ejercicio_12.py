import csv
import os
from rich.console import Console
from rich.table import Table

ARCHIVO_CSV_DEFAULT = "estudiantes.csv"


def analizar_csv(nombre_archivo: str, columna: str) -> dict:
    valores = []
    try:
        with open(nombre_archivo, mode='r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                if columna in fila:
                    try:
                        valor = float(fila[columna])
                        valores.append(valor)
                    except ValueError:
                        continue
    except FileNotFoundError:
        raise FileNotFoundError(f"El archivo '{nombre_archivo}' no se encontró.")

    if not valores:
        raise ValueError(f"No se encontraron valores numéricos en la columna '{columna}'.")

    promedio = sum(valores) / len(valores)
    maximo = max(valores)
    minimo = min(valores)

    return {
        'promedio': promedio,
        'maximo': maximo,
        'minimo': minimo
    }


def agregar_estudiante(nombre_archivo: str, c1: str, c2: int, c3: float):
    archivo_existe = os.path.exists(nombre_archivo)
    with open(nombre_archivo, mode='a', newline='', encoding='utf-8') as archivo:
        campos = ['C1', 'C2', 'C3']
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        if not archivo_existe:
            escritor.writeheader()
        escritor.writerow({
            'C1': c1,
            'C2': c2,
            'C3': c3
        })


def mostrar_columnas(nombre_archivo: str):
    try:
        with open(nombre_archivo, mode='r', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)
            encabezados = next(lector)
            return encabezados
    except Exception:
        return []


def main():
    console = Console()
    while True:
        console.print("\n[bold cyan]Analizador y Gestor de Datos CSV[/bold cyan]")
        console.print(f"Archivo CSV utilizado: [green]{ARCHIVO_CSV_DEFAULT}[/green]")
        console.print("1. Analizar columna de un CSV")
        console.print("2. Agregar estudiante al CSV")
        console.print("3. Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            columnas = mostrar_columnas(ARCHIVO_CSV_DEFAULT)
            if columnas:
                console.print(f"Columnas disponibles: [yellow]{', '.join(columnas)}[/yellow]")
            else:
                console.print("[red]No se pudo leer el archivo o está vacío.[/red]")
                continue

            columna = input("Ingresa el nombre de la columna a analizar: ").strip()

            try:
                resultados = analizar_csv(ARCHIVO_CSV_DEFAULT, columna)
                table = Table(title=f"Análisis de la columna '{columna}'")
                table.add_column("Métrica", style="cyan", no_wrap=True)
                table.add_column("Valor", style="magenta")
                table.add_row("Promedio", f"{resultados['promedio']:.2f}")
                table.add_row("Máximo", f"{resultados['maximo']:.2f}")
                table.add_row("Mínimo", f"{resultados['minimo']:.2f}")
                console.print(table)
            except Exception as e:
                console.print(f"[red]Error: {e}[/red]")

        elif opcion == "2":
            c1 = input("Ingresa el valor para C1 (nombre o texto): ").strip().upper()
            try:
                c2 = int(input("Ingresa el valor para C2 (número entero): ").strip().upper())
                c3 = float(input("Ingresa el valor para C3 (número decimal): ").strip().upper())
                agregar_estudiante(ARCHIVO_CSV_DEFAULT, c1, c2, c3)
                console.print("[green]Registro agregado exitosamente.[/green]")
            except ValueError:
                console.print("[red]Error: C2 debe ser entero y C3 debe ser número decimal.[/red]")
            except Exception as e:
                console.print(f"[red]Error: {e}[/red]")

        elif opcion == "3":
            console.print("[bold blue] chao[/bold blue]")
            break

        else:
            console.print("[red]Opción inválida Intenta de nuevo.[/red]")


if __name__ == "__main__":
    main()
