import json
def carregar_alunos():
    try:
        with open("alunos.json", "r") as arquivo:
            return json.load(arquivo)
    except:
        return {}
    
alunos_dicionario = carregar_alunos()
def salvar_alunos():
    with open("alunos.json", "w") as arquivo:
        json.dump(alunos_dicionario, arquivo, indent=4)

class Aluno:
    def __init__(self,cadastrar_nome, cadastrar_idade, cadastrar_nota_matematica, cadastrar_nota_lingua_portuguesa, cadastrar_nota_geografia, cadastrar_nota_fisica, cadastrar_nota_biologia, cadastrar_nota_quimica, cadastrar_nota_ingles, cadastrar_nota_artes, cadastrar_nota_educacao_fisica, cadastrar_nota_historia, cadastrar_nota_filosofia, cadastrar_nota_sociologia):
        self.cadastrar_nome = cadastrar_nome 
        self.cadastrar_idade = cadastrar_idade
        self.cadastrar_nota_matematica = cadastrar_nota_matematica
        self.cadastrar_nota_lingua_portuguesa = cadastrar_nota_lingua_portuguesa   
        self.cadastrar_nota_geografia = cadastrar_nota_geografia
        self.cadastrar_nota_fisica = cadastrar_nota_fisica
        self.cadastrar_nota_biologia = cadastrar_nota_biologia
        self.cadastrar_nota_quimica = cadastrar_nota_quimica
        self.cadastrar_nota_ingles = cadastrar_nota_ingles
        self.cadastrar_nota_artes = cadastrar_nota_artes
        self.cadastrar_nota_educacao_fisica = cadastrar_nota_educacao_fisica
        self.cadastrar_nota_historia = cadastrar_nota_historia
        self.cadastrar_nota_filosofia = cadastrar_nota_filosofia
        self.cadastrar_nota_sociologia = cadastrar_nota_sociologia

        

    def cadastrar_aluno(self):
        if self.cadastrar_nome not in alunos_dicionario:
            alunos_dicionario[self.cadastrar_nome] = {
                'idade' : self.cadastrar_idade,
                'notas' : {
                  'matematica': self.cadastrar_nota_matematica,  
                  'lingua portuguesa': self.cadastrar_nota_lingua_portuguesa,
                  'geografia': self.cadastrar_nota_geografia,
                  'fisica': self.cadastrar_nota_fisica,
                  'biologia': self.cadastrar_nota_biologia,
                  'quimica': self.cadastrar_nota_quimica,
                  'ingles': self.cadastrar_nota_ingles,
                  'artes': self.cadastrar_nota_artes,
                  'educacao fisica': self.cadastrar_nota_educacao_fisica,
                  'historia': self.cadastrar_nota_historia,
                  'filosofia': self.cadastrar_nota_filosofia,
                  'sociologia': self.cadastrar_nota_sociologia
                        }
                    }
            salvar_alunos()
    def ver_alunos():
        print("\n--=--=-- ALUNOS CADASTRADOS --=--=--\n")
        for nome in alunos_dicionario:
            print("\n-> ",nome)
    def ver_notas():
        print("\n--=--=-- NOTAS DOS ALUNOS --=--=--\n")
        nome = input("Nome do aluno: ").strip()
        nome_formatado = nome.lower()
        if nome_formatado in alunos_dicionario:
            for materia, nota in alunos_dicionario[nome_formatado]['notas'].items():
                print(materia, "-", nota)

        else:
            print("Aluno não encontrado")
    def ver_infos():
        print("\n--=--=-- INFORMAÇÕES ALUNOS --=--=--")
        nome = input("Nome do aluno: ").strip()
        nome_formatado = nome.lower()
        if nome_formatado in alunos_dicionario:
            dados = alunos_dicionario[nome_formatado]
            print("Idade: ", dados['idade'])
            for materia, notas in alunos_dicionario[nome_formatado]['notas'].items():
                print(materia, " - ", notas)
        else:
            print("Aluno não encontrado")
    def remover_aluno():
        aluno = input("Nome do aluno que será removido do painel: ").strip()
        aluno_formatado = aluno.lower()
        if aluno_formatado in alunos_dicionario:
            del alunos_dicionario[aluno_formatado]
            salvar_alunos()
            return (f" O aluno {aluno} foi removido do painel")
            
        return (f"O aluno {aluno} não foi encontrado")
    def alterar_notas():
        print("Area de alteração de notas, coloque o nome COMPLETO do aluno para que as alterações sejam feitas\n")
        print("Matérias: \n- Matemática\n- Lingua Portuguesa\n- Geografia\n- Fisica\n- Biologia\n- Quimica\n- Ingles\n- Artes\n- Educacao Fisica\n- Historia\n- Filosofia\n- Sociologia")
        nome_aluno = input("Nome do aluno: ").strip()
        nome_aluno_formatado = nome_aluno.lower()
        materia = input("Nome da matéria: ").strip()
        materia_formatada = materia.lower()
        nova_nota = float(input("Nova nota: "))
        if nome_aluno_formatado in alunos_dicionario:
            if materia_formatada in alunos_dicionario[nome_aluno_formatado]['notas']:
                alunos_dicionario[nome_aluno_formatado]['notas'][materia_formatada] = nova_nota
                salvar_alunos()
                return (f'''Alterações feitas:
    Aluno: {nome_aluno}
    Materia: {materia}
    Nova nota: {nova_nota}''')
        return "Nome ou matéria não encontrada"
        

