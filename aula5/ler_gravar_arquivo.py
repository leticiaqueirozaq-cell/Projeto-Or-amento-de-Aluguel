
# a linha abaixo lê o arquivo .txt
with open('leitura.txt', 'r') as arquivo:
    dados = arquivo.read()

    print(dados)