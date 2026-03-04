

Senha = input("Digite a Senha: ")
caracteres = "!@#$%¨&*()_+"
 
tem_maiuscula = False
tem_minuscula = False
tem_numero = False
tem_especial = False
 
if len(Senha) >=8:
 
    for caracteres in Senha:
 
        if caracteres.isupper():
            tem_maiuscula = True
        elif caracteres.islower():
            tem_minuscula = True
        elif caracteres.isdigit():
            tem_numero = True
        elif caracteres in caracteres:
            tem_especial = True
 
    if tem_maiuscula and tem_minuscula and tem_numero and tem_especial:
        print("Senha válida e fortin")
    else:
        print("Senha Inválida, ela não é fortin")
else:
    print("Senha Inválida, pelo menos tem que ter 8 caracteres")
