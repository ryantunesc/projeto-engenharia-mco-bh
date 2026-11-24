-- ============================================================================
-- PROJETO DE ENGENHARIA DE DADOS: MCO BELO HORIZONTE (MARÇO/2022)
-- Etapa 3: Criação do Banco de Dados e Tabelas (Modelo Star Schema)
-- ============================================================================

CREATE DATABASE IF NOT EXISTS db_mco_bh
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE db_mco_bh;

-- Tabela Dimensão: Linhas e Concessionárias
DROP TABLE IF EXISTS fato_viagens;
DROP TABLE IF EXISTS dim_linha;
DROP TABLE IF EXISTS dim_veiculo;

CREATE TABLE dim_linha (
    id_linha INT PRIMARY KEY,
    linha VARCHAR(20) NOT NULL,
    sublinha INT,
    concessionaria INT
);

-- Tabela Dimensão: Frota / Veículos
CREATE TABLE dim_veiculo (
    id_veiculo INT PRIMARY KEY,
    veiculo VARCHAR(50) NOT NULL
);

-- Tabela Fato: Viagens Realizadas
CREATE TABLE fato_viagens (
    id_fato INT PRIMARY KEY,
    viagem DATE,
    id_linha INT,
    id_veiculo INT,
    saida DATETIME,
    chegada DATETIME,
    tipo_dia INT,
    extensao FLOAT,
    duracao_min INT,
    passageiros INT,
    falha_mecanica VARCHAR(10),
    evento_inseguro VARCHAR(10),
    INDEX idx_linha (id_linha),
    INDEX idx_veiculo (id_veiculo),
    INDEX idx_saida (saida),
    CONSTRAINT fk_fato_linha FOREIGN KEY (id_linha) REFERENCES dim_linha(id_linha),
    CONSTRAINT fk_fato_veiculo FOREIGN KEY (id_veiculo) REFERENCES dim_veiculo(id_veiculo)
);

-- ============================================================================
-- CONSULTAS ANALÍTICAS DE VALIDAÇÃO (PERGUNTAS DE NEGÓCIO)
-- ============================================================================

-- 1. Top 10 linhas com maior volume de passageiros transportados
SELECT 
    l.linha,
    COUNT(f.id_fato) AS total_viagens,
    SUM(f.passageiros) AS total_passageiros,
    ROUND(AVG(f.duracao_min), 1) AS duracao_media_min
FROM fato_viagens f
JOIN dim_linha l ON f.id_linha = l.id_linha
GROUP BY l.linha
ORDER BY total_passageiros DESC
LIMIT 10;

-- 2. Incidência de falhas mecânicas por concessionária
SELECT 
    l.concessionaria,
    COUNT(f.id_fato) AS total_viagens,
    SUM(CASE WHEN f.falha_mecanica != 'N' THEN 1 ELSE 0 END) AS qtd_falhas
FROM fato_viagens f
JOIN dim_linha l ON f.id_linha = l.id_linha
GROUP BY l.concessionaria;
