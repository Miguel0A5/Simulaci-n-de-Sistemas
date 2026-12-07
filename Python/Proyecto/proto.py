"""
prototipo_super_orizaba.py
Prototipo temprano (versión ultracompacta) — Supermercado "Súper Orizaba"
Un solo archivo, sin menús, con las funciones esenciales de cada unidad.
"""

from collections import Counter
import math
import numpy as np
import pandas as pd
from scipy import stats


# --- 1. Unidad 3: Generador Congruencial Lineal Mixto ---
def lcg_mixto(x0=27, a=17, c=43, m=256, n=120):
    xi = x0 % m
    numeros = []
    for _ in range(n):
        xi = (a * xi + c) % m
        numeros.append(xi / m)
    return numeros


# --- 2. Unidad 4: Pruebas Estadísticas Esenciales (Recortadas) ---
def prueba_promedios(u, alpha=0.05):
    n = len(u)
    media = float(np.mean(u))
    z0 = (media - 0.5) / (1.0 / np.sqrt(12.0 * n))
    z_crit = float(stats.norm.ppf(1.0 - alpha / 2.0))
    return media, float(z0), z_crit, abs(z0) <= z_crit


def prueba_ks(u, alpha=0.05):
    n = len(u)
    ord_u = np.sort(np.asarray(u, dtype=float))
    idx = np.arange(1, n + 1, dtype=float)
    d_calc = float(max(np.max(idx / n - ord_u), np.max(ord_u - (idx - 1.0) / n)))
    d_crit = float(stats.ksone.ppf(1.0 - alpha / 2.0, n))
    return d_calc, d_crit, d_calc <= d_crit


def prueba_poker_3(u, alpha=0.05):
    td, p1, t = 0, 0, 0
    for r in u:
        pat = sorted(Counter(f"{r:.3f}".split(".")[1][:3]).values(), reverse=True)
        if pat == [1, 1, 1]:
            td += 1
        elif pat == [2, 1]:
            p1 += 1
        else:
            t += 1
    obs = np.array([td, p1, t], dtype=float)
    esp = len(u) * np.array([0.72, 0.27, 0.01])
    chi0 = float(np.sum((obs - esp) ** 2 / esp))
    chi_crit = float(stats.chi2.ppf(1.0 - alpha, 2))
    return obs.astype(int).tolist(), chi0, chi_crit, chi0 <= chi_crit


def prueba_corridas(u, alpha=0.05):
    signos = ["+" if r >= 0.5 else "-" for r in u]
    corridas = 1 + sum(1 for i in range(1, len(signos)) if signos[i] != signos[i - 1])
    n1, n2, n = signos.count("+"), signos.count("-"), len(u)
    mu = ((2.0 * n1 * n2) / n) + 1.0
    var = (2.0 * n1 * n2 * (2.0 * n1 * n2 - n)) / ((n ** 2) * (n - 1.0))
    z0 = float((corridas - mu) / np.sqrt(var))
    z_crit = float(stats.norm.ppf(1.0 - alpha / 2.0))
    return corridas, float(mu), z0, abs(z0) <= z_crit


# --- 3. Unidad 5: Variables Aleatorias No-Uniformes ---
def inversa_exponencial(u, lam=0.65):
    return [-math.log(1.0 - min(max(r, 1e-9), 1.0 - 1e-9)) / lam for r in u]


def composicion_cobro(pares_r, prob_rapida=0.40):
    salida = []
    for r1, r2 in pares_r:
        if r1 < prob_rapida:
            salida.append(("Rápida", 1.0 + 2.0 * r2))   # U(1, 3) min
        else:
            salida.append(("Normal", 4.0 + 5.0 * r2))   # U(4, 9) min
    return salida


def aceptacion_rechazo(u, objetivo=6):
    aceptados, intentos, idx = [], 0, 0
    while len(aceptados) < objetivo and idx + 1 < len(u):
        r1, r2 = u[idx], u[idx + 1]
        idx += 2
        intentos += 1
        if r2 <= (r1 ** 2):  # f(x) = 3x^2, M = 3
            aceptados.append(round(r1, 4))
    return aceptados, intentos


