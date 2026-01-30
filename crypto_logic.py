# NOM & PERNON : NADHON DAVID
# BUT DU PROGRAMME :


# Importation des modules
import os
from cryptography.fernet import Fernet


class CyberCrypto:
    """
        Classe CyberCrypto : Un moteur de cryptographie symétrique sécurisé.

        Cette classe automatise la sécurisation des données en utilisant l'algorithme AES
        via la spécification Fernet. Elle gère de manière autonome le cycle de vie
        de la clé secrète pour garantir que l'utilisateur n'ait pas à manipuler
        de paramètres techniques complexes.
    """
    def __init__(self, key_path="secret.key"):
        self.key_path = key_path # Definition du chemin de la cle
        self._load_or_generate_key()

    # Automatisation : Si la clé n'existe pas, on la crée
    def _load_or_generate_key(self):
        if not os.path.exists(self.key_path):
            key = Fernet.generate_key()
            with open(self.key_path, "wb") as key_file:
                key_file.write(key)
    # Charge la clé en mémoire pour les futures opérations
        self.key = open(self.key_path, "rb").read()

    # Methode pour Transforme les données (Chiffrement ou Déchiffrement).
    def process_file(self, data, action):
        f = Fernet(self.key)
        return f.encrypt(data) if action == "encrypt" else f.decrypt(data)