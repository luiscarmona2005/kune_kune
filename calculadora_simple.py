num1 = float(input("ingrese el primer numero: "))
num2 = float(input("ingrese el segundo numero:"))


print("operaciones displonibles: +, -, *, /")
operacion = input("elige una operacion: ")



if operacion == "+":
    resultado = num1 + num2
    print(f"resultado: {num1} + {num2} = {resultado}")
elif operacion == "-":
    resultado = num1 - num2
    print(f"resultado: {num1} - {num2} = {resultado}")
elif operacion == "*":
    resultado = num1 * num2
    print(f"resultado: {num1} * {num2} = {resultado}")
elif operacion == "/":
    resultado = num1 / num2
    print(f"resultado: {num1} / {num2} = {resultado}")

if num2 != 0:
    resultado = num1 / num2
    print(f"resultado: {num1} / {num2} = {resultado}")
else: 
    print("Error: no se puede dividir entre cero.")        