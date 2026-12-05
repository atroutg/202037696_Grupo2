# Autor: Jordan Rada
# Se inicializan variables para la simulación
monitoreo = True
# Bandera de control del bucle
nivel = 10
# Nivel del tanque
ciclo = 0
# Contador de iteraciones (seguridad)
max_ciclos = 40
# Límite de iteraciones para evitar bucle infinito

# Bucle de control
while monitoreo and ciclo < max_ciclos:
    ciclo += 1
    print(f"\n--- Ciclo #{ciclo} | Nivel actual: {nivel}% ---")

    # Condición crítica
    if nivel == 0 or nivel == 100:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False
    # Controlar apagado de la bomba
    elif nivel > 85:
        print("Control: Bomba apagada")
        nivel -= 4
        8
    # Controlar rango de operación de la bomba
    elif 15 <= nivel <= 85:
        print("Control: Operación hidráulica normal")
        nivel += 2
    # Controlar encendido de la bomba
    elif 1 <= nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5
    else:
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= 4

    # Mensaje de fin de simulación
    if ciclo >= max_ciclos:
        print(
            ">>> Simulación finalizada por límite de ciclos de seguridad <<<"
        )
