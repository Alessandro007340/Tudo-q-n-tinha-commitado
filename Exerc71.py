def categoria(i):
    if i <= 5:
        c = "Pré-mirim"
    elif i <= 7:
        c = "Mirim"
    elif i <= 11:
        c = "Infantil"
    elif i <= 15:
        c = "Infanto"
    elif i <= 17:
        c = "Juvenil"
    else:
        c = "Adulto"

    return c


print("Algoritmo para analisar idade e classificar categoria")
print()

for x in range(3):
    i = int(input(f"Informe a {x + 1}ª idade: "))
    c = categoria(i)
    print(f"Esse atleta pertence à categoria {c}")