from service import consultar_status_ipca


def main():
    # Coordena a execucao e exibe a mensagem final para o usuario.
    resultado = consultar_status_ipca()
    ipca = resultado["ipca"]

    if resultado["status"] == "inicial":
        print(f"Estado inicial salvo: {ipca['ano']}/{ipca['mes']}: {ipca['valor']}%")
    elif resultado["status"] == "sem_alteracao":
        print("O IPCA não mudou desde a última execução.")
    else:
        print(f"Novo IPCA encontrado: {ipca['ano']}/{ipca['mes']}: {ipca['valor']}%")


if __name__ == "__main__":
    try:
        # Executa o programa e exibe erros de forma amigavel no terminal.
        main()
    except Exception as erro:
        print(f"Erro: {erro}")
