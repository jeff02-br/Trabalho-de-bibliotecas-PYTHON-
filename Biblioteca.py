
# ============================================================
# ARA0066 – Paradigmas de Linguagens de Programação em Python
# Trabalho Avaliativo: Sistema de Biblioteca (POO)
# Professor: Fausto Feitosa
# Aluno: Jefferson Gabriel Dos Santos Silva
# Matrícula: 202503291853
# Versão do Python: 3.9+
# ============================================================


#================================
#1. Criando a Classe Publicação:#
#=================================
class Publicacao:
    def __init__(self, titulo: str, autor: str, ano_publicacao: int):

        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao

    def exibir_info(self):
        return f"Título: {self.titulo} Autor: {self.autor} Ano Publicação: {self.ano_publicacao}"
    
#===============================
#2. Subclasses obrigatórias:#
#===============================

class Livro(Publicacao):
    def __init__(self, titulo, autor, ano_publicacao, ISBN):
        super().__init__(titulo, autor, ano_publicacao)
        self.ISBN = ISBN
    def exibir_info(self):
        return super().exibir_info() + f", ISBN: {self.ISBN}"
    
#==============================
#3. Subclasse Opcional:#
#==============================

class Quadrinho(Publicacao):
    def __init__(self, titulo, autor, ano_publicacao, personagem_principal: str, edicao: int):
        super().__init__(titulo, autor, ano_publicacao)
        self.personagem_principal = personagem_principal
        self.edicao = edicao
    
    def exibir_info(self):
        return super().exibir_info() + f" Personagem principal: {self.personagem_principal} edicão {self.edicao}"

#======================================
#4. Classe Biblioteca (agregação):# 
#======================================

class Biblioteca:
    def __init__(self, nome: str):
        self.nome = nome #nome da biblioteca
        self.publicacoes = [] #Lista para armazenar publicações
 
#adicionar publicação
    def adicionar_publicacao(self, pub: Publicacao):
        self.publicacoes.append(pub)

#remover publicação
    def remover_publicacao_por_titulo(self, titulo: str):
        titulo = titulo.strip()
        self.publicacoes = [pub for pub in self.publicacoes if pub.titulo.strip() != titulo]


#listar todas as publicações e chamar exibir_info() para cada uma.
    def listar_publicacoes(self):
        print(f"\n publicações da Biblioteca {self.nome}:\n")
        if not self.publicacoes: #caso esteja vazia
            print("nenhuma publicação registrada.\n")
            return
        for pub in self.publicacoes:
            print(f"[Polimorfismo] chamado exibir_info() de {type(pub).__name__}") #Chama o exibir_info() de cada publicação
            print("->" + pub.exibir_info())
            print("-" * 60)

#busca e lista todas as publicaçoes
    def buscar_por_autor(self, autor: str):
        publicacoes_autor = [pub for pub in self.publicacoes if pub.autor == autor]
        if not publicacoes_autor:
            print(f"nenhuma publicaçao encontrada pelo autor {autor}.")
        else:
            print(f"\n publicações de {autor}.\n")
            for pub in publicacoes_autor:
                print(f"[Polimorfismo] Chamado exibir_info() de {type(pub).__name__}")
                print("->" + pub.exibir_info())
                print("-" * 60)

#=================================
#5. testes#
#=================================  
# Criando as publicações (6 Livros e 4 Quadrinhos)


livro1 = Livro("Dom Casmurro", "Machado de Assis", 1899, "123-A")
livro2 = Livro("1984", "George Orwell", 1949, "456-B")
livro3 = Livro("A Revolução dos Bichos", "George Orwell", 1945, "789-C")
livro4 = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1954, "101-D")
livro5 = Livro("Moby Dick", "Herman Melville", 1851, "202-E")
livro6 = Livro("O Primo Basílio", "José de Alencar", 1862, "303-F")

quadrinho1 = Quadrinho("Spider-Man: No More", "Stan Lee", 1966, "Spider-Man", 1)
quadrinho2 = Quadrinho("Batman: The Killing Joke", "Alan Moore", 1988, "Batman", 2)
quadrinho3 = Quadrinho("X-Men: Days of Future Past", "Chris Claremont", 1981, "Wolverine", 14)
quadrinho4 = Quadrinho("Superman: Red Son", "Mark Millar", 2003, "Superman", 3)

# Agora, você pode adicionar essas instâncias a sua biblioteca

# Criando a biblioteca
biblioteca = Biblioteca("Biblioteca Central")

# Adicionando as publicações à biblioteca
biblioteca.adicionar_publicacao(livro1)
biblioteca.adicionar_publicacao(livro2)
biblioteca.adicionar_publicacao(livro3)
biblioteca.adicionar_publicacao(livro4)
biblioteca.adicionar_publicacao(livro5)
biblioteca.adicionar_publicacao(livro6)
biblioteca.adicionar_publicacao(quadrinho1)
biblioteca.adicionar_publicacao(quadrinho2)
biblioteca.adicionar_publicacao(quadrinho3)
biblioteca.adicionar_publicacao(quadrinho4)

# Listando as publicações
biblioteca.listar_publicacoes()

biblioteca.remover_publicacao_por_titulo("Dom Casmurro")
print("\n após remoção do título 'Dom Casmurro'\n")
biblioteca.listar_publicacoes()