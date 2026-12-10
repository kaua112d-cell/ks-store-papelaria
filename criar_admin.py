
from autenticacao.usuarios import criar_administrador

nome = input("Nome do administrador: ")
email = input("E-mail administrativo: ")
senha = input("Crie uma senha: ")

try:
    criar_administrador(nome, email, senha)
    print("\nAdministrador cadastrado com sucesso!")

except ValueError as erro:
    print(f"\nErro: {erro}")
