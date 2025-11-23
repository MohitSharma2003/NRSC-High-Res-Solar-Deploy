import streamlit as st
import requests

st.title("NRSC High-Res Solar Vision – Web App")

HF_API_URL = "https://api-inference.huggingface.co/models/sharmamohit8624/NRSC-High-Res-Solar-Vision-model"
HF_TOKEN = st.secrets["HF_TOKEN"]  # stored safely in Streamlit Secrets

headers = {"Authorization": f"Bearer {HF_TOKEN}"}

uploaded_file = st.file_uploader("Upload an image for inference", type=["jpg", "jpeg", "png"])

if uploaded_file:
    img_bytes = uploaded_file.read()
    st.image(img_bytes, caption="Uploaded Image", width=500)

    with st.spinner("Running model inference..."):
        response = requests.post(HF_API_URL, headers=headers, data=img_bytes)

    if response.status_code == 200:
        try:
            st.json(response.json())
        except:
            st.error("Unexpected response format.")
    else:
        st.error(f"API Error: {response.status_code}")
        st.text(response.text)
