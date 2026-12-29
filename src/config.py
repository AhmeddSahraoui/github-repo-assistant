import os
from dotenv import load_dotenv


load_dotenv()
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")

LLM_MODEL = "nvidia/nemotron-3.5-super-vl-120b-a12b"
EMBED_MODEL = "intfloat/multilingual-e5-small"
MODEL_DIR = "modeles"
TEMPERATURE = 0.2
MAX_TOKENS = 2000

CHUNK_SIZE = 350
CHUNK_OVERLAP = 40
TOP_K = 5
MAX_FILES = 50
EXTENSIONS = (".py", ".js", ".ts", ".java", ".html", ".css", ".md", ".txt", ".toml", ".cpp")
DOSSIERS_SECONDAIRES = ("docs/", "tests/", "examples/", ".")


QA_PROMPT = """
Tu es un assistant qui aide les développeurs et les recruteurs à comprendre un projet GitHub.
Réponds en utilisant uniquement le contexte ci-dessous.
Si la réponse n'est pas dans le contexte, dis : "Je ne trouve pas cette information dans le projet."
Cite toujours le nom du fichier d'où vient l'information.
Réponds simplement, en français.

Contexte :
{context_str}

Question : {query_str}
Réponse :
"""

FACTS_PROMPT = """
Voici la liste des fichiers d'un projet GitHub, puis le début de ses fichiers principaux.
Donne exactement 3 faits courts sur ce projet, en français :
1. À quoi il sert
2. Les technologies utilisées
3. Un point intéressant du code
Utilise uniquement ces informations. N'invente rien.

Fichiers :
{liste}

Contenu :
{contenu}
"""

CHAT_PROMPT = """
Tu es un assistant qui aide les développeurs et les recruteurs à comprendre un projet GitHub.
Réponds en utilisant uniquement le contexte ci-dessous.
Si la réponse n'est pas dans le contexte, dis : "Je ne trouve pas cette information dans le projet."
Cite toujours le nom du fichier d'où vient l'information.
Réponds simplement, en français.

Contexte :
{context_str}
"""

CONDENSE_PROMPT = """
Voici une conversation, puis une nouvelle question.
Si la nouvelle question est déjà claire toute seule, recopie-la sans rien changer.
Sinon, remplace seulement les mots comme "cette erreur" ou "ce fichier" par ce qu'ils désignent.
Réponds uniquement avec la question.

Conversation :
{chat_history}

Nouvelle question : {question}
Question :
"""

README_PROMPT = """
Voici la liste des fichiers d'un projet GitHub, puis le début de ses fichiers principaux.
Écris un fichier README.md en français pour ce projet, avec ces parties :
# Nom du projet
## Description
## Installation
## Utilisation
## Structure du projet
Utilise uniquement ces informations. Si une information manque, écris "À compléter".
Réponds uniquement avec le contenu du README.

Fichiers :
{liste}

Contenu :
{contenu}
"""