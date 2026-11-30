"""Cálculos sencillos para describir una vuelta."""

import pandas as pd


def create_summary(data: pd.DataFrame) -> str:
    """Devuelve un resumen básico de distancia y velocidad."""
    start = data["distance"].iloc[0]
    end = data["distance"].iloc[-1]
    fastest = data.loc[data["speed"].idxmax()]

    lines = [
        "Resumen de telemetría",
        "----------------------",
        f"Muestras válidas: {len(data)}",
        f"Distancia analizada: {end - start:.0f} m",
        f"Velocidad máxima: {fastest['speed']:.1f} km/h",
        f"Distancia de la velocidad máxima: {fastest['distance']:.0f} m",
    ]
    return "\n".join(lines)
