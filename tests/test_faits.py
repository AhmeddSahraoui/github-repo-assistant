from src.assistant import generer_faits
from src.github_loader import charger_repo

fichiers = charger_repo("https://github.com/pallets/itsdangerous")
print(generer_faits(fichiers))