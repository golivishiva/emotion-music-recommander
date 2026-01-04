# backend/main.py
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Literal

from .text_models import predict_text_emotion
from .image_models import predict_image_emotion
from .music_recommender import recommend_songs

Emotion = Literal["happy", "sad", "angry", "calm", "excited", "neutral"]

class TextEmotionRequest(BaseModel):
    text: str

class EmotionResponse(BaseModel):
    emotion: Emotion

class Song(BaseModel):
    id: int
    title: str
    artist: str
    emotion: str
    valence: float
    energy: float
    spotify_url: str

class SongRecommendationResponse(BaseModel):
    emotion: Emotion
    songs: List[Song]

app = FastAPI(title="Emotion Music Recommender")

# allow Streamlit (localhost) to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/text-emotion", response_model=EmotionResponse)
def get_text_emotion(payload: TextEmotionRequest):
    emotion = predict_text_emotion(payload.text)
    return {"emotion": emotion}

@app.post("/image-emotion", response_model=EmotionResponse)
async def get_image_emotion(file: UploadFile = File(...)):
    contents = await file.read()
    emotion = predict_image_emotion(contents)
    return {"emotion": emotion}

@app.get("/recommend", response_model=SongRecommendationResponse)
def get_recommendations(emotion: Emotion, top_k: int = 5):
    songs = recommend_songs(emotion, top_k=top_k)
    return {"emotion": emotion, "songs": songs}

