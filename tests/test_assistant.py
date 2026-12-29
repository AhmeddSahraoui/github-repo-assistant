from src.assistant import creer_moteur
from src.github_loader import charger_repo
from src.indexer import creer_index

fichiers = charger_repo("https://github.com/pallets/itsdangerous")
index = creer_index(fichiers)
moteur = creer_moteur(index)

reponse = moteur.query("Comment une signature expire ?")
print(reponse)
print([n.metadata["fichier"] for n in reponse.source_nodes])