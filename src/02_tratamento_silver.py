import os
import pandas as pd

def process_silver_layer(input_path="data/bronze/mco-03-2022.csv", output_path="data/silver/mco_limpo.csv"):
    """
    Etapa 2: Camada Prata (Silver)
    Limpeza, tipagem, tratamento de nulos e cálculo de métricas operacionais (passageiros e duração).
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    print("[Silver] Lendo dados da camada Bronze...")
    df = pd.read_csv(input_path, low_memory=False)
    print(f"[Silver] Total de registros iniciais: {len(df)}")

    # Conversão de colunas temporais
    df['saida'] = pd.to_datetime(df['saida'], errors='coerce')
    df['chegada'] = pd.to_datetime(df['chegada'], errors='coerce')
    df['data_fechamento'] = pd.to_datetime(df['data_fechamento'], errors='coerce')

    # Remoção de registros sem identificação essencial de viagem ou linha
    df = df.dropna(subset=['viagem', 'linha', 'saida', 'chegada'])

    # Cálculo de passageiros transportados por viagem (diferença de catraca)
    df['catraca_saida'] = pd.to_numeric(df['catraca_saida'], errors='coerce').fillna(0)
    df['catraca_chegada'] = pd.to_numeric(df['catraca_chegada'], errors='coerce').fillna(0)
    df['passageiros'] = df['catraca_chegada'] - df['catraca_saida']
    
    # Tratamento de anomalias (catraca virada ou erro de leitura negativo)
    df.loc[df['passageiros'] < 0, 'passageiros'] = 0

    # Padronização de strings e indicadores
    df['linha'] = df['linha'].astype(str).str.strip()
    df['falha_mecanica'] = df['falha_mecanica'].fillna('N')
    df['evento_inseguro'] = df['evento_inseguro'].fillna('N')

    # Exportação para Camada Prata
    df.to_csv(output_path, index=False)
    print(f"[Silver] Dados tratados salvos em: {output_path} | Total final: {len(df)} registros.")

if __name__ == "__main__":
    process_silver_layer()
