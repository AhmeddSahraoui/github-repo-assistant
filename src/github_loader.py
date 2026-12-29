
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import requests
from src import config

def extraire_nom(lien):
    lien = lien.strip().rstrip("/").removesuffix(".git")
    morceaux = lien.split("github.com/")[-1].split("/")
    return morceaux[0], morceaux[1]

def lister_fichiers(owner, repo):
    url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/HEAD?recursive=1"
    reponse = requests.get(url, timeout=15)
    reponse.raise_for_status()
    elements = reponse.json()["tree"]
    return [e["path"] for e in elements if e["type"] == "blob"]

def est_secondaire(chemin):
    return chemin.startswith(config.DOSSIERS_SECONDAIRES)

def filtrer_fichiers(chemins):
    gardes = [c for c in chemins if c.lower().endswith(config.EXTENSIONS) and not c.startswith(".")]
    gardes.sort(key=est_secondaire)
    return gardes[:config.MAX_FILES]

def lire_fichier(owner, repo, chemin):
    url = f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{quote(chemin)}"
    reponse = requests.get(url, timeout=15)
    reponse.raise_for_status()
    return reponse.text 

def charger_repo(lien):
    owner, repo = extraire_nom(lien)
    chemins = filtrer_fichiers(lister_fichiers(owner, repo))
    with ThreadPoolExecutor(max_workers=8) as equipe:
        textes = equipe.map(lambda c: lire_fichier(owner, repo, c), chemins)
    return dict(zip(chemins, textes))