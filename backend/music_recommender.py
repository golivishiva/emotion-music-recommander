# backend/music_recommender.py
from pathlib import Path
from typing import List, Dict
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT_DIR / "data" / "song_dataset.csv"

_df_cache = None

def _load_songs() -> pd.DataFrame:
    global _df_cache
    if _df_cache is None:
        _df_cache = pd.read_csv(DATA_PATH)
    return _df_cache

def recommend_songs(emotion: str, top_k: int = 5) -> List[Dict]:
    df = _load_songs()
    filtered = df[df["emotion"].str.lower() == emotion.lower()]

    if filtered.empty:
        filtered = df  # fallback: any songs

    filtered = filtered.sample(n=min(top_k, len(filtered)), random_state=42)

    songs = filtered.to_dict(orient="records")
    return songs
