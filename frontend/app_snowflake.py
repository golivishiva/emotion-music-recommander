import streamlit as st
import pandas as pd
from typing import Literal, List, Dict

Emotion = Literal["happy", "sad", "angry", "calm", "excited", "neutral"]

# ---------- TEXT EMOTION MODEL (same as before, but inside this file) ----------
KEYWORDS = {
    "happy": ["happy", "joy", "great", "awesome", "good", "love", "fantastic"],
    "sad": ["sad", "unhappy", "cry", "lonely", "depressed", "upset"],
    "angry": ["angry", "mad", "furious", "annoyed", "irritated"],
    "calm": ["calm", "relaxed", "peaceful", "chill"],
    "excited": ["excited", "thrilled", "energetic", "pumped"],
}

def predict_text_emotion(text: str) -> Emotion:
    text_lower = text.lower()
    scores = {emotion: 0 for emotion in KEYWORDS.keys()}
    for emotion, words in KEYWORDS.items():
        for w in words:
            if w in text_lower:
                scores[emotion] += 1
    best_emotion = "neutral"
    best_score = 0
    for emotion, score in scores.items():
        if score > best_score:
            best_score = score
            best_emotion = emotion
    return best_emotion

# ---------- SONG DATA LOADING ----------
@st.cache_data
def load_songs() -> pd.DataFrame:
    # In Snowflake we will read from a Snowflake table; for local test you can read CSV.
    # For now we keep CSV path; we will replace this code after uploading data to Snowflake.
    return pd.read_csv("data/song_dataset.csv")

def recommend_songs(df: pd.DataFrame, emotion: str, top_k: int = 5) -> List[Dict]:
    filtered = df[df["emotion"].str.lower() == emotion.lower()]
    if filtered.empty:
        filtered = df
    filtered = filtered.sample(n=min(top_k, len(filtered)), random_state=42)
    return filtered.to_dict(orient="records")

# ---------- STREAMLIT UI ----------
st.set_page_config(page_title="Emotion Music Recommender", page_icon="🎵")

st.title("🎵 Emotion Music Recommender")
st.write("Type how you feel and get songs that match your mood.")

text = st.text_area("Describe how you feel:", height=120)
emotion = None

if st.button("Detect Emotion & Recommend Songs"):
    if not text.strip():
        st.warning("Please type something.")
    else:
        emotion = predict_text_emotion(text)
        st.success(f"Detected emotion: **{emotion}**")

        df = load_songs()
        songs = recommend_songs(df, emotion, top_k=5)

        st.subheader("Recommended Songs")
        for s in songs:
            st.markdown(
                f"**{s['title']}** – {s['artist']}  "
                f"(valence: {s['valence']}, energy: {s['energy']})"
            )
            if isinstance(s.get("spotify_url", ""), str) and s["spotify_url"].startswith("http"):
                st.markdown(f"[Open link]({s['spotify_url']})")
            st.markdown("---")
