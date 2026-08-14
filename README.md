# Rythusaathi - Telugu AI Krishi Sahayak
plant disease detection+genrative ai farmer assistant
## About The Project
**Rythusaathi** is an AI-powered web application developed to help Indian farmers. 
The app has 2 main modules:
1.  **Plant Leaf Disease Detection**: Uses a TensorFlow deep learning model to identify diseases from leaf images.
2.  **Generative AI Farmer Assistant**: Answers farming questions in Telugu and English using Ollama LLM running locally for privacy.

This project is developed as part of the AICW - Applied AI for Computer Vision curriculum.

## Key Features
- **Disease Prediction**: Upload a crop leaf image and get disease name + confidence score
- **AI Chat Assistant**: Ask questions like "vaddi lo poda ela tagginchali" and get instant Telugu answers
- **User Friendly**: Simple Streamlit web interface
- **Offline AI**: Uses local Ollama model, no API keys needed

## Tech Stack
- **Frontend**: Streamlit
- **Backend AI**: TensorFlow, LangChain
- **LLM**: Ollama - qwen2.5:7b
- **Language**: Python 3.10

## How to Run This Project

### 1. Install Requirements
```bash
pip install -r requirements.txt
