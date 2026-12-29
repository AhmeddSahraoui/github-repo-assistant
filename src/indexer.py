import re
from functools import lru_cache

from llama_index.core.node_parser import SentenceSplitter
from llama_index.core import Document, VectorStoreIndex
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

from src import config


def decouper_python(texte):
    return re.split(r"\n\s*\n(?=@|def |class |async def )", texte)


def creer_nodes(fichiers):
    documents = []
    for nom, texte in fichiers.items():
        morceaux = decouper_python(texte) if nom.endswith(".py") else [texte]
        for morceau in morceaux:
            documents.append(Document(text=morceau, metadata={"fichier": nom}))

    decoupeur = SentenceSplitter(
        chunk_size=config.CHUNK_SIZE, chunk_overlap=config.CHUNK_OVERLAP
    )
    return decoupeur.get_nodes_from_documents(documents)

@lru_cache(maxsize=1)
def charger_embeddings():
    return HuggingFaceEmbedding(
        model_name=config.EMBED_MODEL,
        cache_folder=config.MODEL_DIR,
        query_instruction="query: ",
        text_instruction="passage: ",
    )

def creer_index(fichiers):
    nodes = creer_nodes(fichiers)
    return VectorStoreIndex(nodes, embed_model=charger_embeddings())