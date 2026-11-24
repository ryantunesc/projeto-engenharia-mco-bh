# Documentação de Prompts com IA & Roteiro para Apresentação (Banca)

## 1. Registro dos Prompts Utilizados no Desenvolvimento
1. **Estruturação da Arquitetura Medallion (Bronze, Prata, Ouro):**
   > *"Estruture um pipeline de Engenharia de Dados em Python utilizando arquitetura Medallion para processar 606.866 registros do Mapa de Controle Operacional (MCO) de Belo Horizonte (março/2022), separando ingestão bruta, limpeza de datas/catracas e carga em MySQL."*
2. **Modelagem Dimensional (Star Schema):**
   > *"Crie um modelo estrela (DER) e o script DDL em MySQL contendo tabelas dimensão para linhas e veículos e uma tabela fato de viagens com índices otimizados para conexão com Power BI."*
3. **Validação de Regras de Negócio e Qualidade de Dados:**
   > *"Gere regras de tratamento em Pandas para calcular passageiros transportados a partir de `catraca_chegada - catraca_saida`, tratando valores negativos e datas inconsistentes."*

---

## 2. Roteiro do Dashboard no Power BI (Etapa 5)
* **Conexão:** Obter Dados -> Banco de Dados MySQL (`localhost` / `db_mco_bh`) -> Importar `fato_viagens`, `dim_linha` e `dim_veiculo`.
* **Medidas DAX Principais:**
  * `Total Viagens = COUNT(fato_viagens[id_fato])`
  * `Total Passageiros = SUM(fato_viagens[passageiros])`
  * `Média Passageiros/Viagem = DIVIDE([Total Passageiros], [Total Viagens], 0)`
  * `Duração Média (min) = AVERAGE(fato_viagens[duracao_min])`
  * `Taxa Falha Mecânica (%) = DIVIDE(CALCULATE(COUNT(fato_viagens[id_fato]), fato_viagens[falha_mecanica] <> "N"), [Total Viagens], 0)`
* **Visuais Recomendados:**
  1. **Cartões (KPIs):** Total de Viagens (606,87 mil), Total de Passageiros, Duração Média e Extensão Total (km).
  2. **Gráfico de Barras Horizontais:** Top 10 Linhas por Volume de Passageiros.
  3. **Gráfico de Linhas:** Evolução diária de viagens e passageiros ao longo de março/2022 (destacando queda nos finais de semana - `tipo_dia`).
  4. **Gráfico de Dispersão:** Relação entre Extensão da Viagem x Duração Média (identificando gargalos de trânsito em BH).

---

## 3. Perguntas Frequentes da Banca (Guia de Respostas Individuais)
* **Por que usar a Arquitetura Medallion (Bronze, Prata, Ouro)?**
  * *Resposta:* Garante rastreabilidade e segurança. Se uma regra de limpeza na camada Prata precisar ser alterada, não perdemos o dado original da Bronze. A Ouro entrega o dado já modelado para consumo rápido no BI.
* **Como vocês calcularam o número de passageiros?**
  * *Resposta:* Pela diferença entre `catraca_chegada` e `catraca_saida`. Registros com diferença negativa (decorrentes de reinicialização/giro de catraca ou falha de leitura) foram tratados como zero na camada Prata para não distorcer a soma total.
* **Por que escolher Star Schema no MySQL em vez de uma tabela única?**
  * *Resposta:* Reduz redundância de armazenamento (normalização parcial das dimensões `dim_linha` e `dim_veiculo`) e acelera filtros e agregações no Power BI.
* **Quais os principais insights encontrados na EDA de Belo Horizonte?**
  * *Resposta:* Forte concentração de demanda em dias úteis (`tipo_dia`), correlação direta entre extensão e duração com dispersão nos horários de pico (07h-09h e 17h-19h) e concentração de viagens em linhas troncais/alimentadoras específicas.
