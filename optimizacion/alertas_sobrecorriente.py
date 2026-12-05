"""Alertas por sobrecorriente en una subestación eléctrica (Tarea 4).

Versión optimizada: la búsqueda lineal O(N) se reemplazó por un
frozenset con consultas O(1).
Autor: Bryan Antonio Rangel Barrios.
"""

import timeit

UMBRAL_SOBRECORRIENTE_A = 25.0

historial_corriente_a = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000

# Índice hash construido una sola vez: búsquedas en tiempo O(1).
lecturas_registradas = frozenset(historial_corriente_a)


def verificar_valor_critico(valor):
    """Verifica si la lectura existe y alerta si supera el umbral.

    Args:
        valor: corriente medida en amperios (A).

    Returns:
        True si la lectura está en el historial; False en caso contrario.
    """
    existe = valor in lecturas_registradas
    if existe and valor > UMBRAL_SOBRECORRIENTE_A:
        print("ALERTA DE SOBRECORRIENTE DETECTADA EN LA SUBESTACIÓN: "
              f"{valor} A supera el límite de {UMBRAL_SOBRECORRIENTE_A} A")
    return existe


def buscar_lineal(valor):
    """Versión original O(N), conservada solo para comparar tiempos."""
    existe = False
    for lectura in historial_corriente_a:
        if lectura == valor:
            existe = True
    return existe


def medir_tiempos(repeticiones=200):
    """Compara el tiempo promedio por consulta de ambas versiones."""
    t_lineal = timeit.timeit(lambda: buscar_lineal(12.8),
                             number=repeticiones) / repeticiones
    t_hash = timeit.timeit(lambda: 12.8 in lecturas_registradas,
                           number=repeticiones) / repeticiones
    print(f"Búsqueda lineal O(N): {t_lineal * 1e6:10.2f} µs por consulta")
    print(f"Búsqueda frozenset O(1): {t_hash * 1e6:7.3f} µs por consulta")
    print(f"Mejora: {(1 - t_hash / t_lineal) * 100:.2f} %")


if __name__ == "__main__":
    print(verificar_valor_critico(30.2))
    print(verificar_valor_critico(12.8))
    medir_tiempos()
