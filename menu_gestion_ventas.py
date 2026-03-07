from inicializar_ventas import inicializar_datos_ventas
from mostrar_ventas import mostrar_todas_ventas
from ordenar_ventas import ordenar_ventas_por_valor
from buscar_venta import buscar_venta_por_id
from eliminar_venta import eliminar_venta
from agregar_venta import agregar_nueva_venta


def mostrar_menu_ventas():
    #Muestra el menú de gestión de ventas
    print("\n" + "="*50)
    print("GESTIÓN DE VENTAS")
    print("="*50)
    print("1. Mostrar todas las ventas")
    print("2. Ordenar ventas por valor (menor a mayor)")
    print("3. Buscar venta por ID")
    print("4. Eliminar venta")
    print("5. Agregar nueva venta")
    print("6. Volver al menú principal")
    print("="*50)


def gestionar_ventas():
    #Función principal que maneja el menú de ventas
    ventas_restaurante = inicializar_datos_ventas()

    while True:
        mostrar_menu_ventas()

        opcion = input("\nSelecciona una opción (1-6): ").strip()

        if opcion == "1":
            #Mostrar todas las ventas
            mostrar_todas_ventas(ventas_restaurante)

        elif opcion == "2":
            #Ordenar por valor
            ordenar_ventas_por_valor(ventas_restaurante)
            mostrar_todas_ventas(ventas_restaurante)

        elif opcion == "3":
            #Buscar por ID
            try:
                id_buscar = int(input("Ingresa el ID de la venta a buscar: "))
                venta = buscar_venta_por_id(ventas_restaurante, id_buscar)

                if venta:
                    print(f"{'VENTA ENCONTRADA'}")
                    print(f"{'='*50}")
                    print(f"ID: {venta.idVenta}")
                    print(f"Cliente: {venta.nombreCliente}")
                    print(f"Mesa: {venta.numeroMesa}")
                    print(f"Plato: {venta.platoPrincipal}")
                    print(f"Valor: ${venta.valorConsumo}")
                    print(f"Método de pago: {venta.metodoPago}")
                    print(f"Estado: {venta.estadoPedido}")
                else:
                    print("No se encontro una venta con ese ID")

            except ValueError:
                print("ID invalido. Debe ser un número entero.")

        elif opcion == "4":
            #Eliminar venta
            try:
                id_eliminar = int(input("Ingresa el ID de la venta a eliminar: "))
                if eliminar_venta(ventas_restaurante, id_eliminar):
                    print("Venta eliminada exitosamente")
                else:
                    print("No se encontró una venta con ese ID")
            except ValueError:
                print("ID inválido. Debe ser un número entero.")

        elif opcion == "5":
            # Agregar nueva venta
            print(f"{'AGREGAR NUEVA VENTA':^50}")
            print(f"{'='*50}")

            nombreCliente = input("Nombre del cliente: ").strip()
            try:
                numeroMesa = int(input("Número de mesa: "))
            except ValueError:
                print("Número de mesa inválido")
                continue

            platoPrincipal = input("Plato principal: ").strip()

            try:
                valorConsumo = float(input("Valor del consumo: "))
            except ValueError:
                print("Valor inválido")
                continue

            print("\nMétodos de pago disponibles:")
            print("1. EFECTIVO")
            print("2. TARJETA")
            print("3. TRANSFERENCIA")

            metodo_opcion = input("Selecciona método de pago (1-3): ").strip()
            if metodo_opcion == "1":
                metodoPago = "EFECTIVO"
            elif metodo_opcion == "2":
                metodoPago = "TARJETA"
            elif metodo_opcion == "3":
                metodoPago = "TRANSFERENCIA"
            else:
                print("Opción inválida")
                continue

            print("\nEstados disponibles:")
            print("1. ENTREGADO")
            print("2. PENDIENTE")

            estado_opcion = input("Selecciona estado del pedido (1-2): ").strip()
            if estado_opcion == "1":
                estadoPedido = "ENTREGADO"
            elif estado_opcion == "2":
                estadoPedido = "PENDIENTE"
            else:
                print("Opción inválida")
                continue

            # Agregar la venta
            nueva_venta = agregar_nueva_venta(
                ventas_restaurante, nombreCliente, numeroMesa, platoPrincipal,
                valorConsumo, metodoPago, estadoPedido
            )
            print(f"✅ Venta agregada exitosamente con ID: {nueva_venta.idVenta}")

        elif opcion == "6":
            # Volver al menú principal
            break

        else:
            print("Opción inválida. Intenta de nuevo.")

        input("\nPresiona Enter para continuar...")