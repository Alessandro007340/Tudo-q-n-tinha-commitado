import math
print("Algoritmo para calcular a raiz quadrada de um número caso a entrada seja válida")
print()
try:
    n = float(input("Informe o número: "))
    r = math.sqrt(n)
    print(f"O resultado da operação é {r:.2f}")
except:
    print("Valor inválido")