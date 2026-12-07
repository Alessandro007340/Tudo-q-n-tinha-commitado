import math as m
print("Calculadora")
print()
n_1 = float(input("Informe o primeiro número: "))
n_2 = float(input("Informe o segundo número: "))
o = str(input("Informe a operação: "))
if o == "+": 
    v = n_1 + n_2
    print(f"O resultado é : {v:.2f}")
elif o == "-": 
    v = n_1 - n_2
    print(f"O resultado é : {v:.2f}")
elif o == "*": 
    v = n_1 * n_2
    print(f"O resultado é : {v:.2f}")
elif o == "/": 
    v = n_1 / n_2
    print(f"O resultado é : {v:.2f}")
elif o == "**": 
    v = n_1 ** n_2
    print(f"O resultado é : {v:.2f}")
elif o == "\/":
    v = n_2 ** (1/n_1)
    print(f"O resultado é : {v:.2f}")