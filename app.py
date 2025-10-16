[]
import json
# Caminho do "banco de dados"
DB_FILE = 'database.json'

# Função para carregar os dados do "banco"
def carregar_dados():
    with open(DB_FILE, 'r') as f:
        return json.load(f)

# Função para salvar os dados no "banco"
def salvar_dados(dados):
    with open(DB_FILE, 'w') as f:
        json.dump(dados, f, indent=4)

# Função para adicionar um novo "registro"
def adicionar_usuario(nome, idade):
    dados = carregar_dados()
    novo_usuario = {
        'id': len(dados) + 1,
        'nome': nome,
        'idade': idade
    }
    dados.append(novo_usuario)
    salvar_dados(dados)
    print(f"Usuário {nome} adicionado com sucesso!")

# Função para listar todos os usuários
def listar_usuarios():
    dados = carregar_dados()
    for usuario in dados:
        print(f"{usuario['id']}: {usuario['nome']} - {usuario['idade']} anos")

# Exemplo de uso
if __name__ == "__main__":
    while True:
        print("\n1 - Adicionar usuário\n2 - Listar usuários\n3 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            nome = input("Nome: ")
            idade = input("Idade: ")
            adicionar_usuario(nome, idade)
        elif opcao == '2':
            listar_usuarios()
        elif opcao == '3':
            break
        else:
            print("Opção inválida.")
