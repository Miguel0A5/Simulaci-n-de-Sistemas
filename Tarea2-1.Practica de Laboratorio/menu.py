# Importamos los módulos correspondientes a cada simulación
import generador_mixto
import generador_multiplicativo

def mostrar_menu():
    """
    Imprime las opciones del sistema en la consola para el usuario.
    """
    print("\n" + "="*60)
    print(" --- SISTEMA DE SIMULACIÓN INTEGRAL: Local Random---")
    print("="*60)
    print("1. Ejecutar Simulación Completa (Generador Mixto + Colas)")
    print("2. Ejecutar Simulación Completa (Generador Multiplicativo + Colas)")
    print("3. Salir")
    print("="*60)

def main():
    """
    Bucle principal del programa que mantiene el menú activo hasta que el
    usuario decida salir explícitamente usando la opción 3.
    """
    while True:
        # Mostramos la interfaz del menú en cada iteración del bucle
        mostrar_menu()
        
        # Capturamos la entrada de texto del usuario
        opcion = input("Seleccione una opción (1-3): ")
        
        # Validamos la opción elegida y llamamos al método ejecutar() del módulo correspondiente
        if opcion == '1':
            # Ejecuta de forma independiente el script del generador mixto
            generador_mixto.ejecutar()
        elif opcion == '2':
            # Ejecuta de forma independiente el script del generador multiplicativo
            generador_multiplicativo.ejecutar()
        elif opcion == '3':
            # Mensaje de despedida y ruptura del bucle para terminar el programa
            print("\nCerrando sistema de simulación. ¡Hasta pronto!")
            break
        else:
            # Manejo de excepciones para entradas no contempladas
            print("\nOpción no válida. Por favor intente de nuevo.")

if __name__ == "__main__":
    main()