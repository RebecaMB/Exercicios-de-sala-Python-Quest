quantidade_comprada = int(input("Digite o número de maçãs compradas:")) 
if quantidade_comprada < 12:
    preco = 1.30
    valor_total = quantidade_comprada * preco 
elif quantidade_comprada >=12:
    preco = 1.00
    valor_total = quantidade_comprada * preco
valor_total = quantidade_comprada * preco
print("Valor total: ", valor_total)