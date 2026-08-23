import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from PIL import Image

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY was not found.")
    st.stop()

# Gemini client
client = genai.Client(api_key=api_key)

# Page configuration
st.set_page_config(
    page_title="Gemini Image Chat",
    page_icon="🖼️",
)

st.title("🖼️ Gemini Image Chat")

st.write(
    "Upload an image and have a conversation with Gemini about what it sees."
)

# Initialize conversation history
if "history" not in st.session_state:
    st.session_state.history = []

# Clear history button
if st.button("Clear Conversation"):
    st.session_state.history = []
    st.rerun()

# Image uploader
uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    try:
        image = Image.open(uploaded_file)

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )

        question = st.text_input(
            "Ask Gemini a question about this image"
        )

        if st.button("Ask Gemini"):
            if not question.strip():
                st.warning("Please enter a question.")
            else:
                try:
                    with st.spinner("Gemini is analyzing the image..."):
                        response = client.models.generate_content(
                            model="gemini-3.6-flash",
                            contents=[
                                image,
                                question
                            ]
                        )

                    st.session_state.history.append(
                        {
                            "question": question,
                            "answer": response.text
                        }
                    )

                except Exception as error:
                    st.error(f"Gemini request failed: {error}")

    except Exception as error:
        st.error(f"Unable to open image: {error}")


# Display conversation history
if st.session_state.history:
    st.divider()
    st.subheader("Conversation")

    for item in st.session_state.history:
        with st.chat_message("user"):
            st.write(item["question"])

        with st.chat_message("assistant"):
            st.write(item["answer"])