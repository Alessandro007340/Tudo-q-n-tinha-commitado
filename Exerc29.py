import math
print("Algoritmo para calcular a área da superfície de um cone")
print()

r = float(input("Informe o raio da base do cone: "))
s = float(input("Informe a geratriz do cone: "))
area = math.pi*r*s+math.pi*r**2

print(f"A área da superficie do cone é de {area:.2f}")