# backend/image_models.py
from typing import Literal
from PIL import Image
import io

Emotion = Literal["happy", "sad", "angry", "calm", "excited", "neutral"]

def predict_image_emotion(image_bytes: bytes) -> Emotion:
    """
    Placeholder function. 
    Right now it just returns 'neutral' after confirming we can open the image.
    Later you can replace this with a real CNN or an API.
    """
    # Try opening image so we catch corrupted files
    _ = Image.open(io.BytesIO(image_bytes))
    return "neutral"
