"""
Proyecto: Suite de Simulación de sistemas
Asignatura: Simulación de Sistemas
Temas integrados:
- Unidad 1 & 7: Líneas de Espera (teoria de Colas)
- Unidad 3: Generadores Congruenciales (números pseudoaleatorios)
- Unidad 4: Pruebas Estadísticas (Promedios, Poker, K-S, Corridas)
- Unidad 5: Variables Aleatorias No-Uniformes (Inversa, Rechazo, Composición)
"""

import sys
import numpy as np
import pandas as pd
from scipy import stats

# 1. Módulos de unidad 1&7: Líneas de espera

def ejec_colas_caja():
    print("\n" + "="*65)
    print("SIMULACIÓN DE COLAS EN VENTANILLA (EVENTOS DISCRETOS)")
    print("="*65)
    
    # 1. Verifica que ambas listas tengan la misma cantidad de elementos
    llegadas = [0, 2, 3, 5]
    servicios = [3, 4, 2, 3]
    
    t_inicio, t_espera, t_salida, t_sistema = [], [], [], []
    t_caja_libre = 0
    
    # 2. Todo el bloque dentro del for debe llevar sangría (4 espacios)
    for arr, dur in zip(llegadas, servicios):
        inicio = max(arr, t_caja_libre)
        espera = inicio - arr
        salida = inicio + dur
        sistema = salida - arr
        
        # IMPORTANTE: Estas líneas DEBEN estar DENTRO del bucle for
        t_inicio.append(inicio)
        t_espera.append(espera)
        t_salida.append(salida)
        t_sistema.append(sistema)
        
        t_caja_libre = salida
        
    # 3. Aquí todas las listas ya tienen 4 elementos y el DataFrame se crea sin error
    df = pd.DataFrame({
        'Cliente': range(1, len(llegadas) + 1),
        'T_Llegada': llegadas,
        'T_Servicio': servicios,
        'T_Inicio': t_inicio,
        'T_Espera_Fila': t_espera,
        'T_Salida': t_salida,
        'T_Sistema': t_sistema
    })
    
    print("\nTabla de Simulación:")
    print(df.to_string(index=False))
    print(f"\nTiempo promedio de espera en fila : {df['T_Espera_Fila'].mean():.2f} min")
    print(f"Tiempo promedio total en sistema  : {df['T_Sistema'].mean():.2f} min")

# Generaodres Pseudoaleatorios

def ejec_congurecial_mixto():
    #Generador Congruncial Lineal Mixto: X_{i+1} = (a * X_i + c) mod m
    print("\n" + "="*65)
    print("Algoritmo congrucnial mixto")
    print("="*65)

    X0, a, c, m= 4,5,7,8
    Xi = X0
    historial = []

    for i in range(m):
        XI_sig = (a * Xi + c) % m
        ri = XI_sig / m
        historial.append({'Iteracion (i)': i + 1, 'X_i': XI_sig, 'r_i (0,1)' : ri})
        Xi = XI_sig
        if Xi == X0: break

    df = pd.DataFrame(historial)
    print(f"\n Parametros del modelo: Semilla(X0) = {X0}, a={a}, c={c}, m={m}")
    print("\nSecuencia obtenida: ")
    print(df.to_string(index=False))
    print(f"\n Periodo alcanzado: {len(df)} iteraciones completas.")

# Pruebas estadñisticas de aleatoriedad
def ejec_prueba_promedio():
    #Prueba Z de promedios (uniformidad)
    print("\nPrueba de promedios (uniformidad)")
    print("="*65)

    R=[0.375, 0.750, 0.625, 0.000, 0.875, 0.250, 0.125, 0.500, 0.450, 0.550]
    n = len(R)
    r_bar = np.mean(R)
    alpha = 0.05

    Z0 = (r_bar - 0.5) / ( 1 / np.sqrt(12*n))
    Z_critico = stats.norm.ppf(1 - alpha/2)
    pasa = abs(Z0) < Z_critico

    print(f"Datos (n={n}: {R})")
    print(f"Media muestral (r_bar): {r_bar:.4f}")
    print(f"Estdistio Z0: {Z0:.4f}")
    print(f"Valor Critico Z(0.05): +- {Z_critico:.4f}")
    print(f"Dictmen: {'Aprobado (Es uniforme)' if pasa else 'Rechazado'}")

