from os import system
from pwinput import pwinput
from time import sleep

# ! 
# TODO: Guardar os dados em um arquivo para não excluir sempre que desliga (CSV)

# TODO: Sistema de criar uma conta (depois de logado) e ficar salvo
# TODO: Sistema de note, adicionar, remover e o histórico.
# TODO: O tratamento de erro, para lidar com respostas erradas.

todosalunos = [
    {'nome': 'Rafael', 'idade': 12, 'sexo': 'M', 'serie': '3'},
    {'nome': 'Gabriel', 'idade': 14, 'sexo': 'M', 'serie': '4'}
]

# ? Login provisório
# Contas ativas
usuario_correto = 'admin'
senha_correta = '123'

# Funções
def clear():
    system('cls')

def titulo(texto):
    print('=' * 50)
    print(texto.center(50))
    print('=' * 50)


# Login
clear()
titulo('FAÇA SEU LOGIN')
while True:
    usuario = input('Usuário: ').strip()
    senha = pwinput(prompt='Senha: ', mask='*')

    if usuario == usuario_correto and senha == senha_correta:
        break
    

# Menu Principal
while True:
    clear()
    titulo('MENU')
    print("""
    [ 1 ] Adicinar aluno
    [ 2 ] Remover aluno
    [ 3 ] Ver lista de aluno
    [ 4 ] Adicionar notas
    [ 5 ] Remover notas
    [ 6 ] Sair do sistema
    """)

    escolha = (input('Qual sua escolha: ')).strip() # O número define qual esolhar usar.
    
    if escolha == '1': # Cadastro de Alunos
        clear()
        titulo('Cadastro de Alunos')

        aluno = {}

        aluno['nome'] = input('Nome: ').strip()
        aluno['idade'] = int(input('Idade: ')) # ! Se o usuário escrever uma letra o programa desliga
        aluno['sexo'] = input('Sexo [M/F]: ').strip()
        aluno['serie'] = input('Série: ').strip()
        
        todosalunos.append(aluno.copy())
        print(f'O {aluno['nome']} foi cadastrado com sucesso, retornando ao menu.')
        sleep(3)

    elif escolha == '2': # Remover Alunos
        clear()
        titulo('REMOVER ALUNOS')

        # i = ID do aluno
        # a = É os dados do aluno (dicionário)

        # enumerate é usado para separar o índice que a gente como ID do aluno a


        for i, a in enumerate(todosalunos):
            print(f'{i+1} - {a['nome']}')
        escolha = int(input('Qual aluno deseja remover? [0 para sair] '))
        # ! Se o usuário escolher um número que não seja zero e que não está entre os alunos, o programa irá desligar.

        if escolha == 0:
            continue

        else: 
            aluno = todosalunos[escolha-1]
            todosalunos.pop(escolha-1)
            clear()
            print(f'O {aluno['nome']} foi removido com sucesso.')
            sleep(2)

    elif escolha == '3': # Lista de Alunos
        clear()
        titulo('TODOS OS ALUNOS')

        # Função explicada na escolha 2
        
        for i, a in enumerate(todosalunos):

            print(f'{i+1} - {a['nome']}')
        
        escolha = int(input('Deseja mais informação de qual aluno? '))-1
        aluno = todosalunos[escolha]
        clear()
        titulo(aluno["nome"])

        # A gente usa o ['nome'] pois ele esta pegando um campo dentro de um dicionário.

        print(f'''
Nome: {aluno["nome"]}
Idade: {aluno["idade"]}
Sexo: {aluno["sexo"]}
Série: {aluno["serie"]}
''')
        input()
    
    elif escolha == '6': # Finalizar Sistema
        # Ele finaliza o sistema pois esta em um LOOP
        break
    
print('Você saiu do sistema')