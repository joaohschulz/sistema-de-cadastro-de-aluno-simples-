from classes import Aluno
import funcoes
import os


    
while True:
    funcoes.menu()
    opcao = input("\n-> Escolha uma das opções acima: ")
    match opcao:
        case "1":
            funcoes.clear()
            funcoes.menu_gerenciamento_de_alunos()
            escolha = input("Escolha uma das opções acima: ")
            match escolha:
                case "1":
                    funcoes.clear()
                    funcoes.cadastro()
                case "2":
                    funcoes.clear()
                    Aluno.ver_alunos()
                case "3":
                    funcoes.clear()
                    Aluno.ver_infos()
                case "4":
                    funcoes.clear()
                    print(Aluno.remover_aluno())
                case "0":
                    funcoes.clear()
                    print("Voltando...")
                case default:
                    funcoes.clear()
                    print("Essa opção não é válida")
                    
        case "2":
            funcoes.clear()
            funcoes.menu_gerenciamento_de_notas()
            escolha = input("Escolha uma das opções acima: ")
            match escolha:
                case "1":
                    funcoes.clear()
                    Aluno.ver_notas()
                case "2":
                    funcoes.clear()
                    print(Aluno.alterar_notas())
                case "0":
                    funcoes.clear()
                    print("Voltando...")
                case default:
                    funcoes.clear()
                    print("Essa opção não é válida")
                    
        case "3":
            funcoes.encerramento()
            break
        case default:
            funcoes.clear()
            print("Essa opção não é válida")


              
                    
   
