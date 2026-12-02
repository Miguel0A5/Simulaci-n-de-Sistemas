"""
Módulo de la simulacion de sistemas de eventos discretos
Ejercicio 1: Simulacion de lineas de Espera (Teoria de Colas)
Descripcion: Este script simula el comportamiento de una caja registradora por ventanilla de una cafeteria
vamos a estar calculando timepos de espera, horas de salida y tiempo total que cada cliente pasa en el sistema.
"""

try:
    import pandas as pd
except ImportError:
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
            if not self._data:
                return "Empty DataFrame"

            column_names = list(self._data.keys())
            rows = list(zip(*[self._data[col] for col in column_names]))
            widths = {
                col: max(len(str(col)), *(len(str(row[i])) for row in rows))
                for i, col in enumerate(column_names)
            }

            header = " | ".join(str(col).ljust(widths[col]) for col in column_names)
            separator = "-+-".join("-" * widths[col] for col in column_names)
            body = []
            for row in rows:
                body.append(" | ".join(str(value).ljust(widths[col]) for col, value in zip(column_names, row)))
            return "\n".join([header, separator, *body])

    class _PandasCompat:
        DataFrame = _DataFrame

    pd = _PandasCompat()

from typing import List


def simular_caja(llegadas: List, servicios: List) -> pd.DataFrame:
    """
    Simula la atencion de cluentes en un servidor unico
    Parametros:
    -----------
    Llegadas: List
        Lista con minutos en los que llega cada cliente
    Servicios: List
        Lista con la duracion (en minutos) del servicio de cada cliente

    Retorna:
    --------
    pd.DataFrame
        Tabla detallada con los tiempos de inicio, espera, salida y permanencia de cada cliente
    """
    #Inicializamos listas vacias para almacenar los resultados de cada cliente
    t_inicio=[] #Minuto exacto en que la caja empieza a atender al cliente
    t_espera=[] #Tiempo que el cliente espera en la fila antes de ser atendido (en minutos)
    t_salida=[] #Minuto exacto en que el cluente termina su atencion y se va
    t_sistema=[] #Tiempo total que el cliente pasa en el sistema (espera + servicio)

    #Variable para rastrear cuando quedara desocupada la caja resgistradora
    t_caja_libre = 0

    #Recorremos cada cliente segun su orden de llegada
    for i in range(len(llegadas)):
        arr = llegadas[i] #Tiempo de llegada del cliente i
        dur = servicios[i] #Tiempo del servicio del cliente i
        #El cliente entra a caja en su hora de llegada = cuando la caja se desocupe (lo que ocurra al ultimo)
        inicio = max(arr, t_caja_libre)

        #El tiempo de espera es la diferencia entre cuando entra a caja y cuando llegó
        espera = inicio - arr

        #El minuto de salida es cuando inicio la atencion más la duracion del servicio
        salida = inicio + dur

        #El tiempo total en el sistema es desde que llega hasta que se va
        sistema = salida - arr

        #Guardamos los resultados en nuestras listas
        t_inicio.append(inicio)
        t_espera.append(espera) 
        t_salida.append(salida)
        t_sistema.append(sistema)

        #Actualizamos la disponibilidad de la caja dpara el siguiente cliente
        t_caja_libre = salida

    #Construimos un DataFrame de pandas para organizar la informacion en formato de la tabla
    df = pd.DataFrame({
        'Cliente': range(1, len(llegadas) + 1), #ID del cleinte (1, 2, 3, ...)
        'T_llegada': llegadas, #Hora de llegada del cliente
        'T_servicio': servicios, #Tiempo requerido de atencion
        'T_inicio': t_inicio, #Hora en que inició la atencion
        'T_espera_Fila': t_espera, #Minutos perdidos en la fila
        'T_salida': t_salida, #Hora en que salió
        'T_sistema': t_sistema #Estancia total en el negocio
    })

    return df

# --- Bloque principal de ejecución ---
if __name__ == "__main__":
    #Datos de entrada del problema (minutos de llegada y duración de atencion)
    tiempo_llegada = [0, 2, 4, 5, 7]
    tiempo_servicio = [3, 2, 1, 4, 2]

    #Ejecutamos la simulación
    df_resultados = simular_caja(tiempo_llegada, tiempo_servicio)

    #Mostramos la tabla completa en consola
    print("=== Resultados de la simulación de colas ===")
    print(df_resultados.to_string(index=False))

    #Calculamos e imprimimos los indicadores de desempeño principales (KPIs)
    promedio_espera = df_resultados['T_espera_Fila'].mean()
    promedio_sistema = df_resultados['T_sistema'].mean()

    print("\n=== Indicadores de desempeño ===")
    print(f"Tiempo promedio de espera en fila: {promedio_espera:.2f} minutos")
    print(f"Tiempo promedio en el sistema (espera + servicio): {promedio_sistema:.2f} minutos")