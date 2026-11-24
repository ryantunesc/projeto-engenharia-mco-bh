# Projeto de Engenharia de Dados — MCO Belo Horizonte (Março/2022)

Pipeline completo de Engenharia de Dados desenvolvido sobre a base do **Mapa de Controle Operacional (MCO)** do transporte coletivo de Belo Horizonte (606.866 registros).

## Arquitetura do Projeto
* **Camada Bronze (`src/01_ingestao_bronze.py`):** Ingestão e preservação do CSV original (`mco-03-2022.csv`).
* **Camada Prata (`src/02_tratamento_silver.py`):** Limpeza de dados, conversão de timestamps, tratamento de nulos e cálculo de passageiros via leitura de catraca.
* **Camada Ouro (`src/03_carga_mysql.py` & `sql/01_create_schema.sql`):** Modelagem dimensional (*Star Schema*) e carga automatizada em lotes no MySQL.
* **EDA & Power BI (`docs/prompts_e_banca.md`):** Estatísticas descritivas, medidas DAX e estruturação do dashboard executivo.

## Como Executar
1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Crie o banco de dados no MySQL executando o script `sql/01_create_schema.sql`.
3. Coloque o arquivo `mco-03-2022_tratado.csv` na raiz do projeto e execute em ordem:
   ```bash
   python src/01_ingestao_bronze.py
   python src/02_tratamento_silver.py
   python src/03_carga_mysql.py
   ```

## Documentação & Visualizações
     * [Análise Exploratória Completa (DOCX)](docs/Analise_MCO_grafico_geografico_corrigido.docx)

# Projeto de Engenharia de Dados — MCO Belo Horizonte (Março/2022)

Pipeline completo desenvolvido para processamento de 606.866 registros do transporte coletivo de BH, estruturado nas camadas Medallion (Bronze, Prata, Ouro) com arquitetura Star Schema e dashboard executivo.

## Estrutura do Projeto
- `src/`: Scripts de ingestão, tratamento e carga em banco de dados SQLite/SQL.
- `sql/`: Scripts de definição de esquema e tabelas.
- `docs/`: Relatório de Análise Exploratória (EDA) e Dashboard Executivo.

