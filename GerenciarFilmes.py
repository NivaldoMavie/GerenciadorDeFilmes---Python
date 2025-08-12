class Diretor:
    def __init__(self, nome, nacionalidade):
        # inicializa os atributos do diretor
        self.nome = nome
        self.nacionalidade = nacionalidade


class Filme:
    def __init__(self, titulo, ano, genero, diretor):
        # inicializa os atributos do filme, incluindo o objeto diretor
        self.titulo = titulo
        self.ano = ano
        self.genero = genero
        self.diretor = diretor

    def __str__(self):
        # metodo que retorna uma string formatada para representar o filme
        return f"{self.titulo} ({self.ano}) - Genero: {self.genero}, Diretor: {self.diretor.nome} ({self.diretor.nacionalidade})"


class Catalogo:
    def __init__(self):
        # lista que armazenara os filmes cadastrados
        self.filmes = []

    def cadastrar_filme(self):
        # cadastra um novo filme pedindo dados ao usuario
        print("Cadastro de novo filme")
        titulo = input("Titulo: ")
        ano = input("Ano: ")
        genero = input("Genero: ")

        nome_diretor = input("Nome do diretor: ")
        nacionalidade_diretor = input("Nacionalidade do diretor: ")

        # cria o diretor e o filme, e adiciona o filme na lista
        diretor = Diretor(nome_diretor, nacionalidade_diretor)
        filme = Filme(titulo, ano, genero, diretor)
        self.filmes.append(filme)
        print("Filme cadastrado com sucesso!")

    def listar_filmes(self):
        # mostra todos os filmes cadastrados ou mensagem se lista vazia
        if not self.filmes:
            print("Nenhum filme cadastrado.")
        else:
            for i, filme in enumerate(self.filmes, start=1):
                print(f"{i}. {filme}")

    def atualizar_filme(self):
        # atualiza um filme escolhido pelo usuario
        self.listar_filmes()
        if not self.filmes:
            return
        try:
            indice = int(input("Digite o numero do filme para atualizar: ")) - 1
            if 0 <= indice < len(self.filmes):
                # permite atualizar os campos, mantendo valor atual se input vazio
                print("Digite as novas informacoes (ou pressione Enter para manter)")
                titulo = input(f"Titulo ({self.filmes[indice].titulo}): ") or self.filmes[indice].titulo
                ano = input(f"Ano ({self.filmes[indice].ano}): ") or self.filmes[indice].ano
                genero = input(f"Genero ({self.filmes[indice].genero}): ") or self.filmes[indice].genero
                nome_diretor = input(f"Nome do diretor ({self.filmes[indice].diretor.nome}): ") or self.filmes[indice].diretor.nome
                nacionalidade_diretor = input(f"Nacionalidade do diretor ({self.filmes[indice].diretor.nacionalidade}): ") or self.filmes[indice].diretor.nacionalidade

                # atualiza os atributos do filme e do diretor
                self.filmes[indice].titulo = titulo
                self.filmes[indice].ano = ano
                self.filmes[indice].genero = genero
                self.filmes[indice].diretor.nome = nome_diretor
                self.filmes[indice].diretor.nacionalidade = nacionalidade_diretor

                print("Filme atualizado com sucesso!")
            else:
                print("Indice invalido.")
        except ValueError:
            print("Entrada invalida.")

    def remover_filme(self):
        # remove um filme escolhido pelo usuario
        self.listar_filmes()
        if not self.filmes:
            return
        try:
            indice = int(input("Digite o numero do filme para remover: ")) - 1
            if 0 <= indice < len(self.filmes):
                removido = self.filmes.pop(indice)
                print(f"Filme '{removido.titulo}' removido com sucesso!")
            else:
                print("Indice invalido.")
        except ValueError:
            print("Entrada invalida.")


# programa principal
if __name__ == "__main__":
    catalogo = Catalogo()
    while True:
        print("\n=== MENU ===")
        print("1. Cadastrar filme")
        print("2. Listar filmes")
        print("3. Atualizar filme")
        print("4. Remover filme")
        print("5. Sair")
        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            catalogo.cadastrar_filme()
        elif opcao == "2":
            catalogo.listar_filmes()
        elif opcao == "3":
            catalogo.atualizar_filme()
        elif opcao == "4":
            catalogo.remover_filme()
        elif opcao == "5":
            print("Saindo...")
            break
        else:
            print("Opcao invalida.")
