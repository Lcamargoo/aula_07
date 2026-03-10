def comeco_codigo():
    print("----------------- Começando o código ----------------- ")

def fim_codigo():
    print("-------------- Finalizando o código --------------- ")


# comeco_codigo()
# fim_codigo()

valor1 = 5.2
valor2 = 2.4
valor4 = 9.6
valor5 = 7.8


def soma(valor1: float, valor2: float) -> float:
    """
    Uma simples função para somar dois valores definidos a cima
    """
    resultado = valor1 + valor2
    return resultado 

def media_valores(valor2: float, valor5: float) -> float:
    """
    Uma simples função para fazer a média de dois valores definidos a cima
    """
    resultado_media = (valor2 + valor5) / 2
    return resultado_media

# print(soma(valor1,valor2))
print(soma(valor4, valor5))

    