print("Algoritmo para calcular o fatorial de um número")
print()
numero = int(input("Digite um número inteiro: "))

if numero < 0:
    print("Números negativos não possuem fatorial.")
else:
    fatorial = 1
    contador = 1

    while contador <= numero:
        fatorial = fatorial * contador
        contador = contador + 1

    print("O fatorial de", numero, "é", fatorial)