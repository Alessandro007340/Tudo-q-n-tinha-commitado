from funcoes_ano import eh_bissexto
 
#definição da função
def numero_de_dias(mes, ano):
    if mes in (1, 3, 5, 7, 8, 10, 12):
        dias = 31
 
    if mes in (4, 6, 9, 11):
        dias = 30
 
    if mes == 2:
        if eh_bissexto(ano):
            dias = 29
        else:
            dias = 28
 
    return dias
 
#apresentação
print("Bem-vindo ao programa para informar a quantidade de dias de um mês")
print()
 
#entrada de dados
ano = int(input("Informe o ano: "))
mes = int(input("Informe o mês (1 a 12): "))
 
#processamento e saída de dados
print(f"O mês {mes} de {ano} possui {numero_de_dias(mes, ano)} dias")
print()