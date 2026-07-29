<div align="center">

# 📊 Automação de Consulta do IPCA

### Automatizando a consulta do Índice Nacional de Preços ao Consumidor Amplo (IPCA) através da API oficial do IBGE.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![REST API](https://img.shields.io/badge/REST_API-005571?style=for-the-badge)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

</div>

---

# 📖 Sobre o projeto

Este projeto foi desenvolvido com o objetivo de automatizar a consulta do **Índice Nacional de Preços ao Consumidor Amplo (IPCA)** utilizando a **API oficial do IBGE**.

A aplicação realiza a comunicação com a API, interpreta os dados retornados em formato JSON, identifica automaticamente o índice mais recente disponível e salva o último resultado consultado em um arquivo local.

Com isso, o sistema consegue comparar a consulta atual com a última execução e informar quando o IPCA ainda não mudou, evitando processamento desnecessário em futuras evoluções da automação.

Além de atender a uma necessidade prática, o projeto foi utilizado para aprofundar conhecimentos em consumo de APIs REST, organização de código, manipulação de arquivos JSON, tratamento de exceções e desenvolvimento de automações em Python.

---

# ✨ Funcionalidades

- ✅ Consulta automática da API oficial do IBGE
- ✅ Obtenção do índice mais recente do IPCA
- ✅ Processamento de respostas em JSON
- ✅ Tratamento de erros de requisição
- ✅ Extração de ano, mês, período e valor do IPCA
- ✅ Persistência do último IPCA consultado em `data/last_ipca.json`
- ✅ Comparação com a última consulta salva
- ✅ Estrutura organizada para futuras evoluções

---

# 🛠 Tecnologias

| Tecnologia | Utilização |
|------------|------------|
| Python | Desenvolvimento da aplicação |
| Requests | Consumo da API do IBGE |
| JSON | Manipulação e persistência dos dados |
| pathlib | Gerenciamento de caminhos de arquivo |
| Git | Controle de versão |

---

# 🏗 Estrutura do projeto

```text
📦 ipca-api-automation

├── data
│   └── last_ipca.json
│
├── src
│   └── main.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

> A estrutura poderá evoluir conforme novas funcionalidades forem adicionadas.

---

# 🚀 Como executar

Clone o repositório

```bash
git clone https://github.com/Manobu-dev/ipca-api-automation.git
```

Entre na pasta

```bash
cd ipca-api-automation
```

Instale as dependências

```bash
pip install -r requirements.txt
```

Execute a aplicação

```bash
python src/main.py
```

---

# 📸 Demonstração

Exemplo de saída quando existe um novo IPCA:

```text
IPCA - 2026/06: 0.16%
```

Exemplo de saída quando o período consultado já está salvo:

```text
O IPCA não mudou desde a última execução.
```

O último IPCA consultado fica salvo em:

```text
data/last_ipca.json
```

Exemplo:

```json
{
  "periodo": "202606",
  "valor": "0.16"
}
```

---

# 🛣 Roadmap

## ✔ Concluído

- Consulta à API do IBGE
- Processamento do JSON
- Organização inicial do projeto
- Tratamento básico de erros
- Extração do IPCA mais recente
- Salvamento do último IPCA consultado em arquivo JSON
- Comparação entre a consulta atual e a última consulta salva

## 🚧 Em desenvolvimento

- Histórico das consultas
- Melhor tratamento para primeira execução sem arquivo salvo
- Logs da aplicação
- Melhorias na formatação da saída

## 🔮 Futuras melhorias

- Banco de dados
- Execução automática diária
- Dashboard Web
- Docker
- GitHub Actions
- Testes automatizados
- Envio de notificações
- API própria para consulta

---

# 📚 Aprendizados

Durante o desenvolvimento deste projeto foram praticados conceitos importantes como:

- Consumo de APIs REST
- Manipulação de dados em JSON
- Leitura e escrita de arquivos com Python
- Organização de aplicações Python
- Tratamento de exceções
- Separação de responsabilidades
- Comparação entre estado atual e estado salvo
- Boas práticas de versionamento com Git

---

# 👨‍💻 Autor

**Bruno Manobu Kayano**

- GitHub: https://github.com/Manobu-dev
- LinkedIn: https://www.linkedin.com/in/brunomanobukayano

---

## ⭐ Se este projeto foi interessante para você, deixe uma estrela no repositório.
