from api import buscar_ipca
from parser import extrair_ipca_mais_recente
from storage import carregar_ultimo_ipca, salvar_ultimo_ipca


def consultar_status_ipca():
    # Orquestra a regra de negocio: buscar, interpretar, comparar e salvar quando necessario.
    dados = buscar_ipca()
    ipca_atual = extrair_ipca_mais_recente(dados)
    ultimo_ipca = carregar_ultimo_ipca()

    ultimo_periodo = None
    if isinstance(ultimo_ipca, dict):
        ultimo_periodo = ultimo_ipca.get("periodo")

    if ultimo_ipca is None:
        salvar_ultimo_ipca(ipca_atual["periodo"], ipca_atual["valor"])
        return {
            "status": "inicial",
            "ipca": ipca_atual,
        }

    if ipca_atual["periodo"] == ultimo_periodo:
        return {
            "status": "sem_alteracao",
            "ipca": ipca_atual,
        }

    salvar_ultimo_ipca(ipca_atual["periodo"], ipca_atual["valor"])
    return {
        "status": "novo",
        "ipca": ipca_atual,
    }
