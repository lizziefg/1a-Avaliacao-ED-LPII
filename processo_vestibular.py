from estruturas_dados import ListaEncadeada, Candidato, Aplicador
import math
#pip install -r requirements.txt
from faker import Faker

# Gerando dados falsos para testes
falso = Faker('pt_Br')
#print(falso.name())
#print(falso.cpf())

# INSCRIÇÃO
candidatos_inscritos = ListaEncadeada()

# Solicitando dados de inscrição ao usuário
print('='* 30)
print('Bem-vindo ao Vestibular Fatec!')
print('='* 30)
print('Informe seus dados a seguir para fazer sua inscrição:')
inscrever_nome = input('Informe seu nome: ')
inscrever_cpf = input('Informe seu CPF: ')
print('A Fatec oferece dois cursos:')
print('1 - Inteligência Artificial')
print('2 - Gestão ESG')
inscrever_curso = input('Digite o número do curso de sua escolha: ')
while inscrever_curso != '1' and inscrever_curso != '2':
    print('Resposta inválida. Digite "1" ou "2" para escolher seu curso.')
    inscrever_curso = input('Digite o número do curso de sua escolha: ')
if inscrever_curso == '1':
    inscrever_curso = 'Inteligência Artificial'
elif inscrever_curso == '2':
    inscrever_curso = 'Gestão ESG'

# Inscrevendo o usuário 
if inscrever_curso == "Inteligência Artificial" or inscrever_curso == "Gestão ESG":
    inscrito = Candidato(nome=inscrever_nome, cpf=inscrever_cpf, curso=inscrever_curso, lista_candidatos=candidatos_inscritos)
    candidatos_inscritos.adicionar(inscrito)
    print(inscrito.inscrever())

# Efetivando a inscrição
print('='* 30)
print('Efetivação e alteração da inscrição')
print('='* 30)
selecao_chave = input('Digite seu número de inscrição ou CPF: ')
alteracao_candidato = candidatos_inscritos.buscar(selecao_chave)
while alteracao_candidato == None:
    print('Inscrição não encontrada. Informe um número de inscrição ou CPF válidos.')
    selecao_chave = input('Digite seu número de inscrição ou CPF: ')
    alteracao_candidato = candidatos_inscritos.buscar(selecao_chave)
print('Selecione a opção desejada:')
print('1 - Efetivar inscrição')
print('2 - Alterar nome')
print('3 - Alterar CPF')
print('4 -Alterar curso')
print('5 - Ver informações da inscrição')
selecao_opcao = input('Digite o número correspondente à opção desejada: ')
while selecao_opcao != '1' and selecao_opcao != '2' and selecao_opcao != '3' and selecao_opcao != '4' and selecao_opcao != '5':
    print('Opção inválida. Selecione uma opção de 1 a 5.')
    selecao_opcao = input('Digite o número correspondente à opção desejada: ')
if selecao_opcao == '1':
    alteracao_candidato.efetivar_inscricao()
elif selecao_opcao == '2':
    nome_alterado = input('Digite o novo nome: ')
    alteracao_candidato.alterar_nome(nome_alterado)
elif selecao_opcao == '3':
    cpf_alterado = input('Digite o novo CPF: ')
    alteracao_candidato.alterar_cpf(cpf_alterado)
elif selecao_opcao == '4':
    print('Escolha o número do curso desejado: ')
    print('1 - Inteligência Artificial')
    print('2 - Gestão ESG')
    curso_alterado = input('Digite o número: ')
    if curso_alterado == '1':
        curso_alterado = 'Inteligência Artificial'
    elif curso_alterado == '2':
        curso_alterado = 'Gestão ESG'
    alteracao_candidato.alterar_curso(curso_alterado)
elif selecao_opcao == '5':
    alteracao_candidato.get_inscricao()

# APLICAÇÃO
lista_aplicadores = ListaEncadeada()

# Cadastrando aplicadores
print('='* 30)
print('Aplicação da Prova')
print('='* 30)
print('Aplicador, informe seus dados a seguir para fazer seu cadastro:')
cadastrar_nome = input('Informe o seu nome: ')
cadastrar_cargo = input('Informe o seu cargo: ')
aplicador = Aplicador(nome=cadastrar_nome, cargo=cadastrar_cargo)
lista_aplicadores.adicionar(aplicador)
print(aplicador.get_aplicador())

# Selecionando candidatos efetivados
candidatos_efetivados = ListaEncadeada()
candidato_atual = candidatos_inscritos.cabeca
while candidato_atual is not None:
    candidato = candidato_atual.dado
    if candidato.is_efetivada():
        candidatos_efetivados.adicionar(candidato)
    candidato_atual = candidato_atual.proximo

# Informando o número de salas necessárias
numero_salas = math.ceil(candidatos_efetivados.contador_interno/30)
print(f'Para a aplicação das provas serão necessárias {numero_salas} salas.')

# Criando as salas
salas_de_aula = ListaEncadeada()
for i in range(numero_salas):
    salas_de_aula.adicionar(ListaEncadeada(_limite=32))

# Populando as salas com 30 alunos
ponteiro_candidato = candidatos_efetivados.cabeca
ponteiro_sala = salas_de_aula.cabeca
while ponteiro_candidato is not None and ponteiro_sala is not None:
    ponteiro_sala.adicionar(ponteiro_candidato.dado)
    ponteiro_candidato = ponteiro_candidato.proximo
    if ponteiro_sala.dado.contador_interno() == 30:
        ponteiro_sala = ponteiro_sala.proximo

# Exibindo as listas com os nomes dos candidatos por sala
ponteiro_sala = salas_de_aula.cabeca
while ponteiro_sala is not None:
    for i in range(numero_salas):
        print(f'SALA {i}')
    ponteiro_sala.dado.percorrer()

# RESULTADO


