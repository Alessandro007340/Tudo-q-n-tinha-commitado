print("Algoritmo para calcular valor final pagando com cartão ou com dinheiro")
print()

v = float(input("Informe o valor: "))

print("1 = dinheiro")
print("2 = cartão")

m = input("Escolha o método de pagamento (1/2): ")

if m == "1":
    d = 3 / 100
elif m == "2":
    d = 0
else:
    print("Escolha um método de pagamento válido")
    d = 0

v_f = v - v * d

print(f"O valor final da sua compra é de R$ {v_f:.2f}")
