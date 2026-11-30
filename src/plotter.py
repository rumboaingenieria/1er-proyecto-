"""Crea una imagen con las señales disponibles de la vuelta."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


SIGNAL_LABELS = {
    "speed": ("Velocidad", "km/h", "tab:blue"),
    "throttle": ("Acelerador", "%", "tab:green"),
    "brake": ("Freno", "%", "tab:red"),
    "ngear": ("Marcha", "marcha", "tab:purple"),
}


def create_plot(data: pd.DataFrame, output_path: str | Path) -> Path:
    """Dibuja las señales del CSV frente a la distancia y guarda un PNG."""
    columns = [column for column in SIGNAL_LABELS if column in data.columns]
    if not columns:
        raise ValueError("No hay señales disponibles para dibujar.")

    destination = Path(output_path).expanduser()
    destination.parent.mkdir(parents=True, exist_ok=True)

    figure, axes = plt.subplots(
        len(columns), 1, figsize=(11, 2.8 * len(columns)), sharex=True, squeeze=False
    )
    for axis, column in zip(axes[:, 0], columns):
        label, unit, color = SIGNAL_LABELS[column]
        values = data[column]
        if column in {"throttle", "brake"} and values.max() <= 1:
            values = values * 100
        axis.plot(data["distance"], values, color=color, linewidth=1.5)
        axis.set_ylabel(unit)
        axis.set_title(label, loc="left", fontsize=10)
        axis.grid(True, alpha=0.3)

    axes[-1, 0].set_xlabel("Distancia (m)")
    figure.suptitle("Telemetría de la vuelta", fontsize=14)
    figure.tight_layout()
    figure.savefig(destination, dpi=150, bbox_inches="tight")
    plt.close(figure)
    return destination
