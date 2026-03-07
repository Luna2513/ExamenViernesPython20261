def mostrar_todas_ventas(ventas_restaurante):
    #Muestra todas las ventas registradas en formato tabular.
    if not ventas_restaurante:
        print("📋 No hay ventas registradas")
        return

    print("\n" + "="*80)
    print("TODAS LAS VENTAS REGISTRADAS")
    print("="*80)
    print(f"{'ID':<3} {'Cliente':<15} {'Mesa':<4} {'Plato':<20} {'Valor':<8} {'Pago':<12} {'Estado':<10}")
    print("-"*80)

    for venta in ventas_restaurante:
        print(f"{venta.idVenta:<3} {venta.nombreCliente[:14]:<15} {venta.numeroMesa:<4} {venta.platoPrincipal[:19]:<20} ${venta.valorConsumo:<7} {venta.metodoPago[:11]:<12} {venta.estadoPedido:<10}")

    print(f"\nTotal de ventas: {len(ventas_restaurante)}")