print("Algoritmo para verificar acertos")
print()
q_t = int(input("Informe a quantidade total de questões da prova: "))
q_a = int(input("Infrome a quantidade de acertos: "))

m = q_a/q_t*100

if m >= 80:
    print("Parabéns!")
elif m >= 70:
    print("Você foi bem, mas estude mais.")
elif m >= 50:
    print("Você precisa estudar mais!")
else:
    print("Você precisa estudar BEM mais!")