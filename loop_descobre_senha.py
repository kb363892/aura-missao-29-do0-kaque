senhafixa = "ANALISE123"

senha = (input("Digite a senha"))
while senha != senhafixa:
    print("Senha incorreta, Tente de novo")
    senha = input("Digite a senha: ")
    print("Acesso permitido")