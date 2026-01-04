# backend/text_models.py
from typing import Literal

Emotion = Literal["happy", "sad", "angry", "calm", "excited", "neutral"]

KEYWORDS = {
    "happy": ["happy", "joy", "great", "awesome", "good", "love", "fantastic", 
              "laughing", "fun", "friends", "party", "smile", "enjoy"],
    "sad": ["sad", "unhappy", "cry", "lonely", "depressed", "upset", 
            "tears", "broken", "hurt"],
    "angry": ["angry", "mad", "furious", "annoyed", "irritated", 
              "rage", "frustrated"],
    "calm": ["calm", "relaxed", "peaceful", "chill", "quiet", "rest"],
    "excited": ["excited", "thrilled", "energetic", "pumped", 
                "hyper", "celebrate"]
}


def predict_text_emotion(text: str) -> Emotion:
    """
    Very simple keyword-based emotion detector.
    Returns one of: happy, sad, angry, calm, excited, neutral
    """
    text_lower = text.lower()
    scores = {emotion: 0 for emotion in KEYWORDS.keys()}

    for emotion, words in KEYWORDS.items():
        for w in words:
            if w in text_lower:
                scores[emotion] += 1

    # choose emotion with max score
    best_emotion = "neutral" 
    best_score = 0
    for emotion, score in scores.items():
        if score > best_score:
            best_score = score
            best_emotion = emotion

    return best_emotion  # neutral if nothing matched
