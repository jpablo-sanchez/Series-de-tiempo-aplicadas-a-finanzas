"""Genera las dos bases SIMULADAS del libro. Semilla fija: siempre da los mismos datos.

Uso: python datos/generar_datos.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

AQUI = Path(__file__).parent


def ventas_mensuales(semilla=2026):
    """Ventas mensuales de una armadora ficticia: tendencia + temporada anual + ruido."""
    rng = np.random.default_rng(semilla)
    fechas = pd.date_range("2018-01-01", "2025-12-01", freq="MS")
    t = np.arange(len(fechas))
    temporada = np.array([-260, -330, 40, -120, 60, -40, -90, -10, -60, 120, 240, 450])
    ruido = np.zeros(len(t))
    choque = rng.normal(0, 70, len(t))
    for i in range(len(t)):
        ruido[i] = (0.55 * ruido[i - 1] if i else 0) + choque[i]
    ventas = 1500 + 24 * t + temporada[fechas.month - 1] + ruido
    return pd.DataFrame({"fecha": fechas, "ventas": ventas.round().astype(int)})


def tipo_de_cambio(semilla=11):
    """Tipo de cambio diario ficticio con un GARCH(1,1) t y un episodio de crisis."""
    rng = np.random.default_rng(semilla)
    fechas = pd.bdate_range("2016-01-01", "2025-12-31")
    omega, alfa, beta, nu = 0.010, 0.08, 0.90, 7
    h, r = omega / (1 - alfa - beta), np.zeros(len(fechas))
    crisis = {pd.Timestamp("2020-03-09") + pd.Timedelta(days=d): s
              for d, s in {0: 3.2, 1: 1.9, 3: 4.1, 7: 2.8, 9: 3.4, 14: -2.6, 17: -2.2}.items()}
    for i, f in enumerate(fechas):
        z = rng.standard_t(nu) * np.sqrt((nu - 2) / nu)
        r[i] = crisis.get(f, z * np.sqrt(h))
        h = omega + alfa * r[i] ** 2 + beta * h
    log_p = np.cumsum(r - r.mean()) / 100
    precio = 18.50 * np.exp(log_p - log_p[-1])
    return pd.DataFrame({"fecha": fechas, "tipo_cambio": precio.round(4)})


if __name__ == "__main__":
    ventas_mensuales().to_csv(AQUI / "ventas_mensuales.csv", index=False)
    tipo_de_cambio().to_csv(AQUI / "tipo_cambio_diario.csv", index=False)
    print("Listo: ventas_mensuales.csv y tipo_cambio_diario.csv")
