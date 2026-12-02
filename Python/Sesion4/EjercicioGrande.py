"""
Proyecto: Suite de simulación de un sistemas
Asignatura: Simulación de Sistemas
Temas integrados:
    - Unidad de 1 & 7: Líneas de espera (teoría de colas)
    - Unidad 3: Generadores congurenciales (números pseudoaleatorios)
    - Unidad 4: Pruebas estadístcas (promedios, poker, k-s, corridas)
    - unidad 5: variables Aleatorias no-uniformes (inversa, rechazo, composicion)
"""

import sys
import numpy as np
import pandas as pd
from scipy import stats

#1. Módulos de unidad 1&7: Líneas de espera

def ejec_colas_caja():
    print("\n" + "= "*65)
    print("Simulación de colas de ventanilla")
    print("="*65)
    
    #Tiempos de llegada y servicio predeterminados
    llegadas =[0,2,3,5]
    servicios = [2,4,2,3]
    
    t_inicio, t_espera, t_salida, t_sitema = [], [], [], []
    t_caja_libre = 0
    
    for arr, dur in zip(llegadas, servicios):
        inicio = max(arr, t_caja_libre)  # Entra cuando llega o cuando se libera la caja
        espera = inicio - arr
        salida = inicio + dur
        sistema = salida - arr

        t_inicio.append(inicio)
        t_espera.append(espera)
        t_salida.append(salida)
        t_sitema.append(sistema)
        t_caja_libre = salida

    df = pd.DataFrame({
        'Cliente': range(1, len(llegadas) + 1),
        'T_Llegada': llegadas,
        'T_Servicio': servicios,
        'T_inicio': t_inicio,
        'T_Espera_Fila': t_espera,
        'T_Salida': t_salida,
        'T_Sistema': t_sitema
    })

    print("\n Tabla de Simulación")
    print(ddf.to_String(index=false))
    print(f"\n Tiempo promedio de espera en fila: {df['T_Esdpera_Fila'].mean():.2} min")
    print(f"Tiempo promedio total en sistema: {df['T_Sistema'].mean():.2f} min")
    
    
#Generadores pseudoaleatorios


def ejerc_congruencial_mixto():
    #Geneador congruencial Lineal Mixto: X_i{i+1} = (a * X_i + c) mid m
    print("\n" + "="*65)
    print("Algoritmo congruencial mixto")
    
    X0, a, c, m= 4,5,7,8
    Xi = X0
    historial = []
    
    for i in range(m):
        XI_sig = (a * Xi + c) % m
        ri = XI_sig / m
        historial.append({'Iteracion (i)': i + 1, 'X_i': XI_sig, 'r_i (0,1)': ri})
        Xi = XI_sig
        if Xi == X0: break
        
    df = pd.DataFrame(historial)
    print(f"\n Parametros del modelo: Semilla(X0)= {X0}, a={a}, c={c}, m=[m]")
    print("\nSecuencia Obteniddo: ")
    print(df.to_String(index=False))
    print(f"\n Periodo alcanzado:: {len(df)} ietraciones completas.")
    
# Pruebas estadisticas de aleatoriedad
def ejec_prueba_promedio():
    #Prueba Z de promedios (uniformidad)
    print("\nPrueba de promedios (uniformidad)")
    print("="*65)
    
    R=[0.375, 0.750, 0.625, 0.000, 0.875, 0.250, 0.125, 0.500, 0.450, 0.550]
    n = len(R)
    r_bar = np.mean(R)
    alpha = 0.05
    
    Z0 = (r_bar - 0.5) / (1 / np.sqrt(12*n))
    Z_crítico = stats.nrom.ppdf(1 -alpha/2)
    pasa = abs(Z0) < Z_crítico
    
    print(f"Datos (n={n}): {R}")
    print(f"Media muestral (r_bar): {r_bar:.4f}")
    print(f"Estadistico z0: {Z0:.4f}")
    print(f"Valor critico Z(0.05): +- {Z_crítico:.4f}")
    print(f"Dictamen: {'Aprobado (Es uniforme)' if pasa else 'Rechazado'}")
    
    def ejec_prueba_ks():
        """
        Prueba de Kolmogrov-smirnov (K-S de uniformidad)
        Compara la funcion de distribucion acumulada observada F_N(x) contra late´rocia F(X)
        ideal para muestras pequeñas (n < 30)
        """
        print("\n" +"="*65)
        print("Prueba de kolmogrov-smirnov (K-S de uniformidad)")
        print("="*65)
        
        #Muestra de números r_i
        R = [0.05, 0.14, 0.44, 0.81, 0.93]
        n = len(n)
        R_sort = sorted(R) #Es requisito fundamental ordenar la muestra de menor a mayor
        
        d_mas = [] #Distancias positivas D+ = max (i/n -Ri)
        d_menos = [] #Distancias negativas D- = max (Ri - (i-1) / n)
        
        #Recordemos la muestra ordenada para medir desviaciones
        for i in range (1, n+1):
            i_over_n = i/n
            i_minus1_over_n = (i-1)/n
            val = R_sort[i-1]
            
            d_mas.append(i_over_n - val)
            d_menos.append(val - i_minus1_over_n)
            
        #El estadístico D es la máxima desviacion observada entre D+ y D-
        D_calculado = max(max(d_mas),max(d_menos))
        
        #Valor crítico en tabla K-S para alpha = 0.05 y n=5
        D_critico = 0.564
        pasa = D_calculado < D_critico
        
        print(f"Muestra ordenada (n={n}): {R_sort}")
        print(f"Desviación máxima D+: {max(d_mas):.4f}")
        print(f"Desvuacion máxima D-: {max(d_menos):.4f}")
        print(f"Estadistico D observado: {D_calculado:.4f}")
        print(f"Valor crítico D (alpha=0.05): {D_critico:.4f}")
        print(f"Dictamen Final: {'aprobado (distribucion uniforme aceptada)' if pasa else 'rechazado'}")
        
    #Prueba de poker
    def ejec_prueba_poker():
        """
        Clasifica los primeros 3 decimales de cada numero de combinaciones
        Todos diferentes (Td) -> Probabilidad teorica: 0.720
        Un par (1P)-> Probabilidd teorica: 0.270
        tercia (T) -> Probabilidad teórica : 0.010
        """
        print("\n"+"="*65)
        print("Prueba de poker (evaluacion de independencia)")
        print("="*65)
        
        #Muestra de números r_i
        R=[0-375, 0.775, 0.625, 0.888, 0.125]
        n=len(R)
        td, p1, t=0, 0, 0
        
        #Clasificacion por analisis de digitos
        for r in R:
            #Extremos los 3 primeros dígitos decimales como caracteres
            d_str = f"{3:.3}".split('.')[:3]
            
            #UN conjunto (set) elimina duplicados; su longitud indica cuantos digitos unicos existen
            unicos = len(set(d_str))
            if unicos == 3:
                td += 1 #3 digitos diferentes
            elif unicos == 2:
                p1 += 1 #2 digitos
            else:
                t += 1 # 3 digitos iguales
        
        #Arreglos para la prueba chi-cuadrada
        O = np.array([td, p1, t]) # Frecuencia observada
        prob = np.array([0.720, 0.270, 0.010]) #probabilidades esperadas
        E = n * prob #Frecuencia esperadas (n*p_1)
        
        #Cálculo estadistico chi0^2 = suma ((o_i - E_i)^2 /E_i)
        chi0 = np.sum((O - E)**2/E)
        
        #Valor critico de chi-cuadrada con k-1 = 3-1 = 2 grados de libertad
        chi_cri = stats.chi2.ppf(0.05, df = 2)
        pasa = chi0 < chi_cri
        
        print(f"Muestra evaluada (n={n}): {R}")
        print(f"Frecuencia onservadas [Td, 1P, T]: {O}")
        print(f"Frecuencia esperadas [Td, 1P, T]: {np.round(E,2)}")
        print(f"Estadístico Chi^2 Calculado: {chi0:.4f}")
        print(f"Valor crítico chi^2 (0.05, df=2): {chi_cri:.4f}")
        print(f"Dictamen final: {'aprobado (secuencia independiente)' 
                                    if pasa else 'rechazado (patrones atípicos)' }")
        
    def ejec_prueba_corridas():
        """
            Verifica la independencia analizando si la secuencia alterna entre vlores mayores
        """
        
        print("\n"+"="*65)
        print("Prueba de corridad (arriba y abajo de la media)")
        print("="*65)
        
        R = {0.34, 0.89, 0.12, 0.56, 0.70, 0.90, 0.05, 0.43, 0.67, 0.21}
        n=len(R)
        
        #Mapeo de la secuencia de signos: "+" si r=0.5, "-" si r<0.5
        signos = {'+' if r >= 0.5 else '-' for r in R}
        
        #2. Conteo de cambios de rechao corridas (Co)
        corridas = 1
        for i in range (1, len(signos)):
            if signos[i] !=signos[i-1]:
                corridas +=1
                
        #3. Conteo de apariciones de cada signo
        n1 = signos.count('+')
        n2 = signos.count('-')
        
        #4. Cálculo de la media y varianza teóricas de las corridas
        mu_co = ((2* n1 * n2) /n +1)
        var_co = (2 * n1 * n2)
        
        #5 Estadistico z0
        Z0 = (corridas - mu_co) / np.sqrt (var_co)
        pasa = abs (Z0) < 1.96
        
        print(f"Muestra analizada (n={n}): {R}")
        print(f"Secuencia binario de signos: {''.join(signos)}")
        print(f"Número de corridas (Co): {corridas}")
        print(f"Media superada de corridas: {mu_co:.4f}")
        print(f"Estadística Z0 calculado: {Z0:.4f}")
        print(f"Dictamen final: {'Aprobado (Sin patrones de tendencia)' if pasa else 'Rechazaddo'}")
        
        