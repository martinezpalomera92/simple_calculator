#Calculadora-Sencilla

numero1= int(input("Ingrese el primer numero: "))
numero2= int(input("Ingrese el segundo numero: "))

resultado = numero1 + numero2

print(f"El resultado de la suma es: {resultado}")

#definicion de la funcion
def suma(a, b):
    return a + b
def resta(a, b):
    return a - b
def multiplicacion(a, b):
    return a * b
def division(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: División por cero no permitida"
    
def modulo(a, b):
    if b != 0:
        return a % b
    else:
        return "Error: División por cero no permitida"
    
def sumar_tres_numeros(a, b, c):
    return a + b + c

#Bucle Menu
while True:
    print("\nMenu de Operaciones:")
    print("1. Sumar dos números")
    print("2. Restar dos números")
    print("3. Multiplicar dos números")
    print("4. Dividir dos números")
    print("5. Módulo de dos números")
    print("6. Combinar operaciones")
    print("7. Sumar tres números")
    print("8. Salir")

    eleccion = input("Seleccione una opción (1-8): ")
    if eleccion == '8':
        print("Gracias por calcular, Adiós!...")
        break

    if eleccion in ('1', '2', '3', '4', '5'):
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))

        if eleccion == '1':
            print(f"Resultado: {suma(num1, num2)}")
        elif eleccion == '2':
            print(f"Resultado: {resta(num1, num2)}")
        elif eleccion == '3':
            print(f"Resultado: {multiplicacion(num1, num2)}")
        elif eleccion == '4':
            print(f"Resultado: {division(num1, num2)}")
        elif eleccion == '5':
            print(f"Resultado: {modulo(num1, num2)}")
    
    elif eleccion == '6':
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        num3 = int(input("Ingrese el tercer número: "))
        print(f"Resultado de la combinación: {suma(num1, num2) + multiplicacion(num2, num3)}")  

    elif eleccion == '7':
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        num3 = int(input("Ingrese el tercer número: "))
        print(f"Resultado de la suma de tres números: {sumar_tres_numeros(num1, num2, num3)}")
    
    else:
        print("Opción no válida, por favor intente de nuevo.")