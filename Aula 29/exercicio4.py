import csv

with open("Aula 29/produtos.csv", "r") as produtos:

    conteudo = csv.reader(produtos)

    cabecalho = next(conteudo)

    preco_tudo = 0

    for linha in conteudo:
        quant = int(linha[1])
        preco = float(linha[2])
        valor_total = preco * quant
        print(f'{linha[0]} - R$ {valor_total:.2f}')
        preco_tudo += valor_total

    print(f"Total: R$ {preco_tudo:.2f}")