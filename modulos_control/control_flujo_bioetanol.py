"""Control de flujo en destiladora de bioetanol (Tarea 2).

Caudalímetro electromagnético con salida 4-20 mA escalada a L/min.
Autor: Bryan Antonio Rangel Barrios.
"""

# Módulo 1: restricciones tomadas del datasheet
MAX_ITERACIONES = 50       # ciclos de control por lote
Q_MIN_OPTIMO = 12.0        # L/min
Q_MAX_OPTIMO = 18.0        # L/min
Q_TURBULENCIA = 25.0       # L/min
LECTURAS_SOSTENIDAS = 3    # lecturas seguidas sobre 25 L/min
PASO_APERTURA = 1.5        # L/min al abrir la electroválvula
PASO_CIERRE = 2.0          # L/min al cerrar la compuerta


def registrar(ciclo, caudal, texto):
    """Imprime una línea de registro del ciclo de control."""
    print(f"Ciclo {ciclo + 1:2d} | {caudal:5.1f} L/min | {texto}")


# Módulo 2: controlador de zona (if-elif-else)
def controlar(caudal):
    """Devuelve el mensaje y la corrección según la zona de caudal."""
    if caudal < Q_MIN_OPTIMO:
        return ("Ajuste: Abriendo electroválvula de entrada",
                PASO_APERTURA)
    elif caudal <= Q_MAX_OPTIMO:
        return ("Ajuste: Caudal de destilación en zona óptima",
                0.0)
    else:
        return ("Ajuste: Cerrando compuerta por exceso de flujo",
                -PASO_CIERRE)


# Módulo 3: supervisor del lote (for + guardia de seguridad)
def procesar_lote(nombre, caudal, perturbaciones):
    """Procesa un lote y devuelve False si se descarta por turbulencia."""
    print(f"\n=== {nombre}: caudal inicial {caudal:.1f} L/min ===")
    lecturas_altas = 0
    ciclos_optimos = 0
    ultimo_mensaje = ""
    for ciclo in range(MAX_ITERACIONES):
        caudal += perturbaciones.get(ciclo, 0.0)
        if caudal > Q_TURBULENCIA:
            lecturas_altas += 1
            registrar(ciclo, caudal, f"ALERTA: turbulencia "
                      f"{lecturas_altas}/{LECTURAS_SOSTENIDAS}")
            if lecturas_altas == LECTURAS_SOSTENIDAS:
                print("VALIDACIÓN: Lote descartado por turbulencia")
                return False
        else:
            lecturas_altas = 0
        mensaje, correccion = controlar(caudal)
        if correccion == 0.0:
            ciclos_optimos += 1
        if mensaje != ultimo_mensaje:
            registrar(ciclo, caudal, mensaje)
            ultimo_mensaje = mensaje
        caudal += correccion
    print(f"Lote completado: {MAX_ITERACIONES} ciclos, "
          f"{ciclos_optimos} en zona óptima, "
          f"caudal final {caudal:.1f} L/min")
    return True


# Programa principal: dos lotes de prueba
if __name__ == "__main__":
    # {ciclo: variación en L/min} = golpes de la bomba de mosto
    procesar_lote("Lote A", 8.0, {15: 7.0, 30: 9.0, 40: -6.0})
    procesar_lote("Lote B", 14.0, {20: 12.0, 21: 3.0, 22: 3.0})
