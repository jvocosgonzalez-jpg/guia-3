def suma_cuadrados(n):
    suma = 0
    for i in range(1, n + 1):
        suma = suma + i**2
    return suma
numero = int(input("Ingrese un número: "))
resultado = suma_cuadrados(numero)
print("La suma de los cuadrados es:", resultado)