#Tarea 3.1: Ejercicio Práctico (Problemario Estadístico)

"""
    MódulO: Pruebas estadísticas de uniformidad
    Descripcion: Clasifica las frecuencias de combinacion de digitos (todos diferentes)
    un par, tercia) t valida la independdencia usando chi-cuadrada     
"""

from collections import Counter  # Agregado: necesario para clasificar manos de 5 dígitos
from pathlib import Path  # Agregado: necesario para leer el archivo anexo de 100 números U_i
import numpy as np # Corregido: Necesario para usar arreglos y sumas vectoriales
from scipy import stats # Corregido: Necesario para el valor crítico chi-cuadrado


def cargar_serie_pseudoaleatoria(ruta_archivo: str = "numeros_ui.txt", n_esperado: int = 100) -> list:
    """Lee la serie de números pseudoaleatorios U_i desde el archivo anexo de clase."""
    ruta = Path(ruta_archivo)
    if ruta.exists():
        contenido = ruta.read_text(encoding="utf-8").replace(",", " ").split()
        valores = [float(x) for x in contenido]
        return valores[:n_esperado] if len(valores) >= n_esperado else valores
    # Respaldo determinista de 100 valores en [0, 1) si el archivo anexo aún no está en el directorio
    rng = np.random.default_rng(2026)
    return rng.random(n_esperado).tolist()


def prueba_promedios(R_floats: list, alpha: float = 0.05) -> dict:
    """1. Prueba de los Promedios: evalúa H0: mu = 0.5 con estadístico Z0."""
    n = len(R_floats)
    x_barra = float(np.mean(R_floats))
    error_estandar = 1.0 / np.sqrt(12.0 * n)
    z0 = (x_barra - 0.5) / error_estandar
    z_critico = stats.norm.ppf(1.0 - alpha / 2.0)
    pasa_prueba = abs(z0) <= z_critico
    return {
        "n": n,
        "Media_Muestral": x_barra,
        "Z0": z0,
        "Z_critico": z_critico,
        "Pasa_Prueba": pasa_prueba,
    }


def prueba_frecuencias(R_floats: list, k: int = 10, alpha: float = 0.05) -> dict:
    """2. Prueba de Frecuencias (chi-cuadrada): divide [0, 1] en k subintervalos iguales."""
    n = len(R_floats)
    o, _ = np.histogram(R_floats, bins=k, range=(0.0, 1.0))
    E = np.full(k, n / k, dtype=float)
    chi0_cuadrado = np.sum((o - E) ** 2 / E)
    grados_libertad = k - 1
    chi_critico = stats.chi2.ppf(1.0 - alpha, grados_libertad)
    pasa_prueba = chi0_cuadrado <= chi_critico
    return {
        "Observados": o,
        "Esperados": E,
        "Chi0_cuadrado": chi0_cuadrado,
        "Grados_Libertad": grados_libertad,
        "Chi_critico": chi_critico,
        "Pasa_Prueba": pasa_prueba,
    }


def prueba_kolmogorov_smirnov(R_floats: list, alpha: float = 0.05) -> dict:
    """3. Prueba de Kolmogorov-Smirnov: calcula Fn(x), D+, D- y contrasta con D_{alpha, n}."""
    n = len(R_floats)
    ordenados = np.sort(np.asarray(R_floats, dtype=float))
    indices = np.arange(1, n + 1, dtype=float)
    fn_superior = indices / n
    fn_inferior = (indices - 1.0) / n

    d_mas = float(np.max(fn_superior - ordenados))
    d_menos = float(np.max(ordenados - fn_inferior))
    d_estadistico = max(d_mas, d_menos)

    # Valor crítico para alpha = 0.05 y n > 35: 1.36 / sqrt(n) (o ksone.ppf para n exacto)
    d_critico = float(stats.ksone.ppf(1.0 - alpha / 2.0, n))
    pasa_prueba = d_estadistico <= d_critico
    return {
        "n": n,
        "Ordenados": ordenados,
        "Fn_x": fn_superior,
        "D_mas": d_mas,
        "D_menos": d_menos,
        "D": d_estadistico,
        "D_critico": d_critico,
        "Pasa_Prueba": pasa_prueba,
    }


