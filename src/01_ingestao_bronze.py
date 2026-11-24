import os
import shutil

def setup_bronze_layer(source_file="mco-03-2022_tratado.csv", target_dir="data/bronze"):
    """
    Etapa 1: Camada Bronze
    Realiza a ingestão do arquivo CSV bruto garantindo a imutabilidade dos dados originais.
    """
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, "mco-03-2022.csv")
    
    if os.path.exists(source_file):
        shutil.copy(source_file, target_path)
        print(f"[Bronze] Arquivo copiado com sucesso para: {target_path}")
    else:
        print(f"[Erro] Arquivo fonte '{source_file}' não encontrado.")

if __name__ == "__main__":
    setup_bronze_layer()
