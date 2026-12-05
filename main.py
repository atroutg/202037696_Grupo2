"""
Sistema de Automatización Industrial.

Lenguajes Interpretados - UNAD.
Grupo 202037696_2.
Autor: Armando Guillermo Trout Garcia.
"""

import runpy
from pathlib import Path


RUTA_BASE = Path(__file__).resolve().parent


def ejecutar_modulo(ruta):
    """Ejecuta el módulo seleccionado por el usuario."""
    archivo = RUTA_BASE / ruta

    if not archivo.is_file():
        print(f"\nNo se encontró el módulo: {ruta}")
        return

    runpy.run_path(str(archivo), run_name="__main__")


def mostrar_menu():
    """Muestra las opciones del sistema integrado."""
    print("\n" + "=" * 60)
    print("       SISTEMA DE AUTOMATIZACIÓN INDUSTRIAL")
    print("                 UNAD - GRUPO 2")
    print("=" * 60)
    print("1. Control de temperatura en autoclave - MAX31855")
    print("2. Consulta de registros de memoria - MPU6050")
    print("3. Sensor de nivel ultrasónico - Microsonic")
    print("4. Medidor de flujo ultrasónico - TUF-2000M")
    print("5. Control de flujo en destiladora de bioetanol")
    print("6. Alertas por sobrecorriente en subestación (CPU)")
    print("7. Consulta de registros del sensor BME680 - I2C")
    print("0. Salir del sistema")
    print("=" * 60)


def main():
    """Gestiona la ejecución del programa principal."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            ejecutar_modulo(
                "modulos_control/control_autoclave_max31855.py"
            )
        elif opcion == "2":
            ejecutar_modulo(
                "diccionarios/consulta_registros_mpu6050.py"
            )
        elif opcion == "3":
            ejecutar_modulo(
                "modulos_control/sensor_de_nivel_ultrasonico_microsonic.py"
            )
        elif opcion == "4":
            ejecutar_modulo(
                "diccionarios/medidor_de_flujo_ultrasonico_TUF-2000M.py"
            )
        elif opcion == "5":
            ejecutar_modulo(
                "modulos_control/control_flujo_bioetanol.py"
            )
        elif opcion == "6":
            ejecutar_modulo(
                "optimizacion/alertas_sobrecorriente.py"
            )
        elif opcion == "7":
            ejecutar_modulo(
                "diccionarios/consulta_registros_bme680.py"
            )
        elif opcion == "0":
            print("\nSistema finalizado correctamente.")
            break
        else:
            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
