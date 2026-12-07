def inverso(numero):
    inverso = 1/numero
    return inverso
l = []
print("Algoritmo para ")
for i in range (4):
    n = float(input(f"Informe o {i+1}° valor: "))
    n_i = inverso(n)
    l.append(n_i)
print(f"Os inversos dos números informados são respectivamente {l}")