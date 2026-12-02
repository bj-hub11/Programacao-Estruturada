import csv

with open("Aula 29/alunosnota.csv", "r") as alunos:

    conteudo = csv.reader(alunos)

    cabecalho = next(conteudo)

    with open("Aula 29/relatorio.csv", "w", newline="") as relatorio:
        dados = [
            ['nome','disciplina','nota','situacao']
        ]

        for linha in conteudo:
            nota = float(linha[2])
            if nota >= 7.0:
                dados.append([linha[0],linha[1],linha[2],"aprovado"])
            else:
                dados.append([linha[0],linha[1],linha[2],"reprovado"])

        escritor = csv.writer(relatorio)
        escritor.writerows(dados)