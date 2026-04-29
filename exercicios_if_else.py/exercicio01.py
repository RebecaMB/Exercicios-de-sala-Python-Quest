numero_da_conta= int(input("Digite o número da sua conta bancária: "))
saldo_da_conta= float(input("Digite o saldo da sua conta: "))
debito_da_conta= float(input("Digite o débito da sua conta: "))
credito_da_conta= float(input("Digite o crédito da sua conta: "))
saldo_atual = saldo_da_conta - debito_da_conta + credito_da_conta
print("Saldo atual da conta: ", saldo_atual)
if saldo_atual >= 0:
    print("Saldo Positivo")
else:
    print("Saldo Negativo")