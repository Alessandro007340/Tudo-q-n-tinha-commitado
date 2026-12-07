print("Algoritmo para calcular valor de plano de operadora")
print()
print("O plano básico custa R$60,00, com 20GB de internet, ligações ilimitadas e 200 SMS. Neste plano, o cliente pode adicionar o envio de SMS ilimitado, o que fará o plano custar R$70,00.")
print("O plano completo custa R$95,00, com 50GB de internet, ligações ilimitadas e SMS ilimitados. Neste plano, o cliente pode optar por adicionar o roaming internacional em todos os países, o que fará o plano custar R$125,00.")
p = input("Você deseja o plano básico ou o completo? (B/C) ").upper()
if p == "B":
    x = input("Você deseja adicionar o envio de SMS ilimitado? (S/N) ").upper()
    if x == "S":
        print("O plano fica por R$ 70,00")
    elif x == "N":
        print("O plano fica por R$ 50,00")
elif p == "C":
    x = input("Você deseja adicionar o roaming internacional em todos os países? (S/N) ").upper()
    if x == "S":
            print("O plano fica por R$ 125,00")
    elif x == "N":
            print("O plano fica por R$ 95,00")