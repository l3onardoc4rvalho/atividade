print("sistema de login")
senha_correta = "admin123"
tentativas = 0
bloqueado = False

while tentativas < 3 and not bloqueado:
    senha = input("Digite a sua senha: ")

    if senha == senha_correta:
        print("Acesso liberado!")
        break
    else:
        print("Senha incoreta!")
        tentativas = tentativas + 1