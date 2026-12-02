"""
Módulo de simulación: Generador Congruencial Mixto y Colas
Descripción: Implementa el generador congruencial mixto para el local random
y simula las líneas de espera de la caja registradora para 50 clientes.
"""

import random  # Módulo necesario para generar los tiempos de llegada y servicio aleatorios

try:
    import pandas as pd
except ImportError:
    # --- Bloque de compatibilidad si pandas no está instalado ---
    class _Series:
        def __init__(self, values):
            self.values = list(values)
        def mean(self):
            return sum(self.values) / len(self.values) if self.values else 0

    class _DataFrame:
        def __init__(self, data):
            self._data = {key: list(value) for key, value in data.items()}
            self.columns = list(self._data.keys())
        def __getitem__(self, key):
            return _Series(self._data[key])
        def to_string(self, index=False):
            if not self._data: return "Empty DataFrame"
            column_names = list(self._data.keys())
            rows = list(zip(*[self._data[col] for col in column_names]))
            widths = {col: max(len(str(col)), *(len(str(row[i])) for row in rows)) for i, col in enumerate(column_names)}
            header = " | ".join(str(col).ljust(widths[col]) for col in column_names)
            separator = "-+-".join("-" * widths[col] for col in column_names)
            body = [" | ".join(str(value).ljust(widths[col]) for col, value in zip(column_names, row)) for row in rows]
            return "\n".join([header, separator, *body])

    class _PandasCompat:
        DataFrame = _DataFrame
    pd = _PandasCompat()

from typing import Tuple, List

def simular_tickets_mixto(x0: int, a: int, c: int, m: int, n: int = 50) -> Tuple[pd.DataFrame, int]:
    """
    Genera una secuencia de números pseudoaleatorios usando el método congruencial mixto.
    
    Parámetros:
    x0: Semilla inicial
    a: Multiplicador
    c: Constante aditiva
    m: Módulo
    n: Cantidad de números a generar (por defecto 50, según requerimiento)
    """
    # Inicialización de listas para almacenar los datos de cada iteración
    iteracion, x_i, u_i = [], [], [] 
    
    # Variables para el control y cálculo del periodo
    valores_vistos = [] # Lista para almacenar los valores generados y detectar repeticiones
    periodo = 0 # Almacenará la longitud del ciclo antes de repetirse
    encontro_periodo = False # Bandera para detener la búsqueda del periodo una vez hallado
    x_actual = x0 # Se establece la semilla como el valor actual inicial
    
    for i in range(1, n + 1):
        # Ecuación del generador congruencial mixto: X_i+1 = (a * X_i + c) mod m
        x_siguiente = (a * x_actual + c) % m
        
        # Cálculo del valor pseudoaleatorio (entre 0 y 1)
        u_actual = x_siguiente / m
        
        # Se guardan los resultados de la iteración actual
        iteracion.append(i)
        x_i.append(x_siguiente)
        u_i.append(round(u_actual, 4))
        
        # Verificación para encontrar el periodo de la secuencia
        if not encontro_periodo:
            if x_siguiente in valores_vistos:
                periodo = len(valores_vistos) # El periodo es la cantidad de elementos únicos antes de repetir
                encontro_periodo = True
            else:
                valores_vistos.append(x_siguiente)
                
        # Se actualiza el valor actual para la siguiente vuelta del ciclo
        x_actual = x_siguiente
        
    # Si terminó el ciclo y no repitió números, el periodo es al menos lo que alcanzó a generar
    if not encontro_periodo:
        periodo = len(valores_vistos)
        
    # Construcción de la tabla de resultados
    df = pd.DataFrame({'Cliente/Iteración': iteracion, 'Ticket (X_i)': x_i, 'Aleatorio (U_i)': u_i})
    return df, periodo

