import math
print("Algoritmo para converter resistência em graus celsius")
print()

r = float(input("Informe a resistência apresentada pelo termístor: "))
t = (1 / ((1 / 298.15) + (1 / 3950) * math.log10(r / 10000))) - 273.15

print(f"A temperatura em gruas celsius é de {t:.2f}")