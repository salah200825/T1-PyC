#Crea un módulo que calcule la suma, resta y producto de 2 números. Importa dicho módulo en otro programa que utilice alguno de los métodos de dicho módulo.



# modulo_operaciones.py

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def producto(a, b):
    return a * b

def division(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: no se puede dividir entre 0"




import modulo_operaciones


num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))


print("Producto:", modulo_operaciones.producto(num1, num2))