def calculo(valor, indice):
    raiz = valor ** (1/indice)
    return raiz
print("Algoritmo para calcular a raiz de índice “n” de um número x qualquer")
print()

x = float(input("Informe o valor de x: "))
n = float(input("Informe o valor de n: "))
resposta = calculo(x,n)

print(f"O resultado da sua raiz é de {resposta:.2f}")