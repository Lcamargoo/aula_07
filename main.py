from etl import ler_csv, filtrar_produtos_entregues, somar_valores_produtos

path_arquivo = "dados.csv"

lista_de_produtos = ler_csv(path_arquivo)
produtos_entregues = filtrar_produtos_entregues(lista_de_produtos)
valor_produtos_entregues = somar_valores_produtos(lista_de_produtos)
print(lista_de_produtos)     
print(produtos_entregues)
print(valor_produtos_entregues)