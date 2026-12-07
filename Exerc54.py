print("Algoritmo para definir plano de internet")

print()

print("O plano de 300 Mbps custa R$95,00, utilizando roteador próprio.")
print("Caso o cliente queira alugar um roteador, o plano custará R$105,00.")

print("O plano de 600 Mbps custa R$150,00, sem fidelidade.")
print("Caso o cliente queira contratar fidelidade, o plano custará R$120,00.")

p = input("Você deseja o plano de 300 Mbps ou 600 Mbps? (300/600) ")

if p == "300":

    x = input("Você deseja alugar um roteador? (S/N) ").upper()

    if x == "S":

        print("O plano fica por R$ 105,00")

    elif x == "N":

        print("O plano fica por R$ 95,00")

elif p == "600":

    x = input("Você deseja contratar fidelidade? (S/N) ").upper()

    if x == "S":

        print("O plano fica por R$ 120,00")

    elif x == "N":

        print("O plano fica por R$ 150,00")