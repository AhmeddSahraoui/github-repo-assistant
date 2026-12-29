import gradio as gr

ETAPES = [
    "Lecture des fichiers",
    "Résumé du projet",
    "Indexation du code",
    "Prêt à répondre",
]


def afficher_etapes(active, details=(), erreur=None):
    lignes = ""
    for i, nom in enumerate(ETAPES):
        if i < active:
            etat = "fait"
        elif i == active:
            etat = "erreur" if erreur else "actif"
        else:
            etat = "attente"
        detail = details[i] if i < len(details) else ""
        if etat == "erreur":
            detail = erreur
        lignes += f"<li class='{etat}'><b>{nom}</b><span>{detail}</span></li>"
    return f"<ol class='etapes' role='status'>{lignes}</ol>"


THEME = gr.themes.Base(
    primary_hue="blue",
    neutral_hue="slate",
    font=[gr.themes.GoogleFont("Inter"), "system-ui", "sans-serif"],
    font_mono=[gr.themes.GoogleFont("JetBrains Mono"), "monospace"],
    radius_size="md",
)

CSS = """
:root { --bandeau: #2c4a6b; --accent: #3a6ea5; --doux: #eef3f9; --trait: #cbd5e1; --pale: #55616f; }
.dark { --bandeau: #22384f; --accent: #7ba7d6; --doux: #18222d; --trait: #334150; --pale: #a3afbc; }

.gradio-container { max-width: 1240px !important; width: 100% !important; margin: 0 auto; }
.gradio-container main, .gradio-container .column { width: 100%; }

#bandeau { background: var(--bandeau); border-radius: 18px; padding: 32px; gap: 18px; }
#bandeau h1 { color: #fff; font-size: clamp(30px, 4vw, 46px); line-height: 1.05;
              font-weight: 600; letter-spacing: -0.02em; margin: 0; }
#bandeau p { color: #d5e0ec; font-size: 17px; margin: 8px 0 0; }
#bandeau .row { align-items: stretch; gap: 10px; }
#lien, #lien * { background: transparent; border: 0; box-shadow: none; }
#lien { padding: 0; }
#bandeau .form { background: transparent; border: 0; box-shadow: none; }
#lien input, #lien textarea { background: #fff; color: #17212b; border: 0; border-radius: 10px;
              font-size: 16px; padding: 14px 16px; min-height: 52px; }
#lien input::placeholder, #lien textarea::placeholder { color: #5d6660; }
#analyser { background: #cfe0f3; color: #17304a; border: 0; border-radius: 10px;
              font-size: 16px; min-height: 52px; }
#analyser:hover { background: #e3edf8; }

.etapes { list-style: none; margin: 0; padding: 4px 0; }
.etapes li { position: relative; padding: 0 0 22px 34px; margin: 0; }
.etapes li::before { content: ""; position: absolute; left: 4px; top: 3px; width: 16px; height: 16px;
              box-sizing: border-box; border-radius: 50%; border: 3px solid var(--trait);
              background: var(--body-background-fill); z-index: 1; }
.etapes li:not(:last-child)::after { content: ""; position: absolute; left: 10.5px; top: 18px;
              bottom: -4px; width: 3px; background: var(--trait); }
.etapes b { display: block; font-size: 16px; font-weight: 600; line-height: 22px; }
.etapes span { display: block; font-size: 14px; color: var(--pale); }
.etapes .attente b { font-weight: 400; color: var(--pale); }
.etapes .fait::before { background: var(--accent); border-color: var(--accent); }
.etapes .fait:not(:last-child)::after { background: var(--accent); }
.etapes .actif::before { border-color: var(--accent); animation: pouls 1.2s ease-in-out infinite; }
.etapes .erreur::before { background: #d6293e; border-color: #d6293e; }
.etapes .erreur span { color: #d6293e; }
.dark .etapes .erreur span { color: #ff8795; }
@keyframes pouls { 50% { box-shadow: 0 0 0 7px rgba(90, 140, 195, 0.28); } }
@media (prefers-reduced-motion: reduce) { .etapes .actif::before { animation: none; } }

#faits { background: var(--doux); border-radius: 14px; padding: 18px 20px; }
#faits:not(:has(li, p)) { display: none; }
#faits li { margin-bottom: 10px; line-height: 1.5; }

#question input, #question textarea { background: transparent; border: 0; box-shadow: none;
              font-size: 16px; }

footer { display: none !important; }
"""