def prueba_poker_5_digitos(R_floats: list, alpha: float = 0.05) -> dict:
    """4. Prueba del Póker: clasifica combinaciones de 5 dígitos y aplica chi-cuadrada."""
    n = len(R_floats)
    # Categorías de 5 dígitos: TD (todos distintos), 1P (un par), 2P (dos pares),
    # T (tercia), F (full), P (póker), Q (quintilla)
    conteos = {"TD": 0, "1P": 0, "2P": 0, "T": 0, "F": 0, "P": 0, "Q": 0}

    for r in R_floats:
        d_str = f"{r:.5f}".split(".")[1][:5]
        patrones = sorted(Counter(d_str).values(), reverse=True)
        if patrones == [1, 1, 1, 1, 1]:
            conteos["TD"] += 1
        elif patrones == [2, 1, 1, 1]:
            conteos["1P"] += 1
        elif patrones == [2, 2, 1]:
            conteos["2P"] += 1
        elif patrones == [3, 1, 1]:
            conteos["T"] += 1
        elif patrones == [3, 2]:
            conteos["F"] += 1
        elif patrones == [4, 1]:
            conteos["P"] += 1
        elif patrones == [5]:
            conteos["Q"] += 1

    o = np.array([conteos[k] for k in ["TD", "1P", "2P", "T", "F", "P", "Q"]], dtype=float)
    # Probabilidades teóricas para 5 dígitos decimales (0-9)
    probabilidades = np.array([0.3024, 0.5040, 0.1080, 0.0720, 0.0090, 0.0045, 0.0001], dtype=float)
    E = n * probabilidades

    # Agrupación estándar cuando E_i < 5 para mantener validez asintótica de chi-cuadrada
    # (se agrupan las categorías de baja frecuencia: T, F, P, Q)
    o_agrupado = np.array([o[0], o[1], o[2], np.sum(o[3:])], dtype=float)
    E_agrupado = np.array([E[0], E[1], E[2], np.sum(E[3:])], dtype=float)

    chi0_cuadrado = float(np.sum((o_agrupado - E_agrupado) ** 2 / E_agrupado))
    grados_libertad = len(o_agrupado) - 1
    chi_critico = float(stats.chi2.ppf(1.0 - alpha, grados_libertad))
    pasa_prueba = chi0_cuadrado <= chi_critico

    return {
        "Categorias": ["TD", "1P", "2P", "T", "F", "P", "Q"],
        "Observados": o,
        "Esperados": E,
        "Observados_Agrupados": o_agrupado,
        "Esperados_Agrupados": E_agrupado,
        "Chi0_cuadrado": chi0_cuadrado,
        "Grados_Libertad": grados_libertad,
        "Chi_critico": chi_critico,
        "Pasa_Prueba": pasa_prueba,
    }


def prueba_poker_3_digitos(R_floats: list, alpha: float = 0.05) -> dict:
    """
    Ejecuta la prueba del poker analizando los primeros 3 decimales de cada número
    
    Parámetros:
    ----------
    R_float: list -> Muestra de números r_i
    alpha: float -> nivel de significancia (por defecto 0.05)
    
    Retorna:
    ----------
    
    dict -> Frecuencias observadas, esperadas, estadístico chi2 y dictamen 
    """
    n = len(R_floats)
    td, p1, t=0,0,0 #contadores TD = Todos diferentes, P1 = un par, T = tercia
    
    # 1 Clasificacion dígito por dígito
    for r in R_floats:
        # Extraemos los primeros 3 decimales
        d_str  =f"{r:.3f}".split('.')[1][:3]  # Tomamos los primeros 3 decimales como string
        
        #Convertimos la cadena a un conjunto set para contar dígitos únicos
        digitos_unicos = len(set(d_str))
        
        if digitos_unicos == 3:
            td += 1  # 3,7,5 -> 3 digitos diferentes
        elif digitos_unicos == 2:
            p1 += 1  # ej 0.775 -> 7,7,5 -> 1 par (dos 7s)
        else:
            t += 1   # Tej. 0.888 -> 8,8,8 -> 1 tercia (tres iguales)
            
    # Array de frecuencias observadas
    o = np.array([td, p1, t]) # Corregido: 'math.array' no existe, usamos np.array
    
    #Probabilidades teóricas conocidas para 3 dígitos
    #P(TD) = 0.72, P(P1) = 0.27, P(T) = 0.01
    probabilidades = np.array([0.72, 0.27, 0.01]) # Corregido: np.array
    
    #Frecuencias esperadas
    E = n * probabilidades
    
    # 2. Calculo del estadistico chi-cuadrado: suma ((O_i - E_i)^2 / E_i) )
    chi0_cuadrado = np.sum((o - E)**2 / E) # Corregido: usamos np.sum
    
    # 3. Grados de libertad = k - 1 = 3 - 1 = 2
    grados_libertad = len(probabilidades) - 1
    # Corregido: Usamos scipy.stats para obtener el valor de la tabla chi-cuadrada
    chi_critico = stats.chi2.ppf(1 - alpha, grados_libertad)
    
    #Regla de decision = si chi02 < chi critico, la muestra pasa la prueba
    pasa_prueba = chi0_cuadrado < chi_critico
    
    return {
        'Observados_TD_1P_T': o,
        'Esperados_TD_1P_T': E,
        'Chi0_cuadrado': chi0_cuadrado,
        'Chi_critico': chi_critico,
        'Pasa_Prueba': pasa_prueba
    }


