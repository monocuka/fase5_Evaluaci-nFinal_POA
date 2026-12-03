"""UNAD - Fundamentos de Programacion, Fase 5, Problema 3.
Control de inventario y reabastecimiento - Beauty by Eli Osorio.
Las cantidades son simuladas y se utilizan unicamente para el ejercicio.
"""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula cuantas unidades se necesitan para alcanzar el minimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reabastecimiento(inventario):
    """Recorre la matriz e informa cuanto pedir de cada articulo."""
    print("CONTROL DE INVENTARIO - BEAUTY BY ELI OSORIO")
    print("=" * 83)
    print(f"{'CODIGO':<8} {'PRODUCTO':<38} {'ACTUAL':>8} {'MINIMO':>8} {'A PEDIR':>9}")
    print("-" * 83)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        print(f"{codigo:<8} {nombre:<38} {stock_actual:>8} {stock_minimo:>8} {cantidad_a_pedir:>9}")

    print("=" * 83)
    print("A PEDIR: unidades necesarias para alcanzar el stock minimo.")


def probar_calculos():
    """Comprueba los casos clave de la logica del problema 3."""
    casos = [
        ("Por debajo del minimo", 3, 8, 5),
        ("Igual al minimo", 5, 5, 0),
        ("Por encima del minimo", 8, 5, 0),
        ("Sin existencias", 0, 5, 5),
    ]

    print("\nPRUEBAS DE FUNCIONAMIENTO")
    print("-" * 65)
    for descripcion, actual, minimo, esperado in casos:
        obtenido = calcular_cantidad_a_pedir(actual, minimo)
        estado = "CORRECTA" if obtenido == esperado else "ERROR"
        print(f"{descripcion}: actual={actual}, minimo={minimo}, "
              f"esperado={esperado}, obtenido={obtenido} -> {estado}")
        assert obtenido == esperado, f"Fallo la prueba: {descripcion}"
    print("Todas las pruebas finalizaron correctamente.")


# Matriz: [código, nombre del artículo, stock actual, stock mínimo].
# Los códigos B001-B005 son internos y las existencias son simuladas.
inventario_beauty = [
    ["B001", "Champu Rescue Me Kuul", 3, 8],
    ["B002", "Mascarilla Cure Me Kuul", 2, 5],
    ["B003", "Peroxido Kuul de 20 volumenes", 6, 4],
    ["B004", "Tintes Kuul", 4, 10],
    ["B005", "Tratamiento Rescue Me Kuul", 1, 5],
]


if __name__ == "__main__":
    mostrar_reabastecimiento(inventario_beauty)
    probar_calculos()
