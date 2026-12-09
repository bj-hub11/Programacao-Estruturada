import pathlib
import os

dados_bruto = pathlib.Path("dados/bruto")
dados_processado = pathlib.Path("dados/processados")

dados_bruto.mkdir(parents=True, exist_ok=True)
dados_processado.mkdir(parents=True, exist_ok=True)

print(os.getcwd())

arquivos = os.listdir(dados_bruto)
for arquivo in arquivos:
    print(arquivo)