def ejec_prueba_ks():
    """
    Prueba de Kolmgrov-Smirnov (KS para uniformidad)
    Compara la funciòn de distribuciòn acumulada observada F_N(x) contra la teórica F(X)
    Ideal para muestras pequeñas (n < 30)
    """
    print("\n"+"="*65)
    print("Prueba de Kolmogrov-smirnov (K-S de uniformidad)")
    print("="*65)

    #Muestra de números r_i
    R = [0.05, 0.14, 0.44, 0.81, 0.93]
    n = len(R)
    R_sort = sorted(R) # Es requisito fundamental ordenar la muestra de menor a mayor

    d_mas = [] # Distancias positivas D+ = max (i/n - Ri)
    d_menos = [] # Distancias negativas D- = max (Ri - (i-1) / n)

    #Recordemos la muestra ordenada para medir desviaciones
    for i in range (1, n+1):
        i_over_n = i/n
        i_minus1_over_n = (i-1)/n
        val = R_sort[i-1]

        d_mas.append(i_over_n - val)
        d_menos.append(val - i_minus1_over_n)

    #El estadístico D es la máxima desviación observada entre D+ y D-
    D_calculado = max(max(d_mas),max(d_menos))

    #Valor crítico en tabla K-S para aplha = 0.05 y n=5
    D_critico = 0.564
    pasa = D_calculado < D_critico

    print(f"Muestra ordenada (n={n}): {R_sort}")
    print(f"Desviación máxima D+: {max(d_mas):.4f}")
    print(f"Desviación màxima D-: {max(d_menos):.4f}")
    print(f"Estadistico D observado: {D_calculado:.4f}")
    print(f"Valor critico D (alpha=0.05): {D_critico:.4f}")
    print(f"Dictamen Final: {'Aprobado (Distribucion uniforme aceptada)' if pasa else 'Rechazado'}")

def ejec_prueba_poker():
    """
    Clasifica los primeros 3 decimales de cada número en combinaciones
    Todos diferentes (TD) -> Probablidad teorica: 0.720
    Un Par (1P) -> Probabilidad teorica: 0.270
    Tercia (T) -> Probabilidad teorica: 0.010
    """

    print("\n"+"="*65)
    print("Prueba poker (evaluaciòn de independencia)")
    print("="*65)

    #Muestra de números r_i
    R=[0-375, 0.775, 0.625, 0.888, 0.125]
    n=len(R)
    td, p1, t=0, 0, 0

    #Clasificación por analisis de digitos
    for r in R:
        #Extraemos los 3 primeros digitos decimales como caracteres
        d_str = f"{3:.3f}".split('.')[:3]

        #Un conjunt (set) elimina duplicados; su longitud indica cuantos digitos únicos existen
        unicos = len(set(d_str))
        if unicos == 3:
            td += 1 #3 digitos diferentes
        elif unicos == 2:
            p1 += 1 #2 dìgitos iguales, 1 diferente
        else:
            t += 1 # 3 digitos iguales

    #Arrelgos para la prueba Chi-cuadrada
    O = np.array([td, p1, t]) #Frecuencia observadas
    prob = np.array([0.720, 0.270, 0.010]) #Probabilidades esperadas
    E = n * prob #Frecuencias ESperadas (n * p_i)

    #Calculo estadistico Chi0^1 = Suma ((O_i - E_i)^2 / E_i)
    chi0 = np.sum((O - E)**2 / E)

    #Valor critico de Chi-cuadrada con k-1 = 3-1 = 2 grados de libertad
    chi_cri = stats.chi2.ppf(0.95, df=2)
    pasa = chi0 < chi_cri

    print(f"Muestra evaluada (n={n}): {R}")
    print(f"Frecuencia observadas [TD, 1P, T]: {O}")
    print(f"Frecuencia esperadas [TD, 1P, T]: {np.round(E,2)}")
    print(f"Estadistio Chi0^2 Caculado: {chi0:.4f}")
    print(f"Valor Critico Chi^2 (0.05, df=2): {chi_cri:.4f}")
    print(f"Dictamen Final: {'Aprobado (Secuencia independiente)'
                             if pasa else 'Rechazado (Patrones atípicos)'}")

def ejec_prueba_corridas():
    """
    Verifica la independencia anlizando si la secuencia alterna entre valores mayores (+)
    y menores (-) a la media de forma puramente aleatoria
    """
    print("\n"+"="*65)
    print("Prueba de corridas (arriba y abajo de la media)")
    print("="*65)

    R= [0.34, 0.89, 0.12, 0.56, 0.78, 0.90, 0.05, 0.43, 0.67, 0.21]
    n=len(R)

    #1. Mapeo de la secuencia a signos: '+' si r>=0.5, '-" si r<0.5"
    signos = ['+' if r >= 0.5 else '-' for r in R]

    #2. Conteo de cambios de racha o corridas (Co)
    corridas = 1
    for i in range (1, len(signos)):
        if signos[i] != signos[i-1]:
            corridas += 1

    #3. Conteo de apariciones de cada signo
    n1 = signos.count('+')
    n2 = signos.count('-')

    #4. Cálculo de la media y varianza teóricas de las corridas
    mu_co = ((2 * n1 * n2) / n) + 1
    var_co = (2 * n1 * n2 * (2 * n1* n2 - n)) / (n**2 * (n-1))

    #5. Estadistico Z0 estandarizado
    Z0 = (corridas - mu_co) / np.sqrt (var_co)
    pasa = abs (Z0) < 1.96

    print(f"Muestra analizada (n={n}): {R}")
    print(f"Secuencia binaria de signos: {''.join(signos)}")
    print(f"Número de corridas (Co): {corridas}")
    print(f"Media esperada de corridas: {mu_co:.4f}")
    print(f"Estdistico Z0 Caclulado: {Z0:.4f}")
    print(f"Dictamen final: {'Aprobado (Sin patrones de tendencia)' if pasa else 'Rechazado'}")

