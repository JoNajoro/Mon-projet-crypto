# add_user.py
import urllib.parse
from pymongo import MongoClient
import bcrypt

# --- Remplace ces valeurs par les tiennes ---
mongo_user = urllib.parse.quote_plus("joelsonnajoro1_db_user")
mongo_pass = urllib.parse.quote_plus("TonMotDePasse123!")   # <-- ton mot de passe Atlas réel
cluster = "cluster0.hm4wary.mongodb.net"
database = "dren_db"
# ------------------------------------------

uri = f"mongodb+srv://{mongo_user}:{mongo_pass}@{cluster}/{database}?retryWrites=true&w=majority"
client = MongoClient(uri)
db = client[database]
users = db['users']

# données du nouvel utilisateur à créer
username_to_create = "admin"         # change si tu veux
password_plain = "4321"              # mot de passe en clair initial (change pour production)

# Vérifier si l'utilisateur existe déjà
if users.find_one({"username": username_to_create}):
    print(f"L'utilisateur '{username_to_create}' existe déjà.")
else:
    # hacher le mot de passe
    hashed = bcrypt.hashpw(password_plain.encode('utf-8'), bcrypt.gensalt())
    doc = {
        "username": username_to_create,
        "password": hashed.decode('utf-8'),   # stocker le hash en string
        "role": "Utilisateur"
    }
    users.insert_one(doc)
    print(f"Utilisateur '{username_to_create}' créé avec succès.")
