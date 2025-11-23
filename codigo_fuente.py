##Diseña un programa que solicite al usuario un numero entero y muestre su tabla de
##multiplicar del 1 al 10.

while True:
    try:
        numero = int(input("\n Ingrese un numero para multiplicar del 1 al 10: \n"))
        if numero < 0:
            print("Ingresar un numero entero positivo")
            continue
        break
    except ValueError:
        print("Entrada no valida, porfavor vuelve a intentar")  

tabla = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for multiplicador in tabla:
    resultado = numero * multiplicador
    print(f"El resultado es: {resultado}")