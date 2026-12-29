import os
import sys

from dotenv import load_dotenv

print("Python :", sys.version.split()[0])

import gradio
import llama_index.core
import requests
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.nvidia import NVIDIA

print("Gradio :", gradio.__version__)
print("LlamaIndex :", llama_index.core.__version__)

reponse = requests.get("https://api.github.com/repos/gradio-app/gradio", timeout=15)
print("GitHub API :", "OK" if reponse.status_code == 200 else f"erreur {reponse.status_code}")

load_dotenv()
print("Clé NVIDIA :", "présente" if os.getenv("NVIDIA_API_KEY") else "absente, à ajouter dans .env")
