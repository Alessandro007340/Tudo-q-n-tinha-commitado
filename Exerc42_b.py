print("Algoritmo para calcular valor da conta de água")
print()
w = float(input("Informe a quantidade de água consumida durante o mês: "))
if w <= 12000:
    v = w*0.0052
else:
    v = w*0.0073
print(f"O valor a ser pago na conta de água é de {v:.2f}")