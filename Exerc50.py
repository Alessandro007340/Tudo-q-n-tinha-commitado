print("Algoritmo para verificar a geração")
print()
a = int(input("Informe o ano em que você nasceu: "))
if a >= 1940 and a <= 1959:
    print("Geração Baby Boomer")
elif a >= 1960 and a <= 1979:
    print("Geração X")
elif a >= 1980 and a <= 1994:
    print("Geração Y")
elif a >= 1995 and a <= 2009:
    print("Geração Z")
elif a >= 2010 and a <= 2024:
    print("Geração Alpha")
elif a > 2025:
    print("Geração Beta")
else: 
    print("Sem classificação")