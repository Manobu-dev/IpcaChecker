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

    return {
        "ano": ano,
        "mes": mes,
        "periodo": periodo,
        "valor": valor,
    }
