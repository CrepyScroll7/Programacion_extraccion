import subprocess
import sys
import extraccion_limpieza
import carga_sql

def menu():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Extracción y Limpieza de Datos")
        print("2. Carga de Datos a SQL Server")
        print("3. Visualización")
        print("4. Salir")

        opcion = input("\nIngrese el numero de la opción a realizar: ")

        if opcion == "1":
            print(">>> Ejecutando Extracción y Limpieza de Datos <<<")
            extraccion_limpieza.run()
            print(">>> Proceso Finalizado <<<")

        elif opcion == "2":
            print(">>> Ejecutando Carga de Datos a SQL Server <<<")
            carga_sql.run()
            print(">>> Proceso Finalizado <<<")

        elif opcion == "3":
            print(">>> Iniciando Aplicación Streamlit <<<")
            subprocess.run([
                sys.executable, "-m", "streamlit", "run", "app.py"
            ])

        elif opcion == "4":
            print("\nSaliendo del programa...")
            sys.exit()

        else:
            print("\nError: opción invalida.")
            print("Intente nuevamente ingresando un numero del 1 al 4 según la opción a ejecutar.")

menu()