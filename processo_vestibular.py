from estruturas_dados import ListaEncadeada, Candidato, Aplicador
import math

# INSCRIÇÃO - Inscrição dos Vestibulandos
candidatos_inscritos = ListaEncadeada()

print('='* 30)
print('Bem-vindo ao Vestibular Fatec!')
print('='* 30)

# Solicitando dados de inscrição ao usuário
continuar_inscricao = 's'
while continuar_inscricao.lower() == 's':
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
    
    print('-' * 30)
    continuar_inscricao = input('Deseja inscrever outro candidato? (s/n): ')

# Efetivando a inscrição
print('='* 30)
print('Efetivação e alteração da inscrição')
print('='* 30)

continuar_efetivacao = 's'
while continuar_efetivacao.lower() == 's':
    selecao_chave = input('Digite seu número de inscrição: ')
    alteracao_candidato = candidatos_inscritos.buscar(selecao_chave)
    while alteracao_candidato == None:
        print('Inscrição não encontrada. Informe um número de inscrição válido.')
        selecao_chave = input('Digite seu número de inscrição: ')
        alteracao_candidato = candidatos_inscritos.buscar(selecao_chave)
    print('Selecione a opção desejada:')
    print('1 - Efetivar inscrição')
    print('2 - Alterar nome')
    print('3 - Alterar CPF')
    print('4 - Alterar curso')
    print('5 - Ver informações da inscrição')
    selecao_opcao = input('Digite o número correspondente à opção desejada: ')
    while selecao_opcao != '1' and selecao_opcao != '2' and selecao_opcao != '3' and selecao_opcao != '4' and selecao_opcao != '5':
        print('Opção inválida. Selecione uma opção de 1 a 5.')
        selecao_opcao = input('Digite o número correspondente à opção desejada: ')
    if selecao_opcao == '1':
        alteracao_candidato.efetivar_inscricao()
        print(f'Inscrição {selecao_chave} efetivada com sucesso!')
    elif selecao_opcao == '2':
        nome_alterado = input('Digite o novo nome: ')
        alteracao_candidato.alterar_nome(nome_alterado)
        print(f'Nome alterado para {nome_alterado}')
    elif selecao_opcao == '3':
        cpf_alterado = input('Digite o novo CPF: ')
        alteracao_candidato.alterar_cpf(cpf_alterado)
        print(f'CPF alterado para {cpf_alterado}')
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
        print(f'Curso alterado para {curso_alterado}')
    elif selecao_opcao == '5':
        print(alteracao_candidato.get_inscricao())

    print('-' * 30)
    continuar_efetivacao = input('Deseja efetivar ou alterar outro candidato? (s/n): ')

# APLICAÇÃO - O Vestibular
lista_aplicadores = ListaEncadeada()

print('='* 30)
print('Aplicação da Prova')
print('='* 30)

# Cadastrando aplicadores
continuar_cadastro = 's'
while continuar_cadastro == 's':
    print('Aplicador, informe seus dados a seguir para fazer seu cadastro:')
    cadastrar_nome = input('Informe o seu nome: ')
    cadastrar_cargo = input('Informe o seu cargo: ')
    aplicador = Aplicador(nome=cadastrar_nome, cargo=cadastrar_cargo)
    lista_aplicadores.adicionar(aplicador)
    print('-' * 30)
    print(aplicador.get_aplicador())
    print('-' * 30)
    continuar_cadastro = input('Cadastrar outro aplicador? (s/n): ')

# Selecionando candidatos efetivados
candidatos_efetivados = ListaEncadeada()
candidato_atual = candidatos_inscritos.cabeca
while candidato_atual is not None:
    candidato = candidato_atual.dado
    if candidato.is_efetivada():
        candidatos_efetivados.adicionar(candidato)
    candidato_atual = candidato_atual.proximo

# Informando o número de salas necessárias
numero_salas = math.ceil(candidatos_efetivados.contador_interno()/30)
print('-' * 30)
print(f'Para a aplicação das provas serão necessárias {numero_salas} salas.')
print('-' * 30)

# Criando as salas
salas_de_aula = ListaEncadeada()
for i in range(numero_salas):
    salas_de_aula.adicionar(ListaEncadeada(_limite=32))

# Populando as salas com 30 alunos
ponteiro_candidato = candidatos_efetivados.cabeca
ponteiro_sala = salas_de_aula.cabeca
while ponteiro_candidato is not None and ponteiro_sala is not None:
    ponteiro_sala.dado.adicionar(ponteiro_candidato.dado)
    ponteiro_candidato = ponteiro_candidato.proximo
    if ponteiro_sala.dado.contador_interno() == 30:
        ponteiro_sala = ponteiro_sala.proximo

# Exibindo as listas com os nomes dos candidatos por sala
ponteiro_sala = salas_de_aula.cabeca
contador = 1
while ponteiro_sala is not None:
    print (f'SALA {contador}')
    ponteiro_sala.dado.percorrer()
    print('-' * 30)
    ponteiro_sala = ponteiro_sala.proximo
    contador += 1

