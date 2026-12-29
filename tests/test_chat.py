from src.assistant import creer_chat, generer_faits
from src.github_loader import charger_repo
from src.indexer import creer_index

fichiers = charger_repo("https://github.com/pallets/itsdangerous")
fichiers["Résumé du projet"] = generer_faits(fichiers)
chat = creer_chat(creer_index(fichiers))

print(chat.chat("À quoi sert ce projet ?"))
print(chat.chat("Comment une signature expire ?"))
print(chat.chat("Et dans quel fichier est cette erreur ?"))