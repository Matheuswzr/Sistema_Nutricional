import csv

def carregar_csv():
    alimentos = []

    with open("alimentos.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)

        next(leitor)

        for linha in leitor:
            alimentos.append(linha)

    return alimentos