def registrar_compra(catalogo):
    """Permite cargar productos al carrito hasta que el usuario finalice."""
    carrito = []

    while True:
        mostrar_catalogo(catalogo)
        print("\n0. Finalizar compra")

        codigo = validar_numero_entero("Ingrese el código del producto: ", minimo=0, permitir_cero=True)

        if codigo == 0:
            break

        if codigo not in catalogo:
            print("Error: código inexistente. Intente nuevamente.")
            continue

        cantidad = validar_numero_entero("Ingrese la cantidad: ", minimo=1)

        producto = catalogo[codigo]
        subtotal_linea = producto["precio"] * cantidad

        descuento_linea = 0
        if cantidad >= 3:
            descuento_linea = subtotal_linea * 0.10

        total_linea = subtotal_linea - descuento_linea

        carrito.append({
            "codigo": codigo,
            "nombre": producto["nombre"],
            "precio": producto["precio"],
            "cantidad": cantidad,
            "subtotal": subtotal_linea,
            "descuento": descuento_linea,
            "total": total_linea
        })

        print(f"Agregado: {cantidad} x {producto['nombre']}")
        if cantidad >= 3:
            print("¡Promo aplicada! Se otorgó un 10% de descuento por cantidad.")

    return carrito


def calcular_total(carrito):
    """Calcula el total general del carrito y aplica un descuento por monto."""
    subtotal_general = sum(item["subtotal"] for item in carrito)

    descuento_general = 0.0
    if subtotal_general > 5000:
        descuento_general = subtotal_general * 0.05

    total_general = subtotal_general - descuento_general
    return subtotal_general, descuento_general, total_general


def generar_ticket(carrito, subtotal_general, descuento_general, total_general, estadisticas):
    """Imprime el ticket y actualiza las estadísticas del sistema."""
    print("\n=== TICKET DE COMPRA ===")
    print("Producto | Cantidad | Precio unit. | Total")
    print("--------------------------------------------")

    for item in carrito:
        print(f"{item['nombre']} | {item['cantidad']} | ${item['precio']:.2f} | ${item['total']:.2f}")

    print(f"Subtotal: ${subtotal_general:.2f}")
    print(f"Descuento aplicado: ${descuento_general:.2f}")
    print(f"Total a pagar: ${total_general:.2f}")

    estadisticas["ventas_realizadas"] += 1
    estadisticas["monto_total"] += total_general

    for item in carrito:
        estadisticas["productos_vendidos"] += item["cantidad"]
        estadisticas["ventas_por_producto"][item["nombre"]] = (
            estadisticas["ventas_por_producto"].get(item["nombre"], 0) + item["cantidad"]
        )

    if estadisticas["ventas_por_producto"]:
        producto_mas_vendido = max(
            estadisticas["ventas_por_producto"],
            key=estadisticas["ventas_por_producto"].get
        )
        estadisticas["producto_mas_vendido"] = producto_mas_vendido


def mostrar_estadisticas(estadisticas):
    """Muestra las estadísticas generales del supermercado."""
    print("\n=== ESTADÍSTICAS ===")
    print(f"Ventas realizadas: {estadisticas['ventas_realizadas']}")
    print(f"Productos vendidos: {estadisticas['productos_vendidos']}")
    print(f"Monto total facturado: ${estadisticas['monto_total']:.2f}")
    print(f"Producto más vendido: {estadisticas['producto_mas_vendido']}")


def mostrar_menu():
    """Imprime el menú principal del sistema."""
    print("\n=== SUPERMERCADO ===")
    print("1. Ver catálogo")
    print("2. Iniciar compra")
    print("3. Ver estadísticas")
    print("4. Salir")


def main():
    catalogo = {
        1: {"nombre": "Leche", "precio": 1200},
        2: {"nombre": "Pan", "precio": 800},
        3: {"nombre": "Arroz", "precio": 1500},
        4: {"nombre": "Yogur", "precio": 1000},
        5: {"nombre": "Galletitas", "precio": 900}
    }

    estadisticas = {
        "ventas_realizadas": 0,
        "productos_vendidos": 0,
        "monto_total": 0.0,
        "producto_mas_vendido": "Ninguno",
        "ventas_por_producto": {}
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_catalogo(catalogo)
        elif opcion == "2":
            carrito = registrar_compra(catalogo)
            if carrito:
                subtotal_general, descuento_general, total_general = calcular_total(carrito)
                generar_ticket(carrito, subtotal_general, descuento_general, total_general, estadisticas)
            else:
                print("No se registraron productos.")
        elif opcion == "3":
            mostrar_estadisticas(estadisticas)
        elif opcion == "4":
            print("Gracias por usar el sistema.")
            break
        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSistema detenido por el usuario.")
    except EOFError:
        print("\nSe cerró la entrada de datos.")