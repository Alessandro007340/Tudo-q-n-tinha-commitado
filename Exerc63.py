print("Algoritmo para calcular 30 primeiros termos")
print()
x = float(input("Informe o valor a ser calculado: "))
soma = 0 
for i in range(30):
    soma += x/(i+1)
print(f"O resultado da soma é de {soma:.2f}")