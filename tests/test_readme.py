from src.assistant import a_un_readme, generer_readme
from src.github_loader import charger_repo

fichiers = charger_repo("https://github.com/pallets/itsdangerous")
print("README ?", a_un_readme(fichiers))

del fichiers["README.md"]
print("README ?", a_un_readme(fichiers))
print(generer_readme(fichiers))