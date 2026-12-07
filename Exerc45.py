print("Algoritmo para analisar idade e classificar categoria")
print()
i = int(input("Informe a sua idade: "))
if i <= 5:
    print("Sua categoria é pré-mirim")
elif i >= 6 and i <=7:
    print("Sua categoria é mirim")
elif i >= 8 and i <=11:
    print("Sua categoria é infantil")
elif i >= 12 and i <=15:
    print("Sua categoria é infanto")
elif i >= 16 and i <=17:
    print("Sua categoria é juvenil")
elif i >= 18:
    print("Sua categoria é adulto")