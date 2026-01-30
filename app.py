import os
from flask import Flask, render_template, request, send_from_directory, redirect, url_for
from crypto_logic import CyberCrypto

app = Flask(__name__)
app.config['VAULT'] = 'vault'
# Instance de notre moteur de cryptage
crypto = CyberCrypto()

# Créer le dossier vault s'il n'existe pas
if not os.path.exists(app.config['VAULT']):
    os.makedirs(app.config['VAULT'])


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files.get("file") # Récupère le fichier envoyé
        action = request.form.get("action") # 'encrypt' ou 'decrypt'

        if file:
            data = file.read()
            try:
                processed_data = crypto.process_file(data, action)
                # On préfixe le nom pour savoir ce que c'est
                prefix = "LOCKED_" if action == "encrypt" else "UNLOCKED_"
                filename = prefix + file.filename

                # Sauvegarde dans le coffre-fort (vault)
                save_path = os.path.join(app.config['VAULT'], filename)
                with open(save_path, "wb") as f:
                    f.write(processed_data)
            except Exception:
                pass  # Gérer l'erreur proprement ici si besoin

    # Lister les fichiers présents dans le coffre-fort
    files = os.listdir(app.config['VAULT'])
    return render_template("index.html", files=files)

# Scanne le dossier vault pour afficher la liste à droite de l'écran
@app.route("/download/<filename>")
def download(filename):
    return send_from_directory(app.config['VAULT'], filename)


if __name__ == "__main__":
    app.run(debug=True)