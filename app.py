import gradio as gr

from src.assistant import a_un_readme, creer_chat, generer_faits, generer_readme
from src.design import CSS, THEME, afficher_etapes
from src.github_loader import charger_repo
from src.indexer import creer_index


def analyser(lien):
    etape = 0
    details = []
    faits = ""
    yield afficher_etapes(0), "", None, None, []
    try:
        fichiers = charger_repo(lien)
        details.append(f"{len(fichiers)} fichiers lus")
        etape = 1
        yield afficher_etapes(1, details), "", None, None, gr.skip()

        faits = generer_faits(fichiers)
        details.append("3 faits trouvés")
        etape = 2
        yield afficher_etapes(2, details), faits, None, fichiers, gr.skip()

        documents = {**fichiers, "Résumé du projet": faits}
        chat = creer_chat(creer_index(documents))
        details.append("Le code est prêt pour la recherche")
        details.append("Pose ta question")
        yield afficher_etapes(4, details), faits, chat, fichiers, gr.skip()
    except Exception as erreur:
        print("Erreur :", erreur)
        if etape == 0:
            message = "Échec. Vérifie le lien, ou réessaie plus tard."
        else:
            message = "Échec de cette étape. Réessaie dans quelques instants."
        yield afficher_etapes(etape, details, message), faits, None, None, gr.skip()


def repondre(message, historique, chat):
    if chat is None:
        return "Analyse un projet, puis attends l'étape « Prêt à répondre »."
    try:
        reponse = chat.chat(message)
    except Exception as erreur:
        print("Erreur :", erreur)
        return "Service occupé, réessaie dans quelques secondes."
    sources = {n.metadata["fichier"] for n in reponse.source_nodes}
    liste = ", ".join(f"`{s}`" for s in sorted(sources))
    return f"{reponse}\n\n**Fichiers consultés :** {liste}"


def ecrire_readme(fichiers):
    if fichiers is None:
        raise gr.Error("Analyse d'abord un projet GitHub.")
    if a_un_readme(fichiers):
        gr.Info("Ce projet a déjà un README. Voici une autre proposition.")
    try:
        return generer_readme(fichiers)
    except Exception as erreur:
        print("Erreur :", erreur)
        raise gr.Error("Service occupé, réessaie dans quelques secondes.")


with gr.Blocks(title="GitHub Repo Assistant") as app:
    chat = gr.State()
    fichiers = gr.State()

    with gr.Column(elem_id="bandeau"):
        gr.HTML(
            "<h1>Comprends un projet GitHub</h1>"
            "<p>Colle le lien d'un projet public. L'assistant lit le code, même sans README.</p>"
        )
        with gr.Row():
            lien = gr.Textbox(
                placeholder="https://github.com/auteur/projet",
                label="Lien du projet GitHub",
                show_label=False,
                elem_id="lien",
                scale=5,
            )
            bouton = gr.Button("Analyser", elem_id="analyser", scale=1)

    with gr.Row():
        with gr.Column(scale=2, min_width=280):
            etapes = gr.HTML(afficher_etapes(-1))
            faits = gr.Markdown(elem_id="faits")

        with gr.Column(scale=5, min_width=320):
            with gr.Tab("Discussion"):
                fenetre = gr.Chatbot(
                    height=360,
                    show_label=False,
                    placeholder="Analyse un projet, puis pose ta question.",
                )
                gr.ChatInterface(
                    repondre,
                    chatbot=fenetre,
                    textbox=gr.Textbox(
                        placeholder="Pose une question sur le code",
                        show_label=False,
                        submit_btn=True,
                        elem_id="question",
                    ),
                    additional_inputs=[chat],
                    autofocus=False,
                )
            with gr.Tab("README"):
                bouton_readme = gr.Button("Générer un README")
                readme = gr.Code(label="README.md", language="markdown")

    gr.on(
        [bouton.click, lien.submit],
        analyser,
        inputs=lien,
        outputs=[etapes, faits, chat, fichiers, fenetre],
        show_progress="hidden",
    )
    bouton_readme.click(ecrire_readme, inputs=fichiers, outputs=readme)

if __name__ == "__main__":
    app.launch(theme=THEME, css=CSS)
