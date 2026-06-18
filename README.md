# Rick and Morty Pipeline

Pipeline de dados ponta a ponta que consome a [Rick and Morty API](https://rickandmortyapi.com/), transforma os dados e persiste em formato Parquet, seguindo boas práticas de Engenharia de Dados.

---

## Arquitetura do Pipeline

```
[Rick and Morty API] → [Ingestão com paginação] → [Raw JSON] → [Transformação] → [Parquet]
```

**Etapas:**
- **Ingestão:** consumo de todos os 826 personagens via paginação automática
- **Armazenamento bruto:** persistência do JSON original antes de qualquer transformação
- **Transformação:** limpeza, seleção de colunas e extração de campo aninhado (`origin`)
- **Persistência:** gravação em Parquet para consumo analítico eficiente

---

## Tecnologias

- Python 3.10+
- Pandas
- Requests
- python-dotenv
- Parquet (via PyArrow)

---

## Estrutura do Projeto

```
rick-and-morty-pipeline/
├── data/
│   ├── rick_and_morty_raw.json          # Dados brutos da API
│   └── processed/
│       └── rick_and_morty_characters.parquet  # Dados transformados
├── logs/
│   └── rick_and_morty_pipeline.log      # Log de execução
├── pipeline.py                          # Script principal
├── requirements.txt
└── .env                                 # Variáveis de ambiente (não versionado)
```

---

## Boas Práticas Implementadas

- Funções separadas por responsabilidade (`fetch_data`, `clean_data`, `save_data`)
- Type hints e docstrings em todas as funções
- Logging estruturado com registro em arquivo
- Variáveis de ambiente via `.env` (sem credenciais hardcoded)
- Tratamento de erros com `try/except` em todas as etapas
- Criação automática de diretórios com `os.makedirs(..., exist_ok=True)`

---

## Como Executar

1. Clone o repositório:
```bash
git clone https://github.com/rafaoquintao/rick-and-morty-pipeline.git
cd rick-and-morty-pipeline
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Crie o arquivo `.env` na raiz do projeto:
```
API_URL=https://rickandmortyapi.com/api/character
```

4. Execute o pipeline:
```bash
python pipeline.py
```

---

## Output

O pipeline gera dois arquivos:
- `data/rick_and_morty_raw.json` — dados brutos da API (826 registros)
- `data/processed/rick_and_morty_characters.parquet` — dados limpos com colunas: `id`, `name`, `status`, `species`, `gender`, `origin`
