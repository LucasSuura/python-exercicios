# Exercício 03 - login
print("====== SISTEMA DE LOGIN ======")

usuario_correto = "admin"
senha_correta = "123456"
tentativas = 3

while tentativas > 0:
    usuario = (input("Digite o usuario: "))
    senha = (input("Digite o senha: "))

    if usuario == usuario_correto and senha == senha_correta:
        print("Login realizado com sucesso!")
        print("Bem-vindo ao sistema.")
        break
    else:
        tentativas -= 1
        print("Usuário ou senha incorretos.")
        if tentativas > 0:
            print(f"Tentativas restantes: {tentativas}")

if tentativas == 0:
    print("Acesso bloqueado.")