print("Algoritmo para auxiliar o provedor a calcular a conta mensal de um cliente")
print()
i = float(input("Informe a quantidade de GB utilizados: "))
if i > 100:
    d = abs(100-i)
else:
    d = 0
v = 55 + 5*d
print(f"O valor a ser pago por esse cliente é de {v:.2f}")