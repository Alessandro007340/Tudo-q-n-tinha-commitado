print("Algoritmo para analisar 15 números")
print()
positivos = 0
negativos = 0
zeros = 0

for i in range(15):
    numero = int(input("Digite um número inteiro: "))

    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1
    else:
        zeros += 1

print(f"Quantidade de positivos: {positivos}")
print(f"Quantidade de negativos: {negativos}")
print(f"Quantidade de zeros: {zeros}")