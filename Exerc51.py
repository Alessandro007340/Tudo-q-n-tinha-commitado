print("Algoritmo para auxiliar na identificação dos requisitos de serviço militar obrigatório para uma pessoa")
print()
s = str(input("Informe o seu sexo(H/M): ")).upper()
i = int(input("Informe a sua idade: "))
x = abs(i-18)
if s == "M":
    print("Mulheres não precisam fazer o alistamento militar obrigatório")
elif s == "H" and i == 18:
    print("Você deve fazer o alistamento militar neste ano")
elif s == "H" and i > 18:
    print(f"Você deve ter feito o alistamento militar há {x} anos")
elif s == "H" and i < 18:
    print(f"Você deverá fazer o alistamento militar daqui a {x} anos")