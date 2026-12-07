from eh_par import eh_par
 
#apresentação
print("Bem-vindo ao programa para verificar a paridade de 2 números")

 
#entrada de dados
numero1 = int(input("Informe o 1º número: "))
numero2 = int(input("Informe o 2º número: "))
 
#processamento e saída de dados
if eh_par(numero1) and eh_par(numero2):
    print("Ambos são pares")
 
if not eh_par(numero1) and not eh_par(numero2):
    print("Ambos são ímpares")
 
if eh_par(numero1) != eh_par(numero2):
    print("Um é par e o outro é ímpar")
 
