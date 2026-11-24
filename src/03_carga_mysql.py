import pandas as pd
from sqlalchemy import create_engine
import os

def load_gold_sqlite(silver_path="data/silver/mco_limpo.csv"):
    """
    Camada Ouro (Gold) - SQLite local
    Lê os dados limpos da camada Prata e carrega em um banco SQLite embarcado.
    """
    db_path = "mco_bh.db"
    print(f"[Gold] Conectando ao SQLite ({db_path})...")
    engine = create_engine(f"sqlite:///{db_path}")

    print("[Gold] Lendo dados da camada Prata...")
    df = pd.read_csv(silver_path, low_memory=False)

    # 1. Populando dim_linha
    dim_linha = df[['linha', 'sublinha', 'concessionaria']].drop_duplicates().reset_index(drop=True)
    dim_linha['id_linha'] = dim_linha.index + 1
    dim_linha.to_sql('dim_linha', con=engine, if_exists='replace', index=False)
    print(f"[Gold] dim_linha carregada ({len(dim_linha)} registros).")

    # 2. Populando dim_veiculo
    dim_veiculo = df[['veiculo']].dropna().drop_duplicates().reset_index(drop=True)
    dim_veiculo['id_veiculo'] = dim_veiculo.index + 1
    dim_veiculo.to_sql('dim_veiculo', con=engine, if_exists='replace', index=False)
    print(f"[Gold] dim_veiculo carregada ({len(dim_veiculo)} registros).")

    # 3. Preparando fato_viagens
    df_fato = df.merge(dim_linha, on=['linha', 'sublinha', 'concessionaria'], how='left')
    df_fato = df_fato.merge(dim_veiculo, on=['veiculo'], how='left')

    fato_viagens = df_fato[[
        'viagem', 'id_linha', 'id_veiculo', 'saida', 'chegada',
        'tipo_dia', 'extensao', 'duracao_min', 'passageiros',
        'falha_mecanica', 'evento_inseguro'
    ]].copy()
    fato_viagens.insert(0, 'id_fato', range(1, len(fato_viagens) + 1))

    # Carga em lotes para alta performance
    fato_viagens.to_sql('fato_viagens', con=engine, if_exists='replace', index=False, chunksize=10000)
    print(f"[Gold] fato_viagens carregada com sucesso ({len(fato_viagens)} registros).")

if __name__ == "__main__":
    load_gold_sqlite()