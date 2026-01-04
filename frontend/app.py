# frontend/app.py
import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Emotion Music Recommender", page_icon="🎵")

st.title("🎵 Emotion Music Recommender")
st.write("Type your feelings or upload a face image, and get songs that match the mood.")

mode = st.radio("Choose input type", ["Text", "Image"])

emotion = None

if mode == "Text":
    text = st.text_area("Describe how you feel:", height=120)
    if st.button("Detect Emotion from Text"):
        if not text.strip():
            st.warning("Please type something.")
        else:
            with st.spinner("Analyzing emotion..."):
                resp = requests.post(
                    f"{BACKEND_URL}/text-emotion",
                    json={"text": text}
                )
            if resp.status_code == 200:
                emotion = resp.json()["emotion"]
            else:
                st.error("Error from backend. Check terminal.")
elif mode == "Image":
    file = st.file_uploader("Upload a face image", type=["jpg", "jpeg", "png"])
    if st.button("Detect Emotion from Image"):
        if file is None:
            st.warning("Please upload an image.")
        else:
            with st.spinner("Analyzing emotion..."):
                files = {"file": (file.name, file.getvalue(), file.type)}
                resp = requests.post(f"{BACKEND_URL}/image-emotion", files=files)
            if resp.status_code == 200:
                emotion = resp.json()["emotion"]
            else:
                st.error("Error from backend. Check terminal.")

if emotion:
    st.success(f"Detected emotion: **{emotion}**")

    with st.spinner("Finding matching songs..."):
        resp = requests.get(f"{BACKEND_URL}/recommend", params={"emotion": emotion, "top_k": 5})
    if resp.status_code == 200:
        data = resp.json()
        songs = data["songs"]

        st.subheader("Recommended Songs")
        for s in songs:
            st.markdown(
                f"**{s['title']}** – {s['artist']}  "
                f"(valence: {s['valence']}, energy: {s['energy']})"
            )
            if s["spotify_url"].startswith("http"):
                st.markdown(f"[Open link]({s['spotify_url']})")
            st.markdown("---")
    else:
        st.error("Could not fetch recommendations.")
