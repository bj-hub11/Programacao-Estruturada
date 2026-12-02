import csv

with open("Aula 29/alunos.csv", "r") as alunos:
    conteudo = csv.reader(alunos)

    for linha in conteudo:
        print(linha)