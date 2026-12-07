print("Algoritmo para verificar a possibilidade de assistir a um filme")
print()
a = int(input("Informe o ano que você nasceu: "))
i = 2026-a
if i >= 18:
    print("Você tem 18 anos ou mais, pode assistir ao filme")
else: 
    print("Você não tem 18 anos ou mais, não pode assistir ao filme")