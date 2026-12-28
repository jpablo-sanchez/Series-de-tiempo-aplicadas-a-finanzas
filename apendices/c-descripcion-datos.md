---
title: "C. Descripción de los datos"
---

# C. Descripción de los datos

:::{important}
Las dos bases del libro son **simuladas**. Se construyeron para que los patrones se vean con claridad y para que cualquier persona obtenga los mismos resultados. No describen a ninguna empresa ni al tipo de cambio real, y sus fechas no corresponden a eventos reales.
:::

## `datos/ventas_mensuales.csv`

| Columna | Descripción |
|---|---|
| `fecha` | Primer día del mes, de enero de 2018 a diciembre de 2025 (96 meses) |
| `ventas` | Unidades vendidas por una armadora ficticia |

Se generó como la suma de una tendencia lineal, una temporada anual con pico en diciembre y un ruido con memoria de un mes. Se usa en los capítulos 3 y del 7 al 12.

## `datos/tipo_cambio_diario.csv`

| Columna | Descripción |
|---|---|
| `fecha` | Días de lunes a viernes, de enero de 2016 a diciembre de 2025 (2,609 días) |
| `tipo_cambio` | Pesos por dólar, ficticio, con último valor de 18.50 |

Se generó con un proceso GARCH(1,1) con distribución t y se le agregó un episodio de crisis en marzo de 2020. Se usa en los capítulos 2, 6 y del 13 al 22.

## Cómo se reproducen

```bash
python datos/generar_datos.py
python figuras/generar_figuras.py
```

## Usar datos reales

Para los trabajos del curso se recomienda una serie real:

| Fuente | Qué ofrece |
|---|---|
| Banco de México, Sistema de Información Económica | Tipo de cambio FIX, tasas de interés |
| INEGI, Banco de Información Económica | Inflación, PIB, producción |
| Yahoo Finanzas, con la librería `yfinance` | Precios diarios de acciones, índices y divisas |

```python
# %pip install -q yfinance
import yfinance as yf

precio = yf.download("MXN=X", start="2016-01-01", auto_adjust=True)["Close"].squeeze().dropna()
```

Algunas claves de Yahoo Finanzas: `MXN=X` (dólar), `EURMXN=X` (euro), `^MXX` (IPC), `WALMEX.MX`, `BIMBOA.MX`, `GC=F` (oro). Para un trabajo formal, la fuente oficial del tipo de cambio es el Banco de México. En todos los casos se anota la fecha de descarga y se guarda una copia.
