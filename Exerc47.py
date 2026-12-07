print("Algoritmo para calcular o IMC e classificá-lo")
print()
p = float(input("Informe o seu peso: "))
a = float(input("Informe sua altura: "))
imc = p/a**2
if imc >= 18.5 and imc <= 25:
    print("Você está dentro do IMC considerado normal")
elif imc < 18.5:
    print("Você está abaixo do peso recomendado")
elif imc > 25:
    print("Você está acima do peso recomendado")

