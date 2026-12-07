def converter(celsius):
        f = (9*celsius+160)/5
        return f
print("Algoritmo para calcular dois valores em graus celsius paa fahrenheit")
print()
v_1 = float(input("Informe a primeiro temperatura: "))
v_2 = float(input("Informe a segundo temperatura: "))
f_1 = converter(v_1)
f_2 = converter(v_2)
print(f"A primeira temperatura em fahrenheit é de {f_1:.2f}F° e a segunda é de {f_2:.2f}F°")