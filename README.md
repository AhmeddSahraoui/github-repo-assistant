# GitHub Repo Assistant

Une application qui lit le code d'un projet GitHub public et répond à des questions dessus, en citant les fichiers utilisés. Elle fonctionne même si le projet n'a pas de README.

Projet réalisé pour mettre en pratique le RAG (Retrieval-Augmented Generation) après le cours IBM *Build RAG Applications: Get Started*.

![Analyse d'un projet](images/analyse.jpg)

## Fonctionnalités

- **Analyse d'un projet** à partir de son lien GitHub : le code et la documentation sont lus, pas seulement le README.
- **3 faits** affichés dès qu'ils sont prêts : à quoi sert le projet, ses technologies, un point intéressant du code.
- **Discussion avec mémoire** : on peut demander « Et dans quel fichier est cette erreur ? » après une première question.
- **Sources citées** : chaque réponse indique les fichiers consultés.
- **Refus de deviner** : si l'information n'est pas trouvée, l'assistant a pour consigne de le dire.
- **Génération d'un README** pour les projets qui n'en ont pas.
- **Étapes affichées en direct** pendant l'analyse.

![Question et réponse avec les fichiers consultés](images/chat.jpg)

## Comment ça marche

```mermaid
flowchart TD
    A[Lien GitHub] --> B[Lecture et tri des fichiers]
    B --> C[Découpage en morceaux]
    C --> D[Embeddings]
    D --> E[(Index vectoriel en mémoire)]
    B --> F[3 faits sur le projet]
    F --> C
    Q[Question] --> R[Reformulation avec la mémoire du chat]
    R --> S[Recherche des 5 morceaux les plus proches]
    E --> S
    S --> T[LLM]
    T --> U[Réponse et fichiers consultés]
```

1. **Lecture.** L'API GitHub donne la liste des fichiers. Les images, fichiers de verrouillage et dossiers cachés sont ignorés. Le code principal passe avant `docs/`, `tests/` et `examples/`, avec un maximum de 50 fichiers.
2. **Découpage.** Le Python est découpé par fonction et par classe, pour garder le nom d'une fonction avec son code. Les autres fichiers sont découpés par taille (350 tokens).
3. **Embeddings.** Chaque morceau devient un vecteur, calculé en local avec un modèle multilingue. On peut donc poser une question en français sur un code écrit en anglais.
4. **Recherche et réponse.** Les 5 morceaux les plus proches de la question sont envoyés au LLM, avec la consigne de répondre uniquement à partir d'eux.

## Technologies

| Rôle | Outil |
|---|---|
| Pipeline RAG | LlamaIndex |
| LLM | Nemotron 3.5 Super, via l'API NVIDIA |
| Embeddings | `intfloat/multilingual-e5-small`, en local |
| Interface | Gradio |
| Source des données | API GitHub |

## Installation

Il faut Python 3.12 et une clé API gratuite créée sur [build.nvidia.com](https://build.nvidia.com).

```bash
git clone https://github.com/AhmeddSahraoui/github-repo-assistant.git
cd github-repo-assistant
python -m venv venv
```

Activer l'environnement :

```bash
# Windows
.\venv\Scripts\Activate.ps1

# macOS et Linux
source venv/bin/activate
```

Installer les bibliothèques :

```bash
pip install -r requirements.txt
```

Copier `.env.example` vers un nouveau fichier `.env`, puis y mettre sa clé :

```
NVIDIA_API_KEY=ta_clé
```

Lancer l'application, puis ouvrir l'adresse affichée dans le terminal :

```bash
python app.py
```

Au premier lancement, le modèle d'embeddings est téléchargé (environ 470 Mo).

## Structure du projet

```
app.py                  Interface Gradio et enchaînement des étapes
src/
  config.py             Réglages et prompts
  github_loader.py      Récupération et tri des fichiers du projet
  indexer.py            Découpage, embeddings et index
  assistant.py          Faits, discussion et génération du README
  design.py             Couleurs et étapes de l'analyse
tests/                  Scripts pour essayer chaque partie séparément
```

## Problèmes rencontrés et solutions

**La mémoire du chat dégradait la recherche.** Avant de chercher, le chat réécrivait la question en y ajoutant des mots de la conversation, et les bons fichiers n'étaient plus trouvés. J'ai comparé les questions réécrites et les fichiers obtenus, puis changé le prompt : une question déjà claire n'est plus modifiée.

**Les questions générales avaient de mauvaises réponses.** « À quoi sert ce projet ? » ne ressemble à aucun morceau de code précis. Les 3 faits sont maintenant ajoutés à l'index comme un document, que la recherche peut retrouver.

**Le premier LLM refusait de répondre.** Il disait souvent ne pas trouver une information pourtant présente dans le contexte. J'ai testé plusieurs modèles sur les mêmes questions, avec et sans réponse dans le projet. Sur un même parcours complet, le modèle retenu a pris 21 secondes, contre 72 pour l'autre candidat. Comme les réglages sont dans `config.py`, changer de modèle demande très peu de code.

**Des morceaux étaient trop longs.** Avec 400 tokens, 35 morceaux sur 625 dépassaient la limite du modèle d'embeddings. Avec 350, aucun ne la dépasse sur le même projet.

**La mémoire de l'ordinateur se remplissait.** Le modèle d'embeddings était rechargé à chaque analyse. Il est maintenant chargé une seule fois, puis réutilisé.

## Limites

- Projets publics uniquement, 50 fichiers au maximum.
- Un petit projet (18 fichiers) s'analyse en une vingtaine de secondes. Un gros projet peut prendre plus d'une minute et demie sur un ordinateur sans carte graphique.
- L'index est gardé en mémoire : il est perdu quand l'application s'arrête.
- Sans compte, l'API GitHub accepte 60 requêtes par heure. Une analyse en utilise une.
- Le modèle peut se tromper. Les fichiers cités permettent de vérifier.

## Améliorations possibles

- Sauvegarder l'index sur le disque pour ne pas réanalyser un même projet.
- Découper aussi les autres langages par fonction.
- Mettre une démo en ligne.
