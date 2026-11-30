# Analizador de telemetría de F1

Proyecto inicial en Python para leer datos de telemetría desde un archivo CSV y crear gráficos sencillos de velocidad, acelerador, freno y marcha.

## Qué necesitas

- Python 3.10 o posterior.
- Un archivo CSV con columnas `Distance`, `Speed`, `Throttle`, `Brake` y `nGear`.

Las columnas `Throttle`, `Brake` y `nGear` son opcionales. Si no existen, el programa dibuja solo las señales disponibles. El CSV puede usar `;` o `,` como separador. Los nombres de columnas no distinguen entre mayúsculas y minúsculas.

## Preparación

Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
python -m venv .venv
```

Activa el entorno virtual:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS o Linux
source .venv/bin/activate
```

Instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Uso

Guarda una vuelta de telemetría como CSV y ejecuta:

```bash
python main.py ruta/al/archivo.csv
```

En Windows, por ejemplo:

```bash
python main.py datos\mi_vuelta.csv
```

El programa muestra un resumen y guarda `telemetria.png` dentro de `results/`. Puedes elegir otro nombre:

```bash
python main.py datos/mi_vuelta.csv --salida results/vuelta_rapida.png
```

Si no escribes la ruta del CSV, el programa te la pedirá. Para cerrar la gráfica, cierra su ventana.

## Formato de datos

Una fila por muestra, con distancia en metros y velocidad en km/h, por ejemplo:

```csv
Distance,Speed,Throttle,Brake,nGear
0,120,0.85,0,4
10,124,0.92,0,4
20,128,1,0,5
```

Este ejemplo solo explica el formato: no contiene datos oficiales de una carrera. Usa datos que tengas permiso para utilizar.

## Estructura

```text
f1-telemetry-analyzer/
├── main.py                 # Punto de entrada
├── requirements.txt        # Paquetes necesarios
├── src/
│   ├── __init__.py
│   ├── data_loader.py       # Lectura y comprobación del CSV
│   ├── analyzer.py          # Resumen de la vuelta
│   └── plotter.py           # Gráficos
└── results/
    └── .gitkeep             # Mantiene la carpeta en Git
```

## Cómo subirlo con GitHub Desktop

1. Copia el contenido de esta carpeta a la carpeta local del repositorio que clonaste. Si GitHub Desktop ya muestra el repositorio, usa **Repository > Show in Explorer** para abrir su carpeta.
2. Vuelve a GitHub Desktop y revisa los archivos que aparecen en **Changes**.
3. Escribe un resumen como `Añade analizador inicial de telemetría` y pulsa **Commit to main** (o el nombre de la rama que aparezca).
4. Pulsa **Push origin** para subir el commit a GitHub.

Comprueba que estás en el repositorio correcto antes de confirmar el commit.