#Generaciòón de varibales aleatorias no-uniformes
def ejec_transformacion_inversa():
    """
    Genera valores de una distribuciòn exponencial continua resolviendo F(X) = r: x = -ln(1-r)/lamda
    """
    print("\n"+"="*65)
    print("Método de la transformaciòn inversa (exponencial)")
    print("="*65)
    print("Formula aplicada X = -ln(1-r)/lamda")

    lamnda_param = 2.0 # TAsa de atencion o arribos (ej. 2 eventos por minuto)
    np.random.seed(42) #Fijamos semilla para la reproductibilidad

    #Generamos 5 números pseudoaleatorios uniformes r_i en (0,1)
    r_valores = np.random.uniform (0,1,5)

    #Transformaciòn matematica a la distribucion objetiva (exponencial)
    x_variables = -np.log(1-r_valores)/lamnda_param

    #Organizaciòn en DataFrame
    df = pd.DataFrame({
        'i': range (1,6),
        'r_i (Unifrome 0,1)': np.round(r_valores, 4),
        'Xi (Exponencial Generada)': np.round(x_variables,4)
    })

    print(f"\nTasa parametrizada (Lamda) = {lamnda_param} eventos/minuto")
    print(df.to_string(index=False))
    print("\nAplicación: Modela tiempos entre llegadas de clientes o tiempos de servicios.")

def ejec_metodo_rechazo():
    """
    Genera variables aleatorias con funciòn de densidad f(X) = 2x en el intervalo usando una funciòn
    envolvente g(x) = 1 (Uniforme) y un multiplicador M=2
    """

    print("\n"+"="*65)
    print("Mètodo de aceptaciòn y rechazo")
    print("="*65)
    print("Funciòn objetivo: f(x) = 2x en | envolvente g(x) = 1 | M = 2")

    M = 2.0
    aceptados = []
    intentos = 0

    np.random.seed(10)

    #Bucle de muestreo hasta obtener 5 variables válidas
    while len(aceptados) < 5:
        intentos += 1
        r1 = np.random.uniform (0,1) #r1 propone la coordenada X candidata
        r2 = np.random.uniform (0,1) #r2 actua como filto probabilistico
        fx = 2 * r1 #Evaluamos f(x) en el valor candidato
        gx = 1.0 #Evaluamos la funcion envolvente g(x)

        #Condicion de aceptación: r2 <= f(x) / (M*g(x))
        if r2 <= fx / (M * gx):
            aceptados.append({
                'Intento': intentos,
                'r1 (Candidato x)': round(r1, 4),
                'r2 (Filtro)': round(r2, 4),
                'X_Aceptado': round(r1, 4)
            })

    df = pd.DataFrame(aceptados)
    print(f"\nResultados (Obtenidas 5 varibalesen {intentos} intentos toales):")
    print(df.to_string(index=False))
    print(f"\nEficiencia observada del algoritmo: {(5/intentos) * 100:.1} % de aceptación.")

def ejec_metodo_composicion():
    """
    Genera una variable aleatoria triangular simetrica en sumando dos variables uniformes
    indepedientes: X = r1 + r2
    """

    print("\n"+"="*65)
    print("Metodo de composiciòn (distribuciones uniformes)")
    print("="*65)
    print("Mecanica: X = r1 + r2 (Composicion de 2 distribuciones uniformes)")

    np.random.seed(15)
    registros = []

    #Generamos 5 variables compuestas
    for i in range(1,6):
        r1 = np.random.uniform(0,1) #Primera componente uniforme
        r2 = np.random.uniform(0,1) #Segunda componente uniforme
        x = r1 + r2 #Composicion por suma

        registros.append({
            'i': i,
            'r1 (Uniforme 1)': round(r1, 4),
            'r2 (Uniforme 2)': round(r2, 4),
            'X_Triangular': round(x,4)
        })

    df = pd.DataFrame(registros)
    print(df.to_string(index=False))
    print("\nAplicacion: Modela duracines de proyectos (PERT) con estimaciones pesimistas y optimistas")

