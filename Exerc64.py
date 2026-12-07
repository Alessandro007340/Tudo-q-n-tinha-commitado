print("Algoritmo para calcular a soma de valores até o úsuario informar 0")
print()
soma = 0
i = int(input("Informe o primeiro valor: "))
soma += i
while i != 0:
    i = int(input("Informe o próximo valor a ser adicionado a soma: "))
    soma += i
print(f"O resultado dessa soma é {soma:.2f}")