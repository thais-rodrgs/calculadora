# Calculadora Simples 

numero1 = int(float(input("Digite um número: ")))
numero2 = int(float(input("Digite outro valor: ")))
operação = input("Digite a operação desejada: + , - , * , / ")

if operação == "+": 
    print("O resultado da soma é: ", numero1 + numero2)
elif operação == "-":
    print("O resultado da subtração é: ", numero1 - numero2)
elif operação == "*":
    print("O resultado da multiplicação é: ", numero1 * numero2)
elif operação == "/": 
    print("O resultado da divisão é: ", numero1 / numero2)
else: 
    print ("Operação inválida!")                              

