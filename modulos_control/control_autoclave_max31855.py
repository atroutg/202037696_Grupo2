import time

# Armando Trout Garcia

# Variables iniciales de simulación.
temperatura = 110  # Temperatura inicial del autoclave en grados Celsius.
sistema_activo = True

# Variables de control del muestreo.
muestra = 0
MAX_MUESTRAS = 12  # Número máximo de muestras a tomar.
PERIODO_MUESTREO = 0.1  # Tiempo en segundos entre cada muestra.

while sistema_activo and muestra < MAX_MUESTRAS:
    muestra += 1

    print(
        f"Muestra {muestra:02d} | "
        f"Temperatura: {temperatura:.2f} °C"
    )

    if temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False  # Se detiene el sistema por seguridad.
    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2
    elif 115 <= temperatura <= 121:
        print("Estado: Fase estable de esterilización")
        temperatura += 1
    else:
        print("Estado: Enfriamiento activo")
        temperatura -= 3

    if sistema_activo:
        time.sleep(PERIODO_MUESTREO)

if sistema_activo:
    print(
        "Fin de simulación: "
        "se alcanzó el límite de muestras."
    )