# --- 4. Unidades 1 & 7: Colas Base y Simulación Súper Orizaba ---
def simular_cola_base():
    llegadas, servicios = [0, 2, 3, 5], [3, 4, 2, 3]
    filas, libre = [], 0.0
    for i, (arr, dur) in enumerate(zip(llegadas, servicios), start=1):
        ini = max(arr, libre)
        fin = ini + dur
        filas.append({
            "Cliente": i, "Llegada": arr, "Servicio": dur,
            "Inicio": ini, "Espera": ini - arr, "Salida": fin, "Sistema": fin - arr,
        })
        libre = fin
    df = pd.DataFrame(filas)
    return df, round((sum(servicios) / libre) * 100.0, 2)


def simular_super_orizaba_proto(u, num_clientes=15, tasa=0.65):
    r_lleg = u[:num_clientes]
    pares = [(u[num_clientes + 2 * i], u[num_clientes + 2 * i + 1]) for i in range(num_clientes)]
    entre_lleg = inversa_exponencial(r_lleg, lam=tasa)
    servicios = composicion_cobro(pares)

    libres = {"Rápida-1": 0.0, "Normal-1": 0.0, "Normal-2": 0.0}
    ocupado = {"Rápida-1": 0.0, "Normal-1": 0.0, "Normal-2": 0.0}
    reloj, registros = 0.0, []

    for i in range(num_clientes):
        reloj += 0.0 if i == 0 else entre_lleg[i]
        tipo, dur = servicios[i]
        cajas = ["Rápida-1"] if tipo == "Rápida" else ["Normal-1", "Normal-2"]
        caja = min(cajas, key=lambda c: libres[c])

        ini = max(reloj, libres[caja])
        esp = ini - reloj
        fin = ini + dur
        libres[caja] = fin
        ocupado[caja] += dur

        registros.append({
            "Cliente": i + 1, "Tipo": tipo, "Caja": caja,
            "Llegada": round(reloj, 2), "Servicio": round(dur, 2),
            "Espera": round(esp, 2), "Salida": round(fin, 2),
            "Sistema": round(fin - reloj, 2),
        })

    df = pd.DataFrame(registros)
    t_fin = max(libres.values())
    util = {k: round((v / t_fin) * 100.0, 2) for k, v in ocupado.items()}
    return df, util


# --- Ejecución directa (sin menú) ---
if __name__ == "__main__":
    print("=== SÚPER ORIZABA ===")

    u = lcg_mixto(x0=27, a=17, c=43, m=256, n=120)
    print(f"\n[1. LCG Mixto] Generados {len(u)} valores. Primeros 6:", [round(x, 4) for x in u[:6]])

    m, z0, zc, ok_p = prueba_promedios(u)
    print(f"\n[2. Pruebas] Promedios -> media={m:.4f}, Z0={z0:.4f} (lim +-{zc:.2f}) | pasa={ok_p}")
    d, dc, ok_ks = prueba_ks(u)
    print(f"             K-S       -> D={d:.4f} (crit {dc:.4f}) | pasa={ok_ks}")
    obs_pk, chi_pk, crit_pk, ok_pk = prueba_poker_3(u)
    print(f"             Póker 3d  -> obs={obs_pk}, chi2={chi_pk:.4f}/{crit_pk:.2f} | pasa={ok_pk}")
    co, mu_co, z_co, ok_co = prueba_corridas(u)
    print(f"             Corridas  -> Co={co}, esp={mu_co:.2f}, Z0={z_co:.4f} | pasa={ok_co}")

    exp_v = inversa_exponencial(u[:5], lam=0.65)
    comp_v = composicion_cobro([(u[2 * i], u[2 * i + 1]) for i in range(5)])
    rec_v, int_rec = aceptacion_rechazo(u, objetivo=5)
    print("\n[3. Variables No-Uniformes]")
    print("  Inversa Exp (5) :", [round(x, 3) for x in exp_v])
    print("  Composición (5) :", [(t, round(d, 2)) for t, d in comp_v])
    print(f"  Rechazo (5/{int_rec} int):", rec_v)

    df_base, util_base = simular_cola_base()
    print("\n[4. Cola Base de Clase (1 Caja)]")
    print(df_base.to_string(index=False))
    print(f"  Espera prom: {df_base['Espera'].mean():.2f} min | Utilización: {util_base}%")

    df_so, util_so = simular_super_orizaba_proto(u, num_clientes=15, tasa=0.65)
    print("\n[5. Prototipo Súper Orizaba (15 clientes, 1 Rápida + 2 Normales)]")
    print(df_so.to_string(index=False))
    print(
        f"  Espera prom: {df_so['Espera'].mean():.2f} min | "
        f"Sistema prom: {df_so['Sistema'].mean():.2f} min"
    )
    print("  Utilización por caja:", util_so)
