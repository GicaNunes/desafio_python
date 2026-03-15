usuario_correto = "GiselleNS"
senha_correta = "527418Gic@*"

tentativas = 0
max_tentativas = 3

while tentativas < max_tentativas:
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("Acesso permitido!")
        break
    else:
        tentativas += 1
        print(f"Acesso negado! Tentativa {tentativas}/{max_tentativas}")

if tentativas == max_tentativas:
    print("Usuário bloqueado por excesso de tentativas.")
