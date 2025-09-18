# Lista Encadeada e seu Nó
class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None

class ListaEncadeada:
    def __init__(self, cabeca = None, _limite = None):
        self.cabeca = cabeca
        self._limite = _limite

    def adicionar(self, dado):
        if self._limite == None or self.contador_interno() < self._limite:
            if self.cabeca == None:
                self.cabeca = No(dado)
            else:
                atual = self.cabeca
                while atual.proximo is not None:
                    atual = atual.proximo
                atual.proximo = No(dado)
    
    def buscar(self,chave):
        atual = self.cabeca
        while atual is not None:
            if str(atual.dado._numero_inscricao) == chave:
                return atual.dado
            atual = atual.proximo
        return None
    
    def remover(self,chave):
        atual = self.cabeca
        anterior = None
        while atual is not None and (atual.dado._numero_inscricao != chave and atual.dado.cpf != chave):
            anterior = atual
            atual = atual.proximo
        if atual is None:
            return None
        elif anterior is None:
            self.cabeca = atual.proximo
            return atual.dado
        else:
            anterior.proximo = atual.proximo
            return atual.dado
    
    def percorrer(self):
        atual = self.cabeca
        while atual is not None:
            print(atual.dado)
            atual = atual.proximo
    
    def contador_interno(self):
        contador = 0
        atual = self.cabeca
        while atual is not None:
            contador += 1
            atual = atual.proximo
        return contador

# Participantes do processo seletivo
class Participante:
    def __init__(self, nome = None):
        self.nome = nome

class Candidato(Participante):
    def __init__(self, nome = None, _numero_inscricao = None, cpf = None, curso = None, lista_candidatos = None, _efetivacao_inscricao = False):
        super().__init__(nome)
        if lista_candidatos is not None:
            self._numero_inscricao = lista_candidatos.contador_interno() + 1
        else:
            self._numero_inscricao = 1
        self.cpf = cpf
        self.curso = curso
        self._efetivacao_inscricao = _efetivacao_inscricao

    def __str__(self):
        return f"Candidato: {self.nome} - Nº de Inscrição: {self._numero_inscricao} - CPF: {self.cpf} - Curso: {self.curso}"
    
    def inscrever(self):
        return f"Inscrição feita com sucesso!\nNúmero da inscrição: {self._numero_inscricao}\nNome: {self.nome}\nCPF: {self.cpf}\nOpção de curso: {self.curso}\nLembre-se de efetivar sua inscrição."
    
    def alterar_nome(self, novo_nome):
        self.nome = novo_nome
        return f"Nome atualizado para: {self.nome}"
    
    def alterar_cpf(self, novo_cpf):
        self.cpf = novo_cpf
        return f"CPF alterado para: {self.cpf}"

    def alterar_curso(self, novo_curso):
        self.curso = novo_curso
        return f"Curso alterado para: {self.curso}"
    
    def get_inscricao(self):
        return f"Número da inscrição: {self._numero_inscricao}\nNome: {self.nome}\nCPF: {self.cpf}\nOpção de curso: {self.curso}\nSituação de inscrição: {self.situacao_inscricao()}"
    
    def efetivar_inscricao(self):
        self._efetivacao_inscricao = True
        return f'Inscrição efetivada com sucesso!'
    
    def get_numero_inscricao(self):
        return self._numero_inscricao
    
    def get_cpf(self):
        return self.cpf
    
    def situacao_inscricao(self):
        if self._efetivacao_inscricao == False:
            return 'Inscrição não efetivada.'
        elif self._efetivacao_inscricao == True:
            return 'Inscrição efetivada.'
    
    def is_efetivada(self):
        return self._efetivacao_inscricao

class Aplicador(Participante):
    def __init__(self, nome, cargo = None):
        super().__init__(nome)
        self.cargo = cargo
    
    def __str__(self):
        return f"Aplicador: {self.nome} - Cargo: {self.cargo}"

    def get_aplicador(self):
        return f"Nome do aplicador: {self.nome}\nCargo: {self.cargo}"