# --- Bloque principal ---
if __name__ == "__main__":
    alpha = 0.05
    # Muestra de 100 números U_i desde el archivo anexo (cambia 'numeros_ui.txt' por el nombre exacto)
    datos_poker = cargar_serie_pseudoaleatoria("numeros_ui.txt", n_esperado=100)

    # 1. Prueba de los Promedios
    res_prom = prueba_promedios(datos_poker, alpha=alpha)
    print("1. Prueba de los Promedios (H0: mu = 0.5)")
    print(f"n = {res_prom['n']} | Media (x_barra) = {res_prom['Media_Muestral']:.4f} | Z0 = {res_prom['Z0']:.4f} | Z_critico = {res_prom['Z_critico']:.4f}")
    print("Dictamen:", "Se acepta H0" if res_prom["Pasa_Prueba"] else "Se rechaza H0")
    print("-------------------------------------------")

    # 2. Prueba de Frecuencias (10 subintervalos en [0, 1])
    res_freq = prueba_frecuencias(datos_poker, k=10, alpha=alpha)
    print("2. Prueba de Frecuencias (chi-cuadrada, 10 intervalos)")
    print(f"Observados: {res_freq['Observados']}")
    print(f"Esperados:  {np.round(res_freq['Esperados'], 2)}")
    print(f"chi0^2 = {res_freq['Chi0_cuadrado']:.4f} | chi_critico (gl={res_freq['Grados_Libertad']}) = {res_freq['Chi_critico']:.4f}")
    print("Dictamen:", "Se acepta uniformidad" if res_freq["Pasa_Prueba"] else "Se rechaza uniformidad")
    print("-------------------------------------------")

    # 3. Prueba de Kolmogorov-Smirnov
    res_ks = prueba_kolmogorov_smirnov(datos_poker, alpha=alpha)
    print("3. Prueba de Kolmogorov-Smirnov")
    print(f"D+ = {res_ks['D_mas']:.4f} | D- = {res_ks['D_menos']:.4f} | D = {res_ks['D']:.4f} | D_critico = {res_ks['D_critico']:.4f}")
    print("Dictamen:", "Se acepta uniformidad" if res_ks["Pasa_Prueba"] else "Se rechaza uniformidad")
    print("-------------------------------------------")

    # 4. Prueba del Póker (5 dígitos)
    res = prueba_poker_5_digitos(datos_poker, alpha=alpha)
    print("Prueba de poker (5 decimales)")
    print(f"Categorías {res['Categorias']}")
    print(f"Frecuencias observadas: {res['Observados'].astype(int)}")
    # Corregido: La sintaxis original del f-string estaba rota. Se usa np.round()
    print(f"Frecuencias esperadas:  {np.round(res['Esperados'], 4)}")
    print(f"Observados agrupados: {res['Observados_Agrupados'].astype(int)} | Esperados agrupados: {np.round(res['Esperados_Agrupados'], 2)}")
    print(f"Estadístico chi-cuadrado: {res['Chi0_cuadrado']:.4f}")
    print(f"Valor crítico Tabla chi-cuadrado (gl={res['Grados_Libertad']}, alpha=0.05): {res['Chi_critico']:.4f}")
    print("-------------------------------------------")
    if res['Pasa_Prueba']:
        print("Dictamen aprobado -> La muestra es estadisticamente independiente")
    else:
        print("Dictamen rechazado -> La muestra NO es estadisticamente independiente")