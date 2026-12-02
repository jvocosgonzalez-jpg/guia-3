
def calcular_precio_final(precio_base, descuento=0):
    iva = precio_base * 0.21
    precio_final = precio_base + iva - descuento
    return round(precio_final)

precio = float(input("Ingrese el precio base:"))
descuento = float(input("Ingrese el descuento:"))

resultado = calcular_precio_final(precio, descuento)

print("Precio final:", resultado)