# Adicionando os aplicadores nas salas
# Adicinando 1º aplicador
ponteiro_sala = salas_de_aula.cabeca
ponteiro_aplicador = lista_aplicadores.cabeca
while ponteiro_sala is not None and ponteiro_aplicador is not None:
    ponteiro_sala.dado.adicionar(ponteiro_aplicador.dado)
    ponteiro_sala = ponteiro_sala.proximo
    ponteiro_aplicador = ponteiro_aplicador.proximo
# Adicionando 2º aplicador
ponteiro_sala = salas_de_aula.cabeca
while ponteiro_sala is not None and ponteiro_aplicador is not None:
    ponteiro_sala.dado.adicionar(ponteiro_aplicador.dado)
    ponteiro_sala = ponteiro_sala.proximo
    ponteiro_aplicador = ponteiro_aplicador.proximo

print('Salas de aulas com respectivos aplicadores')
ponteiro_sala = salas_de_aula.cabeca
contador = 1
while ponteiro_sala is not None:
   print (f'SALA {contador}')
   ponteiro_sala.dado.percorrer()
   print('-' * 30)
   ponteiro_sala = ponteiro_sala.proximo
   contador += 1

# Apresentando as relações de candidatos por vaga
print('='* 30)
print('Relação candidatos/vaga')
print('='* 30)

# Todos inscritos em IA
candidatos_inscritos_IA = ListaEncadeada()
ponteiro_candidato = candidatos_inscritos.cabeca
while ponteiro_candidato is not None:
    if ponteiro_candidato.dado.curso == 'Inteligência Artificial':
        candidatos_inscritos_IA.adicionar(ponteiro_candidato.dado)
    ponteiro_candidato = ponteiro_candidato.proximo
print(f'Candidatos inscritos em Inteligência Artificial: {candidatos_inscritos_IA.contador_interno()/35}')

# Todos inscritos em ESG
candidatos_inscritos_ESG = ListaEncadeada()
ponteiro_candidato = candidatos_inscritos.cabeca
while ponteiro_candidato is not None:
    if ponteiro_candidato.dado.curso == 'Gestão ESG':
        candidatos_inscritos_ESG.adicionar(ponteiro_candidato.dado)
    ponteiro_candidato = ponteiro_candidato.proximo
print(f'Candidatos inscritos em Gestão ESG: {candidatos_inscritos_ESG.contador_interno()/35}')

# Todos efetivados em IA
candidatos_efetivados_IA = ListaEncadeada()
ponteiro_candidato = candidatos_inscritos_IA.cabeca
while ponteiro_candidato is not None:
    if ponteiro_candidato.dado._efetivacao_inscricao == True:
        candidatos_efetivados_IA.adicionar(ponteiro_candidato.dado)
    ponteiro_candidato = ponteiro_candidato.proximo
print(f'Candidatos com inscrição efetivada em Inteligência Artificial: {candidatos_efetivados_IA.contador_interno()/35}')

# Todos efetivados em ESG
candidatos_efetivados_ESG = ListaEncadeada()
ponteiro_candidato = candidatos_inscritos_ESG.cabeca
while ponteiro_candidato is not None:
    if ponteiro_candidato.dado._efetivacao_inscricao == True:
        candidatos_efetivados_ESG.adicionar(ponteiro_candidato.dado)
    ponteiro_candidato = ponteiro_candidato.proximo
print(f'Candidatos com inscrição efetivada em Gestão ESG: {candidatos_efetivados_ESG.contador_interno()/35}')

# RESULTADO - Parabéns novo aluno Fatec!
# Apurar resultado
print('='* 30)
print('Apuração dos resultados')
print('='* 30)

turma_IA_aprovados = ListaEncadeada(_limite = 35)
turma_ESG_aprovados = ListaEncadeada(_limite = 35)

print('Informe se o candidato foi aprovado:')
print('Digite "s" se sim.')
print('Digite "n" se não.')
print('Candidatos do curso Inteligência Artificial:')

ponteiro_candidato = candidatos_efetivados_IA.cabeca
while ponteiro_candidato is not None:
    print(ponteiro_candidato.dado)
    aprovacao = input('Candidato aprovado? ')
    if aprovacao == 's':
        turma_IA_aprovados.adicionar(ponteiro_candidato.dado)
    ponteiro_candidato = ponteiro_candidato.proximo

print('Candidatos do curso Gestão ESG:')

ponteiro_candidato = candidatos_efetivados_ESG.cabeca
while ponteiro_candidato is not None:
    print(ponteiro_candidato.dado)
    aprovacao = input('Candidato aprovado? ')
    if aprovacao == 's':
        turma_ESG_aprovados.adicionar(ponteiro_candidato.dado)
    ponteiro_candidato = ponteiro_candidato.proximo

# Lista de aprovados
print('='* 30)
print('Parabéns futuro aluno Fatec!')
print('='* 30)

print('Aprovados em Inteligência Artificial:')
turma_IA_aprovados.percorrer()

print('-' * 30)

print('Aprovados em Gestão ESG:')
turma_ESG_aprovados.percorrer()

print('-' * 30)