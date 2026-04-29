valor = float(input("Digite o valor da compra online: "))
desconto= int(input("Digite o percentual de desconto: "))
valor_da_compra_sem_desconto = valor
valor_do_desconto = (desconto / 100 ) * 100
valor_final_da_compra = valor_da_compra_sem_desconto - valor_do_desconto
print("Valor da compra sem desconto: ", valor_da_compra_sem_desconto)
print("Valor do desconto: ", valor_do_desconto)
print("Valor final da compra com o desconto aplicado: ", valor_final_da_compra)