def simular_caja(llegadas: List, servicios: List) -> pd.DataFrame:
    """
    Simula la atención de clientes en la caja registradora.
    Calcula tiempos de inicio, espera, salida y el total en el sistema.
    """
    # Inicialización de listas para los tiempos calculados
    t_inicio, t_espera, t_salida, t_sistema = [], [], [], []
    t_caja_libre = 0 # Minuto en el que la caja estará disponible para el próximo cliente

    for i in range(len(llegadas)):
        arr = llegadas[i] # Minuto de llegada del cliente actual
        dur = servicios[i] # Duración del servicio del cliente actual
        
        # El cliente es atendido cuando llega, o cuando se desocupa la caja (lo que pase después)
        inicio = max(arr, t_caja_libre)
        espera = inicio - arr # Diferencia entre inicio de atención y llegada
        salida = inicio + dur # Minuto en el que termina de ser atendido
        sistema = salida - arr # Tiempo total desde que llegó hasta que salió

        # Registro de los datos del cliente
        t_inicio.append(inicio)
        t_espera.append(espera) 
        t_salida.append(salida)
        t_sistema.append(sistema)
        
        # Actualización de la disponibilidad de la caja
        t_caja_libre = salida

    # Estructuración de los datos en formato de tabla
    df = pd.DataFrame({
        'Cliente': range(1, len(llegadas) + 1), # Genera un ID para cada cliente
        'T_llegada': llegadas,
        'T_servicio': servicios,
        'T_inicio': t_inicio,
        'T_espera_Fila': t_espera,
        'T_salida': t_salida,
        'T_sistema': t_sistema
    })
    return df

def ejecutar():
    """
    Función principal que ejecuta y muestra los resultados del generador y la simulación.
    """
    print("\n--- 1. GENERADOR CONGRUENCIAL MIXTO ---")
    # Se llama a la función con los parámetros específicos de la rúbrica (50 números)
    df_resultados, periodo = simular_tickets_mixto(x0=27, a=17, c=43, m=100, n=50)
    
    # Se imprime la tabla completa de 50 registros perfectamente tabulada
    print("Secuencia generada (Lista completa de 50 números tabulados):")
    print(df_resultados.to_string(index=False))
    
    print(f"\n=> Periodo detectado en la secuencia: {periodo}")

    print("\n--- 2. RESULTADOS DE LA SIMULACIÓN DE COLAS (CAJA) ---")
    
    # --- Generación dinámica de exactamente 50 clientes ---
    cantidad_clientes = 50
    tiempo_llegada = [0] # El primer cliente llega en el minuto 0
    
    # Generamos los tiempos de llegada progresivos de los 49 clientes restantes
    for _ in range(cantidad_clientes - 1):
        # Cada cliente llega entre 1 y 5 minutos después del anterior (aleatorio)
        tiempo_llegada.append(tiempo_llegada[-1] + random.randint(1, 5))
        
    # Generamos tiempos de servicio aleatorios (entre 1 y 8 minutos) para los 50 clientes
    tiempo_servicio = [random.randint(1, 8) for _ in range(cantidad_clientes)]
    
    # Se ejecuta la simulación con los datos de entrada
    df_colas = simular_caja(tiempo_llegada, tiempo_servicio)
    print(f"=== Resultados de la simulación de colas ({cantidad_clientes} clientes tabulados) ===")
    
    # Se imprime la tabla con los 50 clientes de manera completa sin truncar
    print(df_colas.to_string(index=False))
    
    # Cálculo de los Indicadores Clave de Desempeño (KPIs)
    promedio_espera = df_colas['T_espera_Fila'].mean()
    promedio_sistema = df_colas['T_sistema'].mean()
    
    print("\n=== Indicadores de desempeño globales (50 clientes) ===")
    print(f"Tiempo promedio de espera en fila: {promedio_espera:.2f} minutos")
    print(f"Tiempo promedio en el sistema (espera + servicio): {promedio_sistema:.2f} minutos")

if __name__ == "__main__":
    ejecutar()