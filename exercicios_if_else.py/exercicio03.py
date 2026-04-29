nota1= float(input("Digite o valor da primeira nota: "))
nota2= float(input("Digite o valor da segunda nota: "))
media = nota1+nota2 /2
if media >=70:
    print("Aprovado")
elif media <40:
    print("Reprovado")
else:
    print("Final")
if media >=90:
    print("Conceito A")
elif media >=70:
    print("Conceito B")
elif media >=40:
    print("Conceito C")
else:
    print("Conceito D")