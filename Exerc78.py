from funcoes_areas import *

while True:

    print("CÁLCULO DE ÁREAS")
    print("1 - Esfera")
    print("2 - Cone")
    print("3 - Cubo")
    print("4 - Prisma regular")
    print("5 - Cilindro")
    print("6 - Pirâmide de base quadrada")
    print("7 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        r = float(input("Digite o raio: "))
        print("Área:", esfera(r))

    elif opcao == "2":
        r = float(input("Digite o raio: "))
        h = float(input("Digite a altura: "))
        print("Área:", cone(r, h))

    elif opcao == "3":
        a = float(input("Digite o lado: "))
        print("Área:", cubo(a))

    elif opcao == "4":
        l = float(input("Digite o comprimento: "))
        w = float(input("Digite a largura: "))
        h = float(input("Digite a altura: "))
        print("Área:", prisma_regular(l, w, h))

    elif opcao == "5":
        r = float(input("Digite o raio: "))
        h = float(input("Digite a altura: "))
        print("Área:", cilindro(r, h))

    elif opcao == "6":
        a = float(input("Digite o lado da base: "))
        h = float(input("Digite a altura: "))
        print("Área:", piramide_quadrada(a, h))

    elif opcao == "7":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida!")