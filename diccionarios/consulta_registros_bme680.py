"""Consulta segura de registros del sensor BME680 por I2C (Tarea 3).

Diccionario anidado corregido: cada dirección hexadecimal es una clave
única y sus parámetros técnicos quedan como sub-claves.
Autor: Bryan Antonio Rangel Barrios.
"""

MAPA_BME680 = {
    "0x60": {
        "nombre": "CONFIG_FILTRO",
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "nombre": "CONTROL_GAS",
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "nombre": "DATOS_HUMEDAD",
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}

MAX_CONSULTAS = 5  # Control numérico del ciclo de búsqueda


def normalizar_direccion(texto):
    """Convierte entradas como '60', '0X60' o ' 0x60 ' al formato '0x60'."""
    texto = texto.strip().lower()
    if texto.startswith("0x"):
        texto = texto[2:]
    return "0x" + texto


def buscar_registro(entrada):
    """Busca por dirección hexadecimal o por nombre usando .get()."""
    clave = normalizar_direccion(entrada)
    registro = MAPA_BME680.get(clave)
    if registro is not None:
        return clave, registro

    for direccion, datos in MAPA_BME680.items():
        if datos.get("nombre", "").upper() == entrada.strip().upper():
            return direccion, datos

    return None, None


def mostrar_registro(direccion, registro):
    """Imprime los parámetros del registro encontrado."""
    estado = "ACTIVO" if registro.get("status") else "INACTIVO"
    print("-" * 42)
    print(f" Registro         : {direccion}")
    print(f" Nombre           : {registro.get('nombre', 'Sin nombre')}")
    print(f" Estado (status)  : {estado}")
    print(f" Calibración      : {registro.get('calib_val', 'N/D')}")
    print(f" Límite operativo : {registro.get('limit', 'N/D')}")
    print("-" * 42)


def main():
    """Ejecuta el ciclo acotado de consultas del operario."""
    print("=== Consulta de registros del sensor BME680 ===")
    print("Registros disponibles:")
    for direccion, datos in MAPA_BME680.items():
        print(f"  {direccion} -> {datos.get('nombre')}")
    print(
        f"Tiene un máximo de {MAX_CONSULTAS} consultas. "
        "Escriba 'salir' para terminar.\n"
    )

    consultas = 0
    while consultas < MAX_CONSULTAS:
        consultas += 1
        entrada = input(
            f"[{consultas}/{MAX_CONSULTAS}] "
            "Dirección hex o nombre del registro: "
        )

        if entrada.strip().lower() == "salir":
            print("Consulta finalizada por el usuario.")
            break

        if entrada.strip() == "":
            print("Error: no se escribió ninguna dirección.\n")
            continue

        direccion, registro = buscar_registro(entrada)
        if registro is None:
            print(
                f"Error: el registro '{entrada.strip()}' "
                "no existe en el mapa del BME680.\n"
            )
        else:
            mostrar_registro(direccion, registro)
            print()
    else:
        print("Se alcanzó el límite de consultas permitidas.")


if __name__ == "__main__":
    main()
