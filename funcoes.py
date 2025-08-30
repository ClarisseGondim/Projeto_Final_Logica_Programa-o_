# Importação do Arquivo de Alunos/Disciplinas
import lista_alunos


def cadastrar_aluno(matricula, nome):
    if matricula in lista_alunos.alunos:
        return print("aluno ja foi cadastro")
    else:
       alunos = lista_alunos.alunos
       alunos[matricula] = {"nome":nome, "disciplinas":{}}
       return print("aluno Cadastro com sucesso\n",alunos[matricula])

def cadastrar_disciplina(codigo, nome):

    disciplina=lista_alunos.disciplinas
    disciplina[codigo] ={"nome": nome, "alunos": {}}
    return print("\ndisciplina cadastrada com sucesso\n",disciplina[codigo])



def listar_todos_alunos():
    return print("todos alunos cadastrado na lista",lista_alunos.alunos)

def listar_todas_disciplinas():
    return print("todas as disciplinas cadastrada na lista",lista_alunos.disciplinas)


