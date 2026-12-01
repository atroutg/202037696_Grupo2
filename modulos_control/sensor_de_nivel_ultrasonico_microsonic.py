#SE INICIALIZAN VARIABLES PARA LA SIMULACION 
monitoreo= True                
# BANDERA DE CONTROL DEL BUCLE 
nivel= 10                       
# NIVEL DEL TANQUE 
ciclo= 0                       
# CONTADOR DE INTERACIONES (SEGURIDAD) 
max_ciclos= 40                 
# LIMITE DE ITERACIONES PARA EVITAR BUCLE INFINITO 
# BUCLE DE CONTROL 
while monitoreo and ciclo < max_ciclos: 
    ciclo += 1 
    print(f"\n --- ciclo # {ciclo} | Nivel actual: {nivel}% ---") 
    # CONDICIÓN CRÍTICA 
    if nivel == 0 or nivel == 100:  
        print("ERROR: Falla de lectura del sensor")  
        monitoreo = False 
# CONTROLAR APAGADO DE LA BOMBA 
    elif nivel > 85:  
        print("Control: Bomba apagada") 
        nivel -=4 
        8 
# CONTROLAR RANGO DE OPERACIÓN DE LA BOMBA 
    elif nivel >= 15 and nivel <= 85:  
        print("Control: Operación hidráulica normal")  
        nivel += 2 
# CONTROLAR ENCENDIDO DE LA BOMBA   
    elif nivel < 15 and nivel >= 1:  
        print("Control: Bomba encendida - Nivel bajo")  
        nivel += 5 
    else:  
        print("Control: Bomba apagada-Tanque lleno")  
        nivel -= 4  
# MENSAJE DE FIN DE SIMULACIÓN 
    if ciclo >= max_ciclos: 
        print(">>> Simulacion finalizada por límite de ciclos de seguridad <<<")  