def dobro(n):
    v_f = 2*n-1
    return v_f
print("Algoritmo para calcular o dobro menos um de dois números")
print()
n_1 = int(input("Informe o primeiro número: "))
n_2 = int(input("Informe o segundo número: "))
v_1 = dobro(n_1)
v_2 = dobro(n_2)
print(f"O dobro menos 1 do primeiro valor é {v_1} e do segundo é {v_2}")