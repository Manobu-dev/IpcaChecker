import requests


URL = "https://servicodados.ibge.gov.br/api/v3/agregados/1737/periodos/-1/variaveis/63?localidades=N1[all]"


def buscar_ipca():
    # Consulta a API do IBGE e devolve os dados ja convertidos para estruturas Python.
    try:
        # Faz a requisicao HTTP com limite de tempo para evitar travamento.
        response = requests.get(URL, timeout=10)

        # Gera erro automaticamente se a API responder com status 4xx ou 5xx.
        response.raise_for_status()

        # Converte o corpo da resposta JSON para lista/dicionarios do Python.
        return response.json()
    except requests.exceptions.Timeout as erro:
        raise Exception("Tempo limite excedido ao consultar a API do IBGE.") from erro
    except requests.exceptions.RequestException as erro:
        raise Exception(f"Erro ao consultar a API do IBGE: {erro}") from erro
    except ValueError as erro:
        raise Exception("A API do IBGE retornou uma resposta que não é um JSON válido.") from erro
