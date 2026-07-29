# src/main.py

import json
from pathlib import Path

import requests


URL = "https://servicodados.ibge.gov.br/api/v3/agregados/1737/periodos/-1/variaveis/63?localidades=N1[all]"
ARQUIVO_ULTIMO_IPCA = Path(__file__).resolve().parent.parent / "data" / "last_ipca.json"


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


def carregar_ultimo_ipca():
    # Se ainda nao existe historico local, a aplicacao entende que e a primeira execucao.
    if not ARQUIVO_ULTIMO_IPCA.exists():
        return None

    try:
        # Le o arquivo JSON salvo anteriormente com o ultimo periodo consultado.
        with ARQUIVO_ULTIMO_IPCA.open(encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except json.JSONDecodeError:
        # Se o arquivo estiver vazio ou invalido, ignora o conteudo e recomeca.
        return None
    except OSError as erro:
        raise Exception(f"Erro ao ler o arquivo {ARQUIVO_ULTIMO_IPCA}.") from erro


def salvar_ultimo_ipca(periodo, valor):
    # Monta o formato que sera persistido no arquivo data/last_ipca.json.
    dados = {
        "periodo": periodo,
        "valor": valor,
    }

    try:
        # Garante que a pasta data exista antes de tentar salvar o arquivo.
        ARQUIVO_ULTIMO_IPCA.parent.mkdir(parents=True, exist_ok=True)
        with ARQUIVO_ULTIMO_IPCA.open("w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=2, ensure_ascii=False)
    except OSError as erro:
        raise Exception(f"Erro ao salvar o arquivo {ARQUIVO_ULTIMO_IPCA}.") from erro

    return dados


def extrair_ipca_mais_recente(dados):
    # Navega pela estrutura retornada pela API ate chegar na serie do IPCA.
    serie_dict = dados[0]["resultados"][0]["series"][0]["serie"]

    # Transforma {"202606": "0.16"} em [("202606", "0.16")] para separar periodo e valor.
    serie_items = list(serie_dict.items())
    periodo = serie_items[0][0]

    # O periodo vem no formato AAAAMM, por isso separamos ano e mes por fatias da string.
    ano = periodo[0:4]
    mes = periodo[4:6]
    valor = serie_items[0][1]
    return ano, mes, valor, periodo


def main():
    # Fluxo principal: busca dados atuais, carrega o ultimo salvo e compara os periodos.
    dados = buscar_ipca()
    ultimo_ipca = carregar_ultimo_ipca()
    ano, mes, valor, periodo = extrair_ipca_mais_recente(dados)

    # Protege contra arquivos JSON validos, mas sem a chave esperada "periodo".
    ultimo_periodo = None
    if isinstance(ultimo_ipca, dict):
        ultimo_periodo = ultimo_ipca.get("periodo")

    # Primeira execucao: salva o IPCA atual como estado inicial.
    if ultimo_ipca is None:
        salvar_ultimo_ipca(periodo, valor)
        print(f"Estado inicial salvo: {ano}/{mes}: {valor}%")
    elif periodo == ultimo_periodo:
        # Se o periodo atual ja foi salvo antes, nao ha novidade para registrar.
        print("O IPCA não mudou desde a última execução.")
    else:
        # Novo periodo encontrado: atualiza o arquivo local com o IPCA mais recente.
        salvar_ultimo_ipca(periodo, valor)
        print(f"Novo IPCA encontrado: {ano}/{mes}: {valor}%")
        


if __name__ == "__main__":
    try:
        # Executa o programa e exibe erros de forma amigavel no terminal.
        main()
    except Exception as erro:
        print(f"Erro: {erro}")
