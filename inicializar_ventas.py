from venta import Venta


def inicializar_datos_ventas():
    #Crea y retorna una lista con 10 ventas de ejemplo.
    ventas_ejemplo = [
        {"idVenta": 1, "nombreCliente": "María García", "numeroMesa": 5, "platoPrincipal": "Pasta Carbonara", "valorConsumo": 25000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
        {"idVenta": 2, "nombreCliente": "Carlos López", "numeroMesa": 3, "platoPrincipal": "Hamburguesa", "valorConsumo": 18000, "metodoPago": "TARJETA", "estadoPedido": "PENDIENTE"},
        {"idVenta": 3, "nombreCliente": "Ana Rodríguez", "numeroMesa": 7, "platoPrincipal": "Sushi", "valorConsumo": 35000, "metodoPago": "TRANSFERENCIA", "estadoPedido": "ENTREGADO"},
        {"idVenta": 4, "nombreCliente": "Pedro Martínez", "numeroMesa": 2, "platoPrincipal": "Pizza", "valorConsumo": 22000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
        {"idVenta": 5, "nombreCliente": "Laura Sánchez", "numeroMesa": 8, "platoPrincipal": "Ensalada César", "valorConsumo": 15000, "metodoPago": "TARJETA", "estadoPedido": "PENDIENTE"},
        {"idVenta": 6, "nombreCliente": "Diego Torres", "numeroMesa": 4, "platoPrincipal": "Pollo con Papas", "valorConsumo": 20000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
        {"idVenta": 7, "nombreCliente": "Sofia Ramírez", "numeroMesa": 6, "platoPrincipal": "Sopa de Tomate", "valorConsumo": 12000, "metodoPago": "TRANSFERENCIA", "estadoPedido": "ENTREGADO"},
        {"idVenta": 8, "nombreCliente": "Javier Morales", "numeroMesa": 1, "platoPrincipal": "Filete de Res", "valorConsumo": 40000, "metodoPago": "TARJETA", "estadoPedido": "PENDIENTE"},
        {"idVenta": 9, "nombreCliente": "Carmen Díaz", "numeroMesa": 9, "platoPrincipal": "Pescado al Horno", "valorConsumo": 32000, "metodoPago": "EFECTIVO", "estadoPedido": "ENTREGADO"},
        {"idVenta": 10, "nombreCliente": "Roberto Silva", "numeroMesa": 10, "platoPrincipal": "Lasagna", "valorConsumo": 28000, "metodoPago": "TRANSFERENCIA", "estadoPedido": "ENTREGADO"}
    ]

    ventas = [Venta(**venta_data) for venta_data in ventas_ejemplo]

    return ventas