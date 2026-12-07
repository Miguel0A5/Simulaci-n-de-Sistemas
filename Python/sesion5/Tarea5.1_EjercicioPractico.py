import numpy as np
import pandas as pd
from scipy import stats


def simular_espera_replica(semilla: int, n_clientes: int = 80, lam: float = 0.65, mu: float = 0.80) -> float:
    rng = np.random.default_rng(semilla)
    llegadas = np.cumsum(rng.exponential(1.0 / lam, size=n_clientes))
    servicios = rng.exponential(1.0 / mu, size=n_clientes)

    t_libre = 0.0
    esperas = np.empty(n_clientes)
    for i, (arr, srv) in enumerate(zip(llegadas, servicios)):
        inicio = max(arr, t_libre)
        esperas[i] = inicio - arr
        t_libre = inicio + srv
    return float(np.mean(esperas))


def analizar_replicas(y_replicas: np.ndarray, confianza: float = 0.95) -> dict:
    n = len(y_replicas)
    y_bar = float(np.mean(y_replicas))
    s2 = float(np.var(y_replicas, ddof=1))
    t_crit = float(stats.t.ppf(1.0 - (1.0 - confianza) / 2.0, df=n - 1))
    margen = t_crit * np.sqrt(s2 / n)
    return {
        "n": n,
        "Y_bar": y_bar,
        "S2": s2,
        "t_crit": t_crit,
        "IC_inf": y_bar - margen,
        "IC_sup": y_bar + margen,
    }


def imprimir_transicion_limpia(semilla: int = 42, n_obs: int = 40, warm_up: int = 10, alto: int = 8) -> None:
    """Genera un gráfico ASCII de media móvil con pandas/numpy y resume conceptos en líneas cortas."""
    rng = np.random.default_rng(semilla)
    serie = pd.Series(rng.exponential(1.2, size=n_obs)).rolling(4, min_periods=1).mean()
    niveles = np.linspace(serie.max(), serie.min(), alto)

    print("\n=== 2. PERIODO DE TRANSICIÓN (WARM-UP) VS. ESTADO ESTABLE ===")
    print(f"[Warm-up: obs 1-{warm_up} | Corrida útil / Estado estable: obs {warm_up + 1}-{n_obs}]\n")

    for idx, nivel in enumerate(niveles):
        etiqueta = f"{nivel:5.2f} |" if idx in (0, alto // 2, alto - 1) else "      |"
        fila = "".join(
            "|" if obs == warm_up else ("*" if abs(val - nivel) <= (serie.max() - serie.min()) / (2 * alto) else " ")
            for obs, val in enumerate(serie, start=1)
        )
        print(f"{etiqueta}{fila}")

    print("      +" + "-" * warm_up + "+" + "-" * (n_obs - warm_up) + "> Obs.")
    print(f"       {'Warm-up':^{warm_up}} {'Estado estable':^{n_obs - warm_up}}")

    notas = [
        "Transitorio (warm-up): arranque afectado por condiciones iniciales (sesgo).",
        "Estable (steady-state): régimen estacionario con fluctuaciones estables.",
        "Eliminación de sesgo: truncar/descartar las primeras 'l' obs. (método de Welch).",
    ]
    for linea in notas:
        print(f"  - {linea}")


if __name__ == "__main__":
    replicas_y = np.array([simular_espera_replica(100 + k) for k in range(10)])
    res = analizar_replicas(replicas_y)
    df = pd.DataFrame({"Replica": np.arange(1, len(replicas_y) + 1), "Y_espera_min": np.round(replicas_y, 4)})

    print("\n=== 1. INTERVALO DE CONFIANZA (10 RÉPLICAS) ===")
    print(df.to_string(index=False))
    print(f"Y_bar={res['Y_bar']:.4f} | S^2={res['S2']:.4f} | IC95%=[{res['IC_inf']:.4f}, {res['IC_sup']:.4f}]")
    imprimir_transicion_limpia()