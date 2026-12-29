from llama_index.core import PromptTemplate
from llama_index.llms.nvidia import NVIDIA

from src import config


def charger_llm():
    return NVIDIA(
        model=config.LLM_MODEL,
        api_key=config.NVIDIA_API_KEY,
        temperature=config.TEMPERATURE,
        max_tokens=config.MAX_TOKENS,
        is_chat_model=True,
        max_retries=5,
        additional_kwargs={
            "extra_body": {"chat_template_kwargs": {"enable_thinking": False}}
        },
    )


def creer_moteur(index):
    return index.as_query_engine(
        llm=charger_llm(),
        similarity_top_k=config.TOP_K,
        text_qa_template=PromptTemplate(config.QA_PROMPT),
    )


def creer_chat(index):
    return index.as_chat_engine(
        chat_mode="condense_plus_context",
        llm=charger_llm(),
        similarity_top_k=config.TOP_K,
        context_prompt=config.CHAT_PROMPT,
        condense_prompt=config.CONDENSE_PROMPT,
    )


def preparer_contexte(fichiers):
    liste = "\n".join(fichiers)
    contenu = "\n\n".join(
        f"### {nom}\n{texte[:1500]}" for nom, texte in list(fichiers.items())[:8]
    )
    return {"liste": liste, "contenu": contenu}


def generer_faits(fichiers):
    prompt = config.FACTS_PROMPT.format(**preparer_contexte(fichiers))
    return str(charger_llm().complete(prompt))


def generer_readme(fichiers):
    prompt = config.README_PROMPT.format(**preparer_contexte(fichiers))
    return str(charger_llm().complete(prompt))


def a_un_readme(fichiers):
    return any(nom.lower().startswith("readme") for nom in fichiers)