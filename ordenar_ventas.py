def ordenar_ventas_por_valor(ventas_restaurante):
    #Ordena las ventas por valorConsumo de menor a mayor.
    ventas_restaurante.sort(key=lambda venta: venta.valorConsumo)
    print("Ventas ordenadas por valor de consumo (menor a mayor)")