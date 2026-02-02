import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "data" / "PARTIDAS_BRASILEIRAO_2023.csv"

_df_cache = None  # cache simples em memória

def load_todos_resultados():
    global _df_cache

    if _df_cache is None:
        _df_cache = pd.read_csv(
            DATA_PATH,
            sep=";",
            encoding="latin1"
        )

    return _df_cache


