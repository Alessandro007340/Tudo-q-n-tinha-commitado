print("Algoritmo para calcular o dobro de um número caso a entrada seja válida")
print()
try:
    n = float(input("Informe um número: "))
    r = 2*n
    print(f"O dobro do número informado é {r:.2f}")
except:
    print("Valor inválido")