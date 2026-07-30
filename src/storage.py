import json
from pathlib import Path


ARQUIVO_ULTIMO_IPCA = Path(__file__).resolve().parent.parent / "data" / "last_ipca.json"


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
