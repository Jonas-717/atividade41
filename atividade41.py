# Validação de Login com While
# Permita que o usuário tente fazer login até digitar a senha correta ("1234").
# Mostre uma mensagem de erro a cada tentativa incorreta.

senha = int(input("Digite sua senha : "))

while senha != 1234:
    print("ERROR")
    tentativa = int(input("Por favor digite novamente sua senha : "))
    if tentativa == 1234:
        print("Acesso permitido!")
        break
    else:
        print("ERROR")

if senha == 1234:
    print("Acesso permitido!")