import os
import requests
from dotenv import load_dotenv

# 1. Charger la variable HF_TOKEN depuis le fichier .env
load_dotenv()
token = os.getenv("HF_TOKEN")

# 2. Envoyer une requête simple de vérification à l'API Hugging Face
url = "https://huggingface.co/api/whoami-v2"
headers = {"Authorization": f"Bearer {token}"}

response = requests.get(url, headers=headers)

# 3. Afficher le résultat
if response.status_code == 200:
    infos = response.json()
    print("Token valide ! Connecté en tant que :", infos.get("name"))
else:
    print("Erreur d'authentification :", response.status_code, response.text)