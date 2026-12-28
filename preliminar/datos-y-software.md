---
title: "Datos y software"
---

# Datos y software

Los cuadernos corren en Google Colab, así que alcanza con un navegador, internet y una cuenta de Google. Si prefieres tu propia computadora, sigue el [apéndice B](../apendices/b-entorno-python.md).

## Tu primera sesión

1. Entra al [capítulo 6](../parte-1/cap-06-aplicacion-financiera-1.ipynb) y sigue el enlace a Colab.
2. Antes de tocar nada, crea tu copia desde el menú **Archivo**. El original es de solo lectura y lo que escribas en él se pierde.
3. Corre las celdas de arriba hacia abajo con `Shift + Enter`. Saltarse una suele ser la causa de los errores.

Colab apaga la sesión si la dejas quieta un rato. Tu cuaderno sigue ahí, pero las variables no: hay que correrlo otra vez desde arriba.

## Con qué se calcula

- **`pandas`** y **`numpy`** leen las series, las ordenan por fecha y las transforman.
- **`matplotlib`** dibuja las gráficas.
- **`statsmodels`** contiene las pruebas de diagnóstico y los modelos ARIMA y ETS.
- **`arch`** estima los modelos GARCH. Es la única que Colab no trae; los capítulos 18 y 22 la instalan por su cuenta.

Los resultados publicados se obtuvieron en diciembre de 2026 con numpy 2.5, pandas 3.1, matplotlib 3.11, statsmodels 0.15 y arch 9.0. Con otras versiones puede moverse algún decimal.

## Una prueba rápida

La celda siguiente fabrica una serie en la que cada valor conserva 60 % del anterior y le pide a un modelo que lo descubra:

```python
import numpy as np
from statsmodels.tsa.arima.model import ARIMA

azar = np.random.default_rng(2026)
serie = [0.0]
for sorpresa in azar.normal(size=2000):
    serie.append(0.6 * serie[-1] + sorpresa)

modelo = ARIMA(serie, order=(1, 0, 0)).fit()
print(f"Memoria estimada: {modelo.params[1]:.2f}")
```

Un resultado cercano a 0.60 indica que todo está en orden. De paso, es una muestra de cómo se pone a prueba un método: con datos cuya respuesta ya se conoce.

## Las dos series del libro

**Ventas mensuales de una armadora ficticia**, de 2018 a 2025. Crecen, repiten una temporada y tienen un pico en diciembre. Se usan en el capítulo 12.

**Tipo de cambio diario ficticio**, de 2016 a 2025. Alterna épocas tranquilas y agitadas, con una crisis en 2020. Se usa en los capítulos 6, 18 y 22.

Ambas son **simuladas**. Se construyeron para que los patrones se distingan bien y para que todo el mundo llegue a los mismos números, así que nada de lo que se concluya sobre ellas describe a una empresa o a un mercado real. Los cuadernos las descargan solos; el [apéndice C](../apendices/c-descripcion-datos.md) explica cómo se generaron y dónde conseguir series reales para tus trabajos.

En el código, `precio` y `ventas` son las series originales, `rend` es el rendimiento diario en porcentaje, `train` y `test` separan entrenamiento y prueba, y `z` dice cuántas desviaciones estándar se movió un día.

## Cuando algo falla

| Lo que ves | Qué hacer |
|---|---|
| `NameError` o una variable que no existe | Volver a correr el cuaderno desde la primera celda |
| No encuentra el módulo `arch` | Ejecutar la celda que lo instala |
| `ConvergenceWarning` | Revisar la escala de los datos o probar un modelo más sencillo |
| Las fechas salen desordenadas en la gráfica | Convertir la columna a fecha y ordenar el índice |
