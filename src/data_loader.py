"""Carga y valida los datos de telemetría guardados en un CSV."""

from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {"distance", "speed"}
OPTIONAL_COLUMNS = {"throttle", "brake", "ngear"}


def load_telemetry(file_path: str | Path) -> pd.DataFrame:
    """Lee un CSV y devuelve sus columnas con nombres normalizados.

    Se aceptan separadores coma o punto y coma. Distance y Speed son
    obligatorias; las demás señales se muestran si están presentes.
    """
    path = Path(file_path).expanduser()
    if not path.is_file():
        raise FileNotFoundError(f"No existe el archivo: {path}")

    try:
        data = pd.read_csv(path, sep=None, engine="python")
    except (pd.errors.ParserError, UnicodeDecodeError) as error:
        raise ValueError("El archivo no parece ser un CSV legible.") from error

    data.columns = [str(column).strip().lower() for column in data.columns]
    missing = REQUIRED_COLUMNS - set(data.columns)
    if missing:
        names = ", ".join(sorted(missing))
        raise ValueError(f"Faltan columnas obligatorias: {names}.")

    available = REQUIRED_COLUMNS | OPTIONAL_COLUMNS
    data = data[[column for column in data.columns if column in available]].copy()
    for column in data.columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data = data.dropna(subset=["distance", "speed"]).sort_values("distance")
    if data.empty:
        raise ValueError("No hay filas con distancia y velocidad válidas.")

    return data.reset_index(drop=True)
