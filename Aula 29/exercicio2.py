import csv

with open("Aula 29/alunos.csv", "r") as alunos:

    conteudo = csv.reader(alunos)

    cabecalho = next(conteudo)

    for linha in conteudo: 
        print(linha[0], linha[1])