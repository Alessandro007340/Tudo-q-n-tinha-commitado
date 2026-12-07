print("Algoritmo para verificar a possibilidade de assistir a um filme")
print()
a = int(input("Informe o ano que você nasceu: "))
i = 2026-a
if i >= 16:
    print("Você tem 16 anos ou mais, pode votar")
else: 
    print("Você não tem 16 anos ou mais, não pode votar")