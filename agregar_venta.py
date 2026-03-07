from venta import Venta


def agregar_nueva_venta(ventas_restaurante, nombreCliente, numeroMesa, platoPrincipal, valorConsumo, metodoPago, estadoPedido):
    #Agrega una nueva venta al sistema, Generar nuevo ID (máximo actual + 1)
    nuevo_id = max([venta.idVenta for venta in ventas_restaurante], default=0) + 1

    venta = Venta(nuevo_id, nombreCliente, numeroMesa, platoPrincipal, valorConsumo, metodoPago, estadoPedido)
    ventas_restaurante.append(venta)
    return venta