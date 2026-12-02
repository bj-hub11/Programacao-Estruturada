import csv

with open("Aula 29/alunos.csv", "r") as alunos:

    conteudo = csv.reader(alunos)

    cabecalho = next(conteudo)

    alunos_ads = 0
    for linha in conteudo:
        if linha[1] == "ADS": 
            print(linha[0], linha[1])
            alunos_ads += 1

    print(f"Alunos de ADS: {alunos_ads} ")