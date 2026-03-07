def eliminar_venta(ventas_restaurante, idVenta):
    #Elimina una venta por su ID.
    for i, venta in enumerate(ventas_restaurante):
        if venta.idVenta == idVenta:
            ventas_restaurante.pop(i)
            return True
    return False