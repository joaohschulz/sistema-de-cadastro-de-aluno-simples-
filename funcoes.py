from classes import Aluno
import os
def menu():
    print("-===-===-===-===- PAINEL DE ALUNOS -===-===-===-===-\n")
    print("1 - Gerenciamento de alunos")
    print("2 - Geraciamento de notas")
    print("3 - Fechar o programa")
    print("-===-===-===-===-===-===-===-===-===-===-===-===-===-")

def menu_gerenciamento_de_alunos():
    print("-===-===-===-===- GERENCIAMENTO DE ALUNOS -===-===-===-===-")
    print("1 - Cadastrar aluno")
    print("2 - Ver alunos cadastrados")
    print("3 - Ver todas as informações dos alunos")
    print("4 - Remover aluno")
    print("0 - Voltar")

def menu_gerenciamento_de_notas():
    print("-===-===-===-===- GERENCIAMENTO DE NOTAS -===-===-===-===-")
    print("1 - Ver notas")
    print("2 - Alterar notas")
    print("0 - Voltar")

def cadastro():
    cadastrar_nome = input("Nome COMPLETO do aluno: ").strip().lower()
    cadastrar_idade = int(input("Idade do aluno: "))
    cadastrar_nota_matematica = float(input("Nota de matematica do aluno: "))
    cadastrar_nota_lingua_portuguesa = float(input("Nota de Lingua Portuguesa: "))
    cadastrar_nota_geografia = float(input("Nota de geografia: "))
    cadastrar_nota_fisica = float(input("Nota de física: "))
    cadastrar_nota_biologia = float(input("Nota de biologia: "))
    cadastrar_nota_quimica = float(input("Nota de quimica: "))
    cadastrar_nota_ingles = float(input("Nota de ingles: "))
    cadastrar_nota_artes = float(input("Nota de Artes: "))
    cadastrar_nota_educacao_fisica = float(input("Nota de Educacao Fisica: "))
    cadastrar_nota_historia = float(input("Nota de Historia: "))
    cadastrar_nota_filosofia = float(input("Nota de filosofia: "))
    cadastrar_nota_sociologia = float(input("Nota de Sociologia: "))
    aluno = Aluno(cadastrar_nome, cadastrar_idade, cadastrar_nota_matematica, cadastrar_nota_lingua_portuguesa, cadastrar_nota_geografia, cadastrar_nota_fisica, cadastrar_nota_biologia, cadastrar_nota_quimica, cadastrar_nota_ingles, cadastrar_nota_artes, cadastrar_nota_educacao_fisica, cadastrar_nota_historia, cadastrar_nota_filosofia, cadastrar_nota_sociologia)
    aluno.cadastrar_aluno()
    
def erro_opcao_invalida():
    return "ERRO! Opção inválida."

def encerramento():
    print("Encerrando o programa.......")

def clear():
    os.system("cls")
