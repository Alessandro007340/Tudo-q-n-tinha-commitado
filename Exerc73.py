import math
def temperatura(cafeteira, ambiente, tempo):
    temp_cafe = (cafeteira-ambiente)*math.e**(-0.08*tempo) + ambiente
    return temp_cafe
print("Algoritmo para calcular a temperatura do café")
print()

a = float(input("Informe a temperatura ambiente: "))
c = float(input("Informe a temperatura do café ao sair da cafeteira: "))
t = float(input("Informe o tempo que o café ficou para na xícara desde que foi servido: "))
t_f = temperatura(c,a,t)
print(f"A temperatura do café é de {t_f:.2f}")