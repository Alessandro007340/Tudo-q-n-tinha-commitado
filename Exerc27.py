print("Algoritmo para calcular de km para milhas")
print()

km = float(input("Informe a distância em km: "))
m_t = km/1.609344
m_n = km/1.852

print(f"A distância em milhas terrestres é de {m_t:.5f} e em milhas nauticas é de {m_n:.5f}")