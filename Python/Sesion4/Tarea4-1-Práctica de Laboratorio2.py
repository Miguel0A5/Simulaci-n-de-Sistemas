"""
Módulo de Generación de Variables Aleatorias
Métodos de Transformación Inversa, Aceptación-Rechazo y Composición
Descripción: Este script implementa tres métodos clásicos para generar variables aleatorias
a partir de números pseudoaleatorios uniformes U(0, 1), organizando los resultados y sus
indicadores de desempeño mediante DataFrames de pandas.
"""

import math
import random
import pandas as pd


# 1. LÓGICA BASE (Los 3 métodos)

# --- MÉTODO 1: TRANSFORMACIÓN INVERSA (Distribución Exponencial) ---
def inversa_exponencial(n, lam):
    """
    Genera variables aleatorias con distribución exponencial mediante
    el método de transformación inversa: X = -(1 / lambda) * ln(1 - R).
    """
    datos = []  # Lista vacía para almacenar los tiempos generados

    for _ in range(n):
        r = random.random()  # Número pseudoaleatorio uniforme en [0, 1)
        x = -(1 / lam) * math.log(1 - r)  # Fórmula inversa de la distribución exponencial
        datos.append(round(x, 4))  # Redondeamos a 4 decimales y guardamos

    return datos


# --- MÉTODO 2: ACEPTACIÓN-RECHAZO (FDP f(x) = 3x^2 en [0, 1]) ---
def metodo_rechazo(n):
    """
    Genera variables aleatorias que siguen la FDP f(x) = 3x^2 en [0, 1]
    mediante el método de aceptación-rechazo con cota superior M = 3.
    """
    datos = []  # Lista vacía para almacenar solo los valores aceptados

    # Repetimos hasta juntar exactamente n valores aceptados
    while len(datos) < n:
        r1 = random.random()  # Candidato X en el intervalo [0, 1]
        r2 = random.random()  # Número uniforme para evaluar la condición de aceptación

        # Condición de aceptación: R2 <= f(R1) / M -> R2 <= (3 * R1^2) / 3 -> R2 <= R1^2
        if r2 <= r1 ** 2:
            datos.append(round(r1, 4))  # Si cumple, aceptamos y guardamos R1

    return datos


# --- MÉTODO 3: COMPOSICIÓN (Mezcla de Distribuciones Uniformes) ---
def metodo_composicion(n):
    """
    Genera variables aleatorias de una mezcla de dos distribuciones uniformes:
    - Con probabilidad 0.4: Uniforme(0, 5)
    - Con probabilidad 0.6: Uniforme(5, 10)
    """
    datos = []  # Lista vacía para almacenar los valores de la mezcla

    for _ in range(n):
        r1 = random.random()  # Selector que decide qué distribución se usará
        r2 = random.random()  # Número uniforme para generar el valor dentro del intervalo

        # Si R1 < 0.4 usamos U(0, 5); en caso contrario, usamos U(5, 10)
        if r1 < 0.4:
            x = 5 * r2  # Fórmula Uniforme(0, 5): 0 + (5 - 0) * R2
        else:
            x = 5 + 5 * r2  # Fórmula Uniforme(5, 10): 5 + (10 - 5) * R2

        datos.append(round(x, 4))  # Guardamos el valor generado

    return datos


# 2. OPERACIÓN (Armar tablas y promedios)

def mostrar_resultados(nombre, lista_datos):
    """
    Construye un DataFrame de pandas con los valores generados, imprime la tabla
    en consola y calcula el promedio como indicador de desempeño.
    """
    # Creamos la tabla organizando el número de muestra y el valor generado
    df = pd.DataFrame({
        'Muestra': range(1, len(lista_datos) + 1),  # ID consecutivo (1, 2, 3, ...)
        'Valor_X': lista_datos                      # Variables aleatorias generadas
    })

    # Imprimimos el encabezado y la tabla sin el índice por defecto de pandas
    print(f"\n=== {nombre} ===")
    print(df.to_string(index=False))

    # Calculamos e imprimimos el promedio de los valores simulados
    promedio = df['Valor_X'].mean()
    print(f"Promedio simulado: {promedio:.4f}")

# 3. BLOQUE PRINCIPAL (MAIN)

if __name__ == "__main__":
    # Fijamos una semilla para obtener los mismos resultados en cada ejecución (opcional)
    random.seed(42)

    # Ejecución del Método 1: Transformación Inversa (10 valores, lambda = 0.5)
    res_exp = inversa_exponencial(n=10, lam=0.5)

    # Ejecución del Método 2: Aceptación-Rechazo (5 valores aceptados)
    res_rec = metodo_rechazo(n=5)

    # Ejecución del Método 3: Composición (10 valores de la mezcla uniforme)
    res_com = metodo_composicion(n=10)

    # Mostramos las tablas y los promedios en consola
    mostrar_resultados("1. Transformación Inversa (Exponencial, lambda=0.5)", res_exp)
    mostrar_resultados("2. Método de Rechazo (f(x) = 3x^2 en [0, 1])", res_rec)
    mostrar_resultados("3. Método de Composición (0.4*U(0,5) + 0.6*U(5,10))", res_com)