"""
Módulo de simulación: Generador Congruencial Multiplicativo y Colas
Descripción: Implementa el generador congruencial multiplicativo para el local random
y simula las líneas de espera de la caja registradora para 50 clientes.
"""

import random # Módulo necesario para generar los tiempos de llegada y servicio aleatorios

try:
    import pandas as pd
except ImportError:
    # --- Bloque de compatibilidad si pandas no está instalado ---
    class _Series:
        def __init__(self, values): self.values = list(values)
        def mean(self): return sum(self.values) / len(self.values) if self.values else 0
    class _DataFrame:
        def __init__(self, data):
            self._data = {key: list(value) for key, value in data.items()}
            self.columns = list(self._data.keys())
        def __getitem__(self, key): return _Series(self._data[key])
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

def simular_horneado_multiplicativo(x0: int, a: int, m: int) -> Tuple[pd.DataFrame, int, int]:
    """
    Genera una secuencia congruencial multiplicativa hasta encontrar su periodo.
    
    Parámetros:
    x0: Semilla inicial
    a: Multiplicador
    m: Módulo
    """
    # Inicialización de listas para almacenar número de producto y el tiempo de horneado generado
    iteracion, x_i = [], [] 
    
    # Se usa un 'set' (conjunto) porque permite buscar repeticiones mucho más rápido
    valores_vistos = set() 
    x_actual = x0 # Asignamos la semilla al valor actual
    i = 1 # Contador de iteraciones
    
    # Bucle infinito que se romperá ('break') cuando la secuencia empiece a repetirse
    while True:
        # Ecuación del generador congruencial multiplicativo: X_i+1 = (a * X_i) mod m
        x_siguiente = (a * x_actual) % m
        
        # Si el valor ya existe en el conjunto, significa que completamos el ciclo
        if x_siguiente in valores_vistos:
            break
            
        # Almacenamiento de datos de la iteración actual
        valores_vistos.add(x_siguiente)
        iteracion.append(i)
        x_i.append(x_siguiente)
        
        # Preparación para la siguiente iteración
        x_actual = x_siguiente
        i += 1
        
    # El periodo real es la cantidad de elementos únicos generados antes de repetir
    periodo_real = len(valores_vistos)
    # Por regla matemática, el periodo máximo esperado de este tipo de generador es m/4
    periodo_maximo_esperado = m // 4 
    
    # Construcción del DataFrame para mostrar la tabla
    df = pd.DataFrame({'Producto_ID': iteracion, 'Var_Tiempo_Horneado (X_i)': x_i})
    return df, periodo_real, periodo_maximo_esperado

def simular_caja(llegadas: List, servicios: List) -> pd.DataFrame:
    """
    Simula la atención de clientes en la caja registradora.
    Calcula tiempos de inicio, espera, salida y el total en el sistema.
    """
    # Listas vacías para guardar los tiempos calculados para cada cliente
    t_inicio, t_espera, t_salida, t_sistema = [], [], [], []
    t_caja_libre = 0 # Rastrea el momento exacto en que el servidor queda libre

    # Recorre cada cliente basándose en la cantidad de llegadas
    for i in range(len(llegadas)):
        arr = llegadas[i] # Momento en el que llega el cliente 'i'
        dur = servicios[i] # Tiempo que tarda en ser atendido el cliente 'i'
        
        # Inicia su atención cuando llega, salvo que la caja siga ocupada
        inicio = max(arr, t_caja_libre)
        espera = inicio - arr # Minutos de inactividad esperando en fila
        salida = inicio + dur # Minuto en el que abandona la caja
        sistema = salida - arr # Tiempo de estancia total

        # Agrega los cálculos a las listas
        t_inicio.append(inicio)
        t_espera.append(espera) 
        t_salida.append(salida)
        t_sistema.append(sistema)
        
        # Actualiza el tiempo libre de la caja para el siguiente cliente
        t_caja_libre = salida

    # Formatea las listas en una tabla (DataFrame)
    df = pd.DataFrame({
        'Cliente': range(1, len(llegadas) + 1), # Numera los clientes del 1 en adelante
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
    Función principal que ejecuta y muestra los resultados del generador multiplicativo y colas.
    """
    print("\n--- 1. GENERADOR CONGRUENCIAL MULTIPLICATIVO ---")
    # Ejecuta el generador multiplicativo con los valores dados en la rúbrica
    df_resultados, periodo_real, periodo_maximo = simular_horneado_multiplicativo(x0=13, a=19, m=128)
    
    # Imprime la secuencia generada completa perfectamente tabulada
    print("Secuencia generada perfectamente tabulada:")
    print(df_resultados.to_string(index=False))
    
    # Comprobación de la regla del periodo máximo (m/4)
    print("\n=== Evaluación de Periodo ===")
    print(f"Periodo real alcanzado: {periodo_real}")
    print(f"Periodo máximo esperado (m/4): {periodo_maximo}")
    if periodo_real == periodo_maximo:
        print("=> CONCLUSIÓN: La secuencia SÍ alcanza el periodo máximo esperado.")
    else:
        print("=> CONCLUSIÓN: La secuencia NO alcanza el periodo máximo esperado.")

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
    
    # Procesamiento de la teoría de colas
    df_colas = simular_caja(tiempo_llegada, tiempo_servicio)
    print(f"=== Resultados de la simulación de colas ({cantidad_clientes} clientes tabulados) ===")
    
    # Se imprime la tabla con los 50 clientes de manera completa sin truncar
    print(df_colas.to_string(index=False))
    
    # Cálculo de los promedios globales (KPIs del sistema)
    promedio_espera = df_colas['T_espera_Fila'].mean()
    promedio_sistema = df_colas['T_sistema'].mean()
    
    print("\n=== Indicadores de desempeño globales (50 clientes) ===")
    print(f"Tiempo promedio de espera en fila: {promedio_espera:.2f} minutos")
    print(f"Tiempo promedio en el sistema (espera + servicio): {promedio_sistema:.2f} minutos")

if __name__ == "__main__":
    ejecutar()