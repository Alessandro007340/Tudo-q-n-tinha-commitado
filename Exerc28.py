print("Algoritmo para calcular idades em dias")
print()
print("Informe a sua idade em anos, meses e dias")
a = int(input("Anos: "))
m = int(input("Meses: "))
d = int(input("Dias: "))

total = a*365 + m*30 + d

print(f"A sua idade expressa em dias é de {total} dias")