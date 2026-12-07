print("Algoritmo para verificar possibilidade de formação de triângulo")
print()
l_1 = float(input("Informe o lado 1: "))
l_2 = float(input("Informe o lado 2: "))
l_3 = float(input("Informe o lado 3: "))
if l_1 + l_2 > l_3 and l_2 + l_3 > l_1 and l_3 + l_1 > l_2:
    print("O triângulo pode ser formado")
else: 
    print("o triângulo não pode ser formado")