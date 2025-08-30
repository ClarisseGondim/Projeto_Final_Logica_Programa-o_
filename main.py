import funcoes

def menu():
    print("\n===== SISTEMA ACADÊMICO =====")
    print("1. Cadastrar aluno")
    print("2. Cadastrar disciplinas")
    print("3. Matricular aluno em disciplinas")
    print("4. Lançar nota para aluno em disciplinas")
    print("5. Listar todos os alunos")
    print("6. Listar todas as disciplinas")
    print("7. Listar alunos de uma disciplinas")
    print("8. Exibir boletim de um aluno")
    print("9. Calcular média geral do aluno")
    print("10. Mostrar status de aprovação (todas as disciplinas ≥ 6.0)")
    print("11. Alterar nome de aluno")
    print("12. Alterar nome de disciplinas")
    print("13. Excluir aluno")
    print("14. Excluir disciplinas")
    print("0. Sair")

def main():
    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == "1":
            matricula = input("Digite sua Matricula")
            nome = input("Digite seu nome")
            funcoes.cadastrar_aluno(matricula, nome)
        elif opcao == "2":
            codigo = input("Digite o codigo da disciplina")
            disciplina = input("Digite o nome da disciplina")
            funcoes.cadastrar_disciplina(codigo, disciplina)
        elif opcao == "3":
            # Implementar funcao de matrícula
            pass
        elif opcao == "4":
            # Implementar função de lançamento de nota
            pass
        elif opcao == "5":
            funcoes.listar_todos_alunos()
        elif opcao == "6":
            funcoes.listar_todas_disciplinas()
        elif opcao == "7":
            # Implementar função listar alunos em disciplina
            pass
        elif opcao == "8":
            # Implementar função exibir boletim
            pass
        elif opcao == "9":
            matricula = input("Matrícula do aluno: ").strip()
            media = calcular_media_geral(alunos, matricula)
            if media is not None:
                print(f"Média geral de {matricula}: {media:.2f}")
        elif opcao == "10":
            matricula = input("Matrícula do aluno: ").strip()
            status = aprovado_em_todas(alunos, matricula)
            if status is not None:
                print("APROVADO" if status else "REPROVADO")
        elif opcao == "11":
            # Implementar alteração de nome do aluno
            pass
        elif opcao == "12":
            # Implementar alteração de nome de disciplina
            pass
        elif opcao == "13":
            # Implementar exclusão de aluno
            pass
        elif opcao == "14":
            # Implementar exclusão de disciplina
            pass
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida! Tente novamente.")
main()