#Control de navegaciòn y menus interactivos
def pausa():
    #Detiene la consola para permitir la lectura de resultados antes de limpiar la pantalla
    input("\n[Presiona ENTER para regresar al submenú...]")

def menu_colas():
    #Submenú interactivo para la Unidad 1&7
    while True:
        print("\n"+"-"*50)
        print("Unidad 1 & 7: Sistemas de Lineas de Espera")
        print("-"*50)
        print("1. Simulación de ventanilla (eventos discretos)")
        print("B. Regresar al Menú princial")
        print("Q. Salir del programa")

        opc = input("\nSelecciona una opcion: ").strip().lower()
        if opc == '1': ejec_colas_caja(); pausa()
        elif opc == 'b': break
        elif opc in ['q', 'exit']: sys.exit(0)
        else: print("Opcion no valida. Intenta de nuevo.")

def menu_generadores():
    #Submenú interactivo para la Unidad 3
    while True:
        print("\n"+"-"*50)
        print("Unidad 3: Generadores pseudoaleatorios")
        print("-"*50)
        print("1. Algoritmo Congruencial Mixto")
        print("B. Regresar al Menú princial")
        print("Q. Salir del programa")

        opc = input("\nSelecciona una opcion: ").strip().lower()
        if opc == '1': ejec_congurecial_mixto(); pausa()
        elif opc == 'b': break
        elif opc in ['q', 'exit']: sys.exit(0)
        else: print("Opcion no valida. Intenta de nuevo.")

def menu_pruebas():
    #Submenú interactivo para la Unidad 4
    while True:
        print("\n"+"-"*50)
        print("Unidad 4: Pruebas Estadisticas de Aleatoriedad")
        print("-"*50)
        print("1. Prueba 4.1: Promedios (Uniformidad Z)")
        print("2. Prueba 4.5: Kolmogrov-Smirnov (Uniformidad K-S)")
        print("3. Prueba 4.6: Poker (Independencia para 3 digitos)")
        print("4. Prueba 4.7: Corridas Arriba/Abajo (Independencia)")
        print("B. Regresar al Menú princial")
        print("Q. Salir del programa")

        opc = input("\nSelecciona una opcion: ").strip().lower()
        if opc == '1': ejec_prueba_promedio(); pausa()
        elif opc == '2': ejec_prueba_ks(); pausa()
        elif opc == '3': ejec_prueba_poker(); pausa()
        elif opc == '4': ejec_prueba_corridas(); pausa()
        elif opc == 'b': break
        elif opc in ['q', 'exit']: sys.exit(0)
        else: print("Opcion no valida. Intenta de nuevo.")

def menu_variables():
    #Submenú interactivo para la Unidad 5
    while True:
        print("\n"+"-"*50)
        print("Unidad 5: Generación de Variables No-Uniformes")
        print("-"*50)
        print("1. Prueba 5.1: Metodo de la Transformacion Inversa")
        print("2. Prueba 5.2: Metodo de Aceptación y Rechazo")
        print("3. Prueba 5.3: Metodo de Composicion")
        print("B. Regresar al Menú princial")
        print("Q. Salir del programa")

        opc = input("\nSelecciona una opcion: ").strip().lower()
        if opc == '1': ejec_transformacion_inversa(); pausa()
        elif opc == '2': ejec_metodo_rechazo(); pausa()
        elif opc == '3': ejec_metodo_composicion(); pausa()
        elif opc == 'b': break
        elif opc in ['q', 'exit']: sys.exit(0)
        else: print("Opcion no valida. Intenta de nuevo.")

def menu_principal():
    #Bucle principal de ejecucion del programa
    while True:
        print("\n"+"="*65)
        print("Suite de Simulacion de Sistemas - Menú principal")
        print("="*60)
        print("1. Unidad 1 & 7: Teoria de Colas (Líneas de Espera)")
        print("2. Unidad 3: Generación de Números Pseudoaleatorios")
        print("3. Unidad 4: Pruebas Estadisticas de Aleatoriedad")
        print("4. Unidad 5: Variables Aleatorias No-Uniforme")
        print("Q. Salir del programa")
        print("="*65)

        opc = input("\nSelecciona un tema o accion: ").strip().lower()
        if opc == '1': menu_colas()
        elif opc == '2': menu_generadores()
        elif opc == '3': menu_pruebas()
        elif opc == '4': menu_variables()
        elif opc in ['q', 'exit']:
            print("\n¡Gracias por usar la Suite de Simulacion! Exito en tu proxima clase\n")
            break
        else: print("Opcion no valida. Por favor ingresa 1,2,3,4 o Q")

#Punto de Entrada del programa
if __name__ == "__main__":
    menu_principal()