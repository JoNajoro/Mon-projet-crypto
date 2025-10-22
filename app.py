from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
import urllib.parse
import bcrypt
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

# ---------------- MongoDB Atlas ----------------
# Remplace par ton vrai mot de passe Atlas
mongo_user = urllib.parse.quote_plus("joelsonnajoro1_db_user")
mongo_pass = urllib.parse.quote_plus("TonMotDePasse123!")  # mot de passe réel

uri = f"mongodb+srv://{mongo_user}:{mongo_pass}@cluster0.hm4wary.mongodb.net/dren_db?retryWrites=true&w=majority"
client = MongoClient(uri)
db = client['dren_db']
users_collection = db['users']

# Test de connexion
try:
    client.admin.command('ping')
    print("Connexion réussie à MongoDB Atlas")
except Exception as e:
    print(f"Erreur de connexion : {e}")

# ---------------- Routes Flask ----------------
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username_input = request.form['username']
        password_input = request.form['password'].encode('utf-8')  # nécessaire pour bcrypt

        # Cherche l'utilisateur dans MongoDB
        user = users_collection.find_one({"username": username_input})
        if user:
            hashed_password = user['password'].encode('utf-8')  # mot de passe stocké haché
            if bcrypt.checkpw(password_input, hashed_password):
                return redirect(url_for('home'))  # connexion réussie
            else:
                error = "Mot de passe incorrect"
        else:
            error = "Identifiant inconnu"
    return render_template('login.html', error=error)

# ---------------- Lancer l'application ----------------

if __name__ == '__main__':
    app.run(debug=True)
