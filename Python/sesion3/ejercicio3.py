""""
Ejercicio 3: Prueba de los promedios (prueba de uniformidad)

Descripcion: Evalla si la media de una muestra de numeros
pseudoaleatorios es estadisticamente gual a 0.5 con un nivel de confianza del 95%
"""

import numpy as np
from scipy import stats # Corregido: era 'stats', no 'sats'
from typing import List # Agregado: necesario para el tipado (R: List)

def prueba_promedio(R: List, alpha: float = 0.05) -> dict:
    """
    Realiza la prueba de los promedios (test Z) para verficiar uniformidad
    
    Parámetros: 
    ----------
    
    R: list -> Lista de nnumeros pseudoaleatorios r_
    """
    
    n = len(R) #Tamao de la muestar de números
    r_bar = np.mean(R) # Corregido: faltaba pasarle 'R' a la función mean()
    
    #Calculamos el estaístico de prueba
    error_estandar = 1/np.sqrt(12*n)
    z0 = (r_bar - 0.5) / error_estandar # Se eliminó una línea duplicada anterior a esta
    
    #2. obtenemos el valor críutico de la distribucion normal estandar z_(aplhpa/2)
    z_critico = stats.norm.ppf(1-alpha/2)
    
    #3. Regla de decision si |z0| < z_critico, no se rechaza H0
    pasa_prueba = abs(z0) < z_critico
    
    #Armamos el diccionario de retorno
    resultado = {
        "n": n,
        'Media_Muestral': r_bar,
        'Z0': z0,
        'Estadisico_z0': z0,
        'VAlor_Critico': z_critico,
        'Pasa_Prueba': pasa_prueba
    }
    
    return resultado

#_____Bloque Principal_____
if __name__ == "__main__":
    # Serie de numeror_i a probar
    datos_r = [0.375, 0.750, 0.625, 0.0, 0.875, 0.250, 0.125, 0.500, 0.450, 0.550]
    
    res = prueba_promedio(datos_r, alpha=0.05)
    
    print("Prueba de promedios (uniformidad)")
    print(f"Cantidad de datos n: {res['n']}")
    # Corregido: Se cambió a 'Media_Muestral' para que el print tenga sentido
    print(f"Media observada (r_bar): {res['Media_Muestral']: .4f}")
    print("-------------------------------------------")
    
    if res['Pasa_Prueba']:
        print("Dictamen aprobado -> La muestra tiene una media estadisticamente igual a 0.5")
    else:
        # Corregido: Se asegura de que la cadena cierre correctamente en una sola línea
        print("Dictamen rechazado -> La muestra NO tiene una media estadisticamente igual a 0.5")