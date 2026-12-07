print("Algoritmo para verificar diferença entre números")
print()
v_1 = int(input("Informe o primeiro valor: "))
v_2 = int(input("Informe o segundo valor: "))
d = abs(v_1-v_2)
if d <= 10:
    print("Os valores são muito próximos")
else:
    print("Ok")