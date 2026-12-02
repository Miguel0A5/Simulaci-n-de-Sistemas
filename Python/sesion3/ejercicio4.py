"""
    MódulO: Pruebas estadísticas de uniformidad
    Ejercicio 2.4: Prueba de poker par 3 decimales (prueba de independencia)
    Descripcion: Clasifica las frecuencias de combinacion de digitos (todos diferentes)
    un par, tercia) t valida la independdencia usando chi-cuadrada     
"""

import numpy as np # Corregido: Necesario para usar arreglos y sumas vectoriales
from scipy import stats # Corregido: Necesario para el valor crítico chi-cuadrado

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
    #Muestra de prueba utilizada en el ejercico de clase
    datos_poker = [0.375, 0.775, 0.625, 0.888, 0.125]
    
    res = prueba_poker_3_digitos(datos_poker, alpha=0.05)
    
    print("Prueba de poker (3 decimales)")
    print(f"Frecuencias observadas (TD, 1P, T): {res['Observados_TD_1P_T']}")
    # Corregido: La sintaxis original del f-string estaba rota. Se usa np.round()
    print(f"Frecuencias esperadas (TD, 1P, T): {np.round(res['Esperados_TD_1P_T'], 2)}")
    print(f"Estadístico chi-cuadrado: {res['Chi0_cuadrado']:.4f}")
    print(f"Valor crítico Tabla chi-cuadrado: (alpha=0.05): {res['Chi_critico']:.4f}")
    print("-------------------------------------------")
    if res['Pasa_Prueba']:
        print("Dictamen aprobado -> La muestra es estadisticamente independiente")
    else:
        print("Dictamen rechazado -> La muestra NO es estadisticamente independiente")