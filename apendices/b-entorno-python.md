---
title: "B. Entorno de Python"
---

# B. Entorno de Python

## Opción recomendada: Google Colab

No hay que instalar nada. Cada cuaderno de aplicación tiene al inicio un enlace para abrirlo en Colab. Después:

1. **Archivo → Guardar una copia en Drive**, para trabajar en una versión propia.
2. **Entorno de ejecución → Ejecutar todas.**

Python es el idioma; Colab es el cuaderno donde se escribe en ese idioma.

## Las librerías del libro

| Librería | Para qué se usa |
|---|---|
| `pandas` | Leer, ordenar y transformar las series |
| `numpy` | Logaritmos, raíces y operaciones numéricas |
| `matplotlib` | Gráficas |
| `statsmodels` | ACF, PACF, ADF, ARIMA, ETS y Ljung-Box |
| `arch` | GARCH (en Colab se instala con `%pip install arch`) |

## Subir un archivo propio a Colab

```python
from google.colab import files
subidos = files.upload()                    # abre el selector de archivos

import pandas as pd
df = pd.read_excel("mi_archivo.xlsx")       # o pd.read_csv("mi_archivo.csv")
df.head()
```

## Instalación local

```bash
python3 -m venv .venv
source .venv/bin/activate        # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter book start
```

Jupyter Book 2 necesita además Node.js.

## Errores frecuentes

| Mensaje | Causa probable |
|---|---|
| `FileNotFoundError` | El archivo no está en la sesión o el nombre no coincide |
| `ModuleNotFoundError: arch` | Falta ejecutar la celda de instalación |
| `KeyError: 'Ventas'` | El nombre de la columna es distinto: revisar `df.columns` |
| `ConvergenceWarning` | El modelo no encontró una solución estable: revisar escala y órdenes |
| Gráfica con fechas desordenadas | Falta convertir la fecha y ordenar el índice |
