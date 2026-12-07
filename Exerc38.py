print("Algoritmo para verificar desconto")
print()
i = int(input("Informe sua idade: "))
v = float(input("Informe o valor da sua compra: "))
if i >= 45:
    d = 45
elif i < 45:
    d = i
v_f = v - (v * d/100)
print(f"o valor final da sua compra é de {v_f:.2f}")