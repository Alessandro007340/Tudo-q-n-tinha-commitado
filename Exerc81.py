print("Algorimo para calcular a dvisão de um número pelo outro e análisar erros")
print()
try:
    n_1 = float(input("Informe o primeiro valor: "))
    n_2 = float(input("Informe o segundo valor: "))
    r = n_1/n_2
    print(f"O resultado da operação é {r:.2f}")
except ZeroDivisionError as e:
    print("Você informou zero como o divisor")
except Exception as e:
    print("Você informou um valor inválido")