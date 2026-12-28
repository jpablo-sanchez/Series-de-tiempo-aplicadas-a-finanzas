"""Dibuja las figuras de los capítulos. Uso: python figuras/generar_figuras.py"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from statsmodels.tsa.arima.model import ARIMA

AQUI = Path(__file__).parent
DATOS = AQUI.parent / "datos"
AZUL, NARANJA, GRIS, TINTA = "#1F5AA6", "#D9730D", "#6B7280", "#1F2933"
ESTADO = {"Verde": "#2E7D4F", "Amarillo": "#E0A100", "Rojo": "#B42318"}

plt.rcParams.update({
    "figure.dpi": 150, "savefig.bbox": "tight", "font.size": 10, "text.color": TINTA,
    "axes.titlesize": 11, "axes.titlelocation": "left", "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.25, "legend.frameon": False,
})

precio = pd.read_csv(DATOS / "tipo_cambio_diario.csv", parse_dates=["fecha"],
                     index_col="fecha")["tipo_cambio"]
ventas = pd.read_csv(DATOS / "ventas_mensuales.csv", parse_dates=["fecha"],
                     index_col="fecha")["ventas"].asfreq("MS").astype(float)
rend = 100 * np.log(precio).diff().dropna()


def guardar(nombre):
    plt.tight_layout()
    plt.savefig(AQUI / f"{nombre}.png")
    plt.close("all")


def componentes():
    rng = np.random.default_rng(1)
    t = np.arange(60)
    fig, ejes = plt.subplots(1, 3, figsize=(11, 3))
    ejes[0].plot(t, 100 + 1.5 * t + rng.normal(0, 4, 60), color=AZUL)
    ejes[0].set_title("Tendencia: hacia dónde va")
    ejes[1].plot(t, 100 + 18 * np.sin(2 * np.pi * t / 12) + rng.normal(0, 3, 60), color=AZUL)
    ejes[1].set_title("Estacionalidad: qué se repite")
    ejes[2].plot(t, rng.normal(0, np.where((t > 25) & (t < 40), 6, 1.2)), color=AZUL)
    ejes[2].set_title("Volatilidad: qué tanto se mueve")
    for e in ejes:
        e.set_xlabel("Periodo")
    guardar("01-componentes")


def quiebre():
    rng = np.random.default_rng(3)
    t = np.arange(80)
    fig, ejes = plt.subplots(1, 2, figsize=(10, 3), sharey=True)
    ejes[0].plot(t, 120 + rng.normal(0, np.where((t > 35) & (t < 55), 14, 3)), color=AZUL)
    ejes[0].set_title("Volatilidad: se agita y vuelve a su nivel")
    ejes[1].plot(t, np.where(t < 40, 105, 145) + rng.normal(0, 3, 80), color=AZUL)
    ejes[1].axvline(39.5, color=NARANJA, ls="--")
    ejes[1].text(41, 108, "quiebre", color=TINTA)
    ejes[1].set_title("Quiebre: el nivel ya es otro")
    guardar("02-quiebre-volatilidad")


def transformaciones():
    fig, ejes = plt.subplots(3, 1, figsize=(9, 6.2), sharex=True)
    ejes[0].plot(ventas, color=AZUL)
    ejes[0].set_title("Ventas: tendencia y temporada")
    ejes[1].plot(np.log(ventas), color=AZUL)
    ejes[1].set_title("Logaritmo de las ventas: misma forma, escala relativa")
    ejes[2].plot(100 * np.log(ventas).diff(), color=AZUL)
    ejes[2].axhline(0, color=GRIS, lw=1)
    ejes[2].set_title("Diferencia del logaritmo (≈ cambio % mensual): ya no hay tendencia")
    guardar("03-transformaciones")


def firmas_acf():
    rng = np.random.default_rng(5)
    ar = np.zeros(400)
    for i in range(1, 400):
        ar[i] = 0.75 * ar[i - 1] + rng.normal()
    casos = [("Con tendencia", ventas.values, 24), ("AR(1): memoria de un periodo", ar, 24),
             ("Ruido blanco", rng.normal(size=400), 24)]
    fig, ejes = plt.subplots(2, 3, figsize=(11.5, 5.2), sharey=True)
    for j, (titulo, x, k) in enumerate(casos):
        plot_acf(x, lags=k, zero=False, ax=ejes[0, j], title=f"ACF · {titulo}", color=AZUL,
                 vlines_kwargs={"colors": AZUL})
        plot_pacf(x, lags=k, zero=False, method="ywm", ax=ejes[1, j], title=f"PACF · {titulo}",
                  color=AZUL, vlines_kwargs={"colors": AZUL})
    for e in ejes[1]:
        e.set_xlabel("Rezago")
    guardar("04-firmas-acf-pacf")


def atipicos():
    rng = np.random.default_rng(8)
    t = np.arange(36)
    base = 100 + 14 * np.sin(2 * np.pi * t / 12)
    casos = [("Puntual: un dato aislado", {17: 55}),
             ("Contextual: raro para su mes", {20: 27}),
             ("Episodio: varios periodos seguidos", {15: -30, 16: -38, 17: -40, 18: -30, 19: -22})]
    fig, ejes = plt.subplots(1, 3, figsize=(11.5, 3), sharey=True)
    for e, (titulo, extra) in zip(ejes, casos):
        y = base + rng.normal(0, 2, 36)
        for k, v in extra.items():
            y[k] += v
        e.plot(t, y, color=AZUL)
        e.scatter(list(extra), y[list(extra)], color=NARANJA, zorder=3, s=45)
        e.set_title(titulo)
        e.set_xlabel("Mes")
    guardar("05-atipicos")


def arima_sarima():
    train, test = ventas.iloc[:-12], ventas.iloc[-12:]
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.plot(ventas.iloc[-36:], color=GRIS, label="Ventas reales")
    ax.plot(ARIMA(train, order=(1, 1, 1)).fit().forecast(12), color=NARANJA, lw=2,
            label="ARIMA(1,1,1)")
    ax.plot(ARIMA(train, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12)).fit().forecast(12),
            color=AZUL, lw=2, label="SARIMA(0,1,1)(0,1,1)₁₂")
    ax.axvline(test.index[0], color=GRIS, ls=":")
    ax.set_title("El ARIMA no ve la temporada; el SARIMA sí")
    ax.set_ylabel("Unidades")
    ax.legend()
    guardar("06-arima-sarima")


def residuales():
    train = ventas.iloc[:-12]
    casos = [("ARIMA(1,1,1): queda un pico en 12", ARIMA(train, order=(1, 1, 1)).fit().resid[1:]),
             ("SARIMA(0,1,1)(0,1,1)₁₂: parece ruido",
              ARIMA(train, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12)).fit().resid[13:])]
    fig, ejes = plt.subplots(1, 2, figsize=(10, 3), sharey=True)
    for e, (titulo, x) in zip(ejes, casos):
        plot_acf(x, lags=24, zero=False, ax=e, title=titulo, color=AZUL,
                 vlines_kwargs={"colors": AZUL})
        e.set_xlabel("Rezago")
    ejes[0].set_ylabel("ACF de residuales")
    guardar("07-residuales")


def origen_rodante():
    fig, ax = plt.subplots(figsize=(9, 2.8))
    for i in range(5):
        n = 12 + i
        ax.scatter(range(n), [i] * n, color=AZUL, s=42, label="Entrena" if i == 0 else None)
        ax.scatter(range(n, n + 4), [i] * 4, color=NARANJA, marker="D", s=42,
                   label="Evalúa (h = 1 a 4)" if i == 0 else None)
    ax.set_yticks(range(5), [f"Corte {i + 1}" for i in range(5)])
    ax.invert_yaxis()
    ax.set_xticks(range(0, 20, 2), range(1, 21, 2))
    ax.set_xlabel("Mes")
    ax.grid(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.22), ncols=2)
    guardar("08-origen-rodante")


def ewma_ventana():
    t = np.arange(90)
    r = np.full(90, 0.6) * np.where(t % 2, 1, -1)
    r[20] = 4
    s = pd.Series(r)
    fig, ax = plt.subplots(figsize=(9, 3.2))
    ax.plot(s.rolling(21, min_periods=5).std(), color=AZUL, lw=2, label="Ventana de 21 días")
    ax.plot(np.sqrt((s ** 2).ewm(alpha=0.06, adjust=False).mean()), color=NARANJA, lw=2,
            label="EWMA, λ = 0.94")
    ax.annotate("susto de 4 %", (20, 0.62), xytext=(6, 0.95), arrowprops={"arrowstyle": "->"})
    ax.annotate("la ventana lo olvida de golpe", (41, 0.75), xytext=(48, 1.0),
                arrowprops={"arrowstyle": "->"})
    ax.set_title("Un mismo susto en dos memorias distintas")
    ax.set_xlabel("Día")
    ax.set_ylabel("Volatilidad diaria (%)")
    ax.legend()
    guardar("09-ewma-ventana")


def garch_ancla():
    omega, alfa, beta = 0.02, 0.08, 0.90
    h = np.arange(0, 121)
    largo = omega / (1 - alfa - beta)
    fig, ax = plt.subplots(figsize=(9, 3.2))
    for v0, color, nombre in [(4.0, NARANJA, "Después de una tormenta"), (0.25, AZUL, "En plena calma")]:
        ax.plot(h, np.sqrt(largo + (alfa + beta) ** h * (v0 - largo)), color=color, lw=2, label=nombre)
    ax.axhline(1, color=GRIS, ls="--")
    ax.text(60, 1.03, "nivel normal: 1 %", ha="center", color=TINTA)
    ax.set_title("El pronóstico GARCH siempre camina hacia su nivel normal")
    ax.set_xlabel("Días hacia adelante")
    ax.set_ylabel("Volatilidad diaria (%)")
    ax.legend()
    guardar("10-garch-ancla")


def semaforo():
    x = np.linspace(-4, 4, 801)
    y = np.exp(-x ** 2 / 2) / np.sqrt(2 * np.pi)
    zonas = {"Verde": np.abs(x) < 1.65, "Amarillo": (np.abs(x) >= 1.65) & (np.abs(x) < 2.33),
             "Rojo": np.abs(x) >= 2.33}
    fig, ax = plt.subplots(figsize=(9, 3.2))
    for nombre, zona in zonas.items():
        ax.fill_between(x, 0, y, where=zona, color=ESTADO[nombre], alpha=0.85, lw=0)
    ax.text(0, 0.15, "VERDE\n90 % de los días", ha="center", color="white", weight="bold")
    ax.text(2.0, 0.13, "AMARILLO\n8 %", ha="center")
    ax.text(3.0, 0.05, "ROJO\n2 %", ha="center")
    ax.set_xticks([-2.33, -1.65, 0, 1.65, 2.33])
    ax.set_yticks([])
    ax.grid(False)
    ax.set_title("El semáforo sobre una distribución normal (sumando los dos lados)")
    ax.set_xlabel("z = sorpresa del día ÷ σ pronosticada")
    guardar("11-semaforo")


def antes_despues():
    p = precio.iloc[-250:]
    fig, ejes = plt.subplots(1, 2, figsize=(11.5, 3.5))
    ejes[0].plot(p.values, color=AZUL)
    ejes[0].set_title("Antes: «Gráfica de serie»", color=GRIS)
    ejes[1].plot(p, color=AZUL)
    ejes[1].axhline(18.20, color=NARANJA, ls="--")
    ejes[1].text(p.index[150], 17.95, "presupuesto 18.20", ha="center")
    ejes[1].set_title(f"Después: «El dólar cierra en {p.iloc[-1]:.2f}, 1.6 % arriba del presupuesto»")
    ejes[1].set_ylabel("Pesos por dólar")
    ejes[1].tick_params(axis="x", rotation=30)
    ejes[1].text(0, -0.36, "Fuente: datos simulados del libro · corte 31-12-2025",
                 transform=ejes[1].transAxes, fontsize=8, color=GRIS)
    guardar("12-antes-despues")


if __name__ == "__main__":
    for dibuja in (componentes, quiebre, transformaciones, firmas_acf, atipicos, arima_sarima,
                   residuales, origen_rodante, ewma_ventana, garch_ancla, semaforo, antes_despues):
        dibuja()
    print("Listo: 12 figuras")
