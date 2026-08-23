# 🖼️ Gemini Image Chat

Gemini Image Chat is a multimodal AI web application built with Python, Streamlit, and Google's Gemini API.

Users can upload an image, ask questions about its contents, and continue viewing previous question-and-answer interactions during the current session.

## Features

* Upload JPG, JPEG, and PNG images
* Ask natural-language questions about an uploaded image
* Analyze images using Google's Gemini multimodal model
* Display responses in a chat-style interface
* Maintain conversation history using Streamlit Session State
* Clear the current conversation
* Handle invalid images and API errors gracefully
* Store API credentials securely using environment variables

## Tech Stack

* Python
* Google Gemini API
* Google GenAI Python SDK
* Streamlit
* Pillow
* python-dotenv

## How It Works

1. The user uploads an image through the Streamlit interface.
2. Pillow loads the image into the Python application.
3. The user enters a question about the image.
4. The image and text prompt are sent to Gemini.
5. Gemini analyzes the multimodal input and generates a response.
6. The response is displayed in the Streamlit application.
7. Question-and-answer history is stored temporarily using Streamlit Session State.

## Project Structure

```text
gemini-image-chat/
├── main.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

The `.env` file is excluded from version control and should never be committed to GitHub.

## Installation

Clone the repository and enter the project directory:

```bash
git clone YOUR_REPOSITORY_URL
cd gemini-image-chat
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_gemini_api_key_here
```

Do not commit this file to GitHub.

## Run the Application

```bash
streamlit run main.py
```

Streamlit will start a local development server and provide a URL for opening the application in your browser.

## What I Practiced

This project demonstrates:

* Working with multimodal generative AI
* Calling the Gemini API from Python
* Processing user-uploaded images
* Building an interactive AI interface with Streamlit
* Managing temporary application state
* Protecting API credentials with environment variables
* Handling API and file-processing errors

## Future Improvements

Potential improvements include persistent conversation storage, user authentication, additional media formats, streaming responses, and cloud deployment.
