import math

print("Algoritmo para auxiliar um engenheiro de comunicação a determinar qual a distância máxima que uma antena seria capaz de cobrir")
print()

a = float(input("Informe a altura em metros: "))
h_r = 4.12*math.sqrt(a)

print(f"O horizonte de rádio da antena solicitada em km é de {h_r:.2f}")