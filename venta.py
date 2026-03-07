class Venta:

    def __init__(self, idVenta, nombreCliente, numeroMesa, platoPrincipal, valorConsumo, metodoPago, estadoPedido):
        #Inicializa una nueva venta.
        self.idVenta = idVenta
        self.nombreCliente = nombreCliente
        self.numeroMesa = numeroMesa
        self.platoPrincipal = platoPrincipal
        self.valorConsumo = valorConsumo
        self.metodoPago = metodoPago
        self.estadoPedido = estadoPedido

    def __repr__(self):
        #Representación legible de la venta
        return f"Venta(id={self.idVenta}, cliente='{self.nombreCliente}', mesa={self.numeroMesa}, valor=${self.valorConsumo})"

    def to_dict(self):
        #Convierte la venta a un diccionario
        return {
            "idVenta": self.idVenta,
            "nombreCliente": self.nombreCliente,
            "numeroMesa": self.numeroMesa,
            "platoPrincipal": self.platoPrincipal,
            "valorConsumo": self.valorConsumo,
            "metodoPago": self.metodoPago,
            "estadoPedido": self.estadoPedido
        }