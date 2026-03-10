import csv

## grava o nome do arquivo em uma variável: 
path_arquivo = "dados.csv"


## função para ler o arquivo todo: 
def ler_csv(arquivo_csv: str) -> list[dict]:
    """    
    função que le um arquivo csv e retorna uma lista de dicionario
    """
    lista = [] 
    with open(arquivo_csv, mode="r", encoding="utf-8") as arquivo: 
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            lista.append(linha)
    return lista


## função para ler o arquivo, filtrando somente os produtos entregues, usando a condicao if e a coluna de entrgue como "True"
def filtrar_produtos_entregues(lista: list[dict]) ->list[dict]:
    lista_com_produtos_filtrados = []
    for produto in lista:
        if produto.get("entregue") == "True":
            lista_com_produtos_filtrados.append(produto)
    return lista_com_produtos_filtrados


## Somar o valor dos produtos da base toda (ou dos entregues, dependendo do que passar no print)
def somar_valores_produtos(lista: list[dict]) -> int:
    valor_total = 0
    for produto in lista:
        valor_total += int(produto.get("price"))
    return valor_total


