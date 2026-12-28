---
title: "Datos y software"
---

# Datos y software

Este capítulo explica con qué se trabaja en el libro: dónde se ejecuta el código, qué bibliotecas de Python se usan, cómo comprobar que todo funciona y de dónde provienen los datos.

**Todo el código del libro se puede ejecutar en Google Colab.** No hay que instalar Python ni programas en la computadora. Quien prefiera trabajar de manera local encuentra las instrucciones en el [apéndice B](../apendices/b-entorno-python.md).

## Qué necesitas

- **Un navegador web** y **una cuenta de Google**.
- **Conexión a internet** mientras trabajas en los cuadernos.

## Las bibliotecas de Python del libro

| Biblioteca | Para qué se usa en el libro | Dónde aparece |
|---|---|---|
| **pandas** | Cargar, ordenar y transformar las series | Todos los cuadernos |
| **NumPy** | Logaritmos, raíces y operaciones numéricas | Todos los cuadernos |
| **Matplotlib** | Gráficas | Todos los cuadernos |
| **statsmodels** | ACF, PACF, ADF, ARIMA, ETS y Ljung-Box | Partes I, II y IV |
| **arch** | GARCH y volatilidad condicional | Partes III y IV |

Una idea ayuda a ubicarlas. **statsmodels** pronostica el *nivel* de una serie y **arch** pronostica la *intensidad* de sus movimientos.

## Cómo abrir y trabajar un cuaderno en Colab

1. **Abre el cuaderno** con el enlace que aparece al inicio de cada *Aplicación Financiera*.
2. **Haz tu propia copia** con *Archivo → Guardar una copia en Drive*. Los cambios sobre el original no se guardan.
3. **Ejecuta las celdas en orden** con `Shift + Enter`, o todas con *Entorno de ejecución → Ejecutar todas*.
4. **Ten presente que la sesión es temporal.** Si se desconecta por inactividad, vuelve a ejecutar desde la primera celda.

Colab ya trae todas las bibliotecas del libro, salvo **arch**. Los cuadernos que la usan la instalan solos en una de sus primeras celdas.

## Verificar que todo funciona

Este código simula una serie con un coeficiente autorregresivo de **0.6** y comprueba que el modelo lo recupera:

```python
import numpy as np
import pandas as pd
import statsmodels
from statsmodels.tsa.arima.model import ARIMA

print("pandas", pd.__version__, "| statsmodels", statsmodels.__version__)

rng = np.random.default_rng(2026)
e = rng.normal(size=2000)
y = np.zeros(2000)
for t in range(1, 2000):
    y[t] = 0.6 * y[t - 1] + e[t]

ajuste = ARIMA(y, order=(1, 0, 0)).fit()
print("Coeficiente estimado:", round(ajuste.params[1], 2))
print("Entorno listo.")
```

Si el coeficiente queda cerca de 0.6, el entorno está listo.

El libro se verificó en diciembre de 2026 con estas versiones:

| Biblioteca | Versión |
|---|---|
| NumPy | 2.5 |
| pandas | 3.1 |
| Matplotlib | 3.11 |
| statsmodels | 0.15 |
| arch | 9.0 |

Con otras versiones, los resultados pueden cambiar ligeramente en los últimos decimales.

## Los datos del libro

Los datos siguen cuatro principios:

1. **Los mismos datos reaparecen.** El tipo de cambio que se diagnostica en el capítulo 6 es el que se presenta al comité en el capítulo 22.
2. **Son simulados y de proceso conocido.** Así se puede comprobar si un método encuentra lo que de verdad hay en la serie. Las conclusiones sobre estos datos no describen a ningún mercado ni empresa real.
3. **Nada que subir a mano.** Cada cuaderno lee las bases desde el repositorio del libro.
4. **Sin datos personales ni confidenciales.**

| Aplicación | Base | Escenario |
|---|---|---|
| **I** (cap. 6) | Tipo de cambio diario | Diagnóstico antes de modelar |
| **II** (cap. 12) | Ventas mensuales | Comparación de ARIMA y ETS para planear inventario |
| **III** (cap. 18) | Tipo de cambio diario | Volatilidad, GARCH y semáforo para una tesorería |
| **IV** (cap. 22) | Tipo de cambio diario | Recomendación para el comité de una empresa que paga en dólares |

El [apéndice C](../apendices/c-descripcion-datos.md) describe cada base y explica cómo trabajar con datos reales del Banco de México, el INEGI o Yahoo Finanzas.

### Cómo se nombran las variables

| Nombre | Qué representa |
|---|---|
| `precio`, `ventas` | La serie en su nivel original |
| `rend` | Rendimiento logarítmico diario, en porcentaje |
| `train`, `test` | Muestras de entrenamiento y de prueba |
| `resid` | Residuales del modelo |
| `sigma` | Volatilidad estimada o pronosticada |
| `z` | Movimiento estandarizado: cuántas σ se movió la serie |

## Problemas frecuentes

| Problema | Causa probable y solución |
|---|---|
| `ModuleNotFoundError: No module named 'arch'` | Falta ejecutar la celda de instalación |
| Las variables «desaparecieron» | La sesión se desconectó. Ejecuta desde la primera celda |
| Un resultado difiere en los últimos decimales | Es normal si las versiones son distintas |
| `ConvergenceWarning` | El modelo no encontró una solución estable. Revisa la escala de los datos y los órdenes |
| Perdí mis cambios | Trabajaste sobre el original. Guarda antes una copia en Drive |

```{admonition} Declaración de asistencia de IA
:class: note
Este libro y su repositorio son elaborados con **asistencia de inteligencia artificial**, bajo la autoría, dirección académica, revisión y responsabilidad del Mtro. Pablo Sánchez (Universidad de Guadalajara).
```
