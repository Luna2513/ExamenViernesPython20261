def buscar_venta_por_id(ventas_restaurante, idVenta):
    #Busca una venta por su ID.
    for venta in ventas_restaurante:
        if venta.idVenta == idVenta:
            return venta
    return None