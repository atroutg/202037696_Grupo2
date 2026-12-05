# Autor: Jordan Rada
MODBUS_TUF = {
    "0x01": {
        "name": "Caudal Instantáneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "name": "Velocidad del Fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "name": "Totalizador Positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}


def buscar_registro(
    consulta: str, registros: dict
) -> tuple[str | None, dict | None]:
    """Busca un registro por dirección hexadecimal o por nombre."""
    clave_limpia = consulta.strip()

    # Búsqueda directa por dirección hexadecimal ('0xff' -> '0xFF')
    if clave_limpia.lower().startswith("0x"):
        hex_normalizado = "0x" + clave_limpia[2:].upper()
        datos = registros.get(hex_normalizado)
        if datos is not None:
            return hex_normalizado, datos

    # Búsqueda alternativa por nombre de registro
    objetivo = clave_limpia.lower()
    for direccion, datos in registros.items():
        nombre = datos.get("name", "")
        if isinstance(nombre, str) and nombre.lower() == objetivo:
            return direccion, datos

    return None, None


def mostrar_especificaciones(direccion: str, datos: dict) -> None:
    """Imprime ordenadamente los parámetros técnicos del registro."""
    print("\n--- Especificaciones del Registro ---")
    print(f"Dirección Hex : {direccion}")
    print(f"Nombre        : {datos.get('name', 'No definido')}")
    print(f"Unidad (unit) : {datos.get('unit', 'No definida')}")
    print(f"Multiplicador : {datos.get('multiplier', 'No definido')}")
    print(f"Tipo Modbus   : {datos.get('modbus_type', 'No definido')}")
    print("------------------------------------\n")


def main() -> None:
    max_consultas = 10  # Límite de seguridad para acotar el ciclo
    consultas_realizadas = 0

    print("=== Consulta Segura de Registros Modbus - TUF-2000M ===")
    print(
        "Registros disponibles: 0x01 (Caudal Instantáneo), "
        "0x03 (Velocidad del Fluido), 0x09 (Totalizador Positivo)"
    )
    print("Escribe 'salir' para terminar.\n")

    while consultas_realizadas < max_consultas:
        restantes = max_consultas - consultas_realizadas
        entrada = input(
            f"[{consultas_realizadas + 1}/{max_consultas}] "
            "Ingrese dirección hex o nombre de registro: "
        ).strip()

        if entrada.lower() in {"salir", "exit", "q"}:
            print("Consulta finalizada por el usuario.")
            break

        if not entrada:
            print(
                "Entrada vacía. Por favor ingrese una dirección "
                "o nombre válido.\n"
            )
            continue

        consultas_realizadas += 1
        direccion, datos = buscar_registro(entrada, MODBUS_TUF)

        if datos is not None and direccion is not None:
            mostrar_especificaciones(direccion, datos)
        else:
            print(f"No se encontró ningún registro para '{entrada}'.")
            print(
                "Consultas restantes antes del límite de seguridad: "
                f"{restantes - 1}\n"
            )
    else:
        print(
            "\nSe alcanzó el límite numérico de seguridad "
            f"({max_consultas} consultas). "
            "Reinicie el programa para continuar."
        )


if __name__ == "__main__":
    main()
