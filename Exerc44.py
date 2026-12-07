print("Algoritmo para verificar se a temperatura da água está adequada")
print()
t = float(input("Informe a temperatura da água: "))
if t >= 65 and t <= 76:
    print("A temperatura está adequada")
elif t < 65:
    print("A água está muito fria")
elif t > 76:
    print("A água está muito quente")