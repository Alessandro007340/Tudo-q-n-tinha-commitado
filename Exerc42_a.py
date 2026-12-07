print("Algoritmo para calcular valor da conta de luz")
print()
w = float(input("Informe a quantidade de enegia consumida durante o mês: "))
if w <= 150:
    v = w*0.9568
else:
    v = w*1.0674
print(f"O valor a ser pago na conta de luz é de {v:.2f}")