print("Algoritmo para verificar maior número")
print()
n = 0
m = 0
while n >= 0:
    n = int(input("Informe o valor a ser analisado: "))
    if n > m:
        m = n
print(f"O maior número entre os informados foi {m}")        