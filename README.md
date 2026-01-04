# 🎵 Emotion-Based Music Recommender

> Detect your emotion from text or image and receive personalized music recommendations.
>
> A full-stack ML project using  **FastAPI** ,  **Streamlit** , and a custom music-emotion dataset.

---

## ✨ Features

### 🎭 Emotion Detection from Text

A lightweight keyword-based NLP classifier to detect emotions like  **happy** ,  **sad** ,  **angry** ,  **calm** , and  **excited** .

### 🖼️ Emotion Detection from Image

Simple placeholder model that validates an image and returns a neutral emotion (ready to be replaced with a real CNN model).

### 🎶 Music Recommendation Engine

Recommends songs from a curated dataset based on detected emotion.

### ⚡ FastAPI Backend

Provides REST API endpoints for text emotion, image emotion, and recommendations.

### 🖥️ Streamlit Frontend

Clean UI to interact with the backend, upload images, type text, and get instant song suggestions.

### 📁 Clear Project Structure

Backend, frontend, models, and data separated for easy scaling.

---

## 📂 Project Structure

```
emotion-music-recommender/
│
├── backend/
│   ├── main.py                 # FastAPI entry point
│   ├── text_models.py          # Text emotion classifier
│   ├── image_models.py         # Dummy image emotion detection
│   └── music_recommender.py    # Song recommendation logic
│
├── frontend/
│   └── app.py                  # Streamlit web UI
│
├── data/
│   └── song_dataset.csv        # Dataset containing songs + emotion labels
│
├── models/
│   └── model.keras             # Placeholder for real ML model (future use)
│
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

* Python 3.8+
* pip

### Installation

1. **Clone the repository**

bash

```bash
git clone https://github.com/yourusername/emotion-music-recommender.git
cd emotion-music-recommender
```

2. **Install dependencies**

bash

```bash
   pip install -r requirements.txt
```

### Running the Application

1. **Start the FastAPI backend**

bash

```bash
cd backend
   uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

2. **Launch the Streamlit frontend** (in a new terminal)

bash

```bash
cd frontend
   streamlit run app.py
```

The UI will open at `http://localhost:8501`

---

## 🔌 API Endpoints

### `POST /detect-emotion-text`

Detect emotion from text input.

**Request:**

json

```json
{
"text":"I'm feeling great today!"
}
```

**Response:**

json

```json
{
"emotion":"happy"
}
```

### `POST /detect-emotion-image`

Detect emotion from uploaded image.

**Request:** Multipart form with image file

**Response:**

json

```json
{
"emotion":"neutral"
}
```

### `GET /recommend/{emotion}`

Get music recommendations based on emotion.

**Response:**

json

```json
{
"emotion":"happy",
"recommendations":[
{"title":"Happy Song","artist":"Artist Name","emotion":"happy"},
    ...
]
}
```

---

## 📊 Dataset Format

The `song_dataset.csv` should contain:

| title      | artist   | emotion |
| ---------- | -------- | ------- |
| Happy Song | Artist 1 | happy   |
| Sad Melody | Artist 2 | sad     |
| Calm Vibes | Artist 3 | calm    |

---

## 🔮 Future Enhancements

* 🧠 Replace dummy image model with a trained CNN (e.g., using FER-2013 dataset)
* 🎼 Integrate with Spotify API for real-time streaming
* 📈 Add user feedback loop to improve recommendations
* 🌐 Deploy on cloud platforms (AWS, Heroku, or Vercel)
* 🔐 Add user authentication and personalized playlists

---

## 🛠️ Tech Stack

* **Backend:** FastAPI, Python
* **Frontend:** Streamlit
* **ML/NLP:** Custom keyword-based classifier (expandable to transformers)
* **Data:** Pandas, CSV
* **Future:** TensorFlow/Keras for image emotion detection

---

## 📝 License

This project is licensed under the MIT License.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📧 Contact

For questions or suggestions, reach out via GitHub issues or email.

---

**Made with ❤️ and 🎵**
