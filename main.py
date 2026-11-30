"""Punto de entrada para el analizador de telemetría."""

import argparse
from pathlib import Path

from src.analyzer import create_summary
from src.data_loader import load_telemetry
from src.plotter import create_plot


def ask_for_csv_path() -> str:
    """Pide una ruta cuando el usuario no la dio al iniciar el programa."""
    return input("Escribe la ruta del archivo CSV de telemetría: ").strip().strip('"')


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lee un CSV de telemetría y crea un gráfico de la vuelta."
    )
    parser.add_argument(
        "csv",
        nargs="?",
        help="Ruta del archivo CSV (si se omite, el programa la pregunta).",
    )
    parser.add_argument(
        "--salida",
        default="results/telemetria.png",
        help="Ruta de la imagen que se va a guardar (por defecto: results/telemetria.png).",
    )
    args = parser.parse_args()

    csv_path = args.csv or ask_for_csv_path()
    if not csv_path:
        print("No se indicó ningún archivo. Fin del programa.")
        return 1

    try:
        data = load_telemetry(csv_path)
    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"No se pudieron leer los datos: {error}")
        return 1

    print(create_summary(data))
    output_path = Path(args.salida)
    try:
        create_plot(data, output_path)
    except (ValueError, OSError) as error:
        print(f"No se pudo guardar el gráfico: {error}")
        return 1

    print(f"\nGráfico guardado en: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
