print("Algoritmos para verificar quantidade de ímpares e de pares")
l = []
p = 0
im = 0
n = int(input("Informe o primeiro valor: "))
l.append(n)
while n != 0:
    n = int(input("Informe o próximo valor: "))
    l.append(n)
    if n == 0:
        l.remove(n)
for i in l:
    v = i%2
    if v == 0:
        p += 1
    else:
        im += 1
print(f"Você informou {p} números pares e {im} ímpares")