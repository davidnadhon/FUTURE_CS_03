# Internship Task 3: CyberSentinel Vault - Secure AES Web Encryption
**Organization:** Future Interns  
**Intern:** NADHON AZO KOKOU DAVID  
**ID:** FIT/DEC25/CS5454  
**Role:** Security Developer

---

## 🛡️ Project Overview
**CyberSentinel Vault** is a professional-grade web application designed to ensure data confidentiality. It allows users to encrypt and decrypt sensitive files (documents, images, PDFs) using the **AES-256 (Advanced Encryption Standard)** algorithm. 

This project follows a modular architecture, separating the core cryptographic logic from the web interface, ensuring clean code and easy maintenance.

## 🚀 Key Features
- **Modern UI:** Responsive "Dark/Light" interface built with Flask and Tailwind CSS.
- **Drag & Drop:** Streamlined file selection for better user experience.
- **Automated Key Management:** The system automatically generates and manages the `secret.key` file.
- **Secure Storage (Vault):** A dedicated folder to store and list all processed files.
- **Modular Design:** Clean separation between the security engine (`crypto_logic.py`) and the web server (`app.py`).

## 🛠️ Technical Stack
- **Backend:** Python 3.12+
- **Framework:** Flask
- **Encryption:** Cryptography (Fernet/AES-256)
- **Frontend:** HTML5, JavaScript, Tailwind CSS

---

## ⚙️ Installation & Setup (How to run)

Follow these steps to set up the project on your local machine:

### 1. Clone the repository
```bash
git clone https://github.com/Davidnadhon/FUTURE_CS_03.git
cd FUTURE_CS_03
```

### 2. Create a Virtual Environment
It is recommended to use a virtual environment to keep dependencies isolated.
```bash
# Windows
python -m venv .venv

# Activate the environment
.venv\Scripts\activate
```

### 3. Install Dependencies
Install the required libraries using the requirements file:
```bash
pip install flask cryptography
```

### 4. Run the Application
Launch the Flask server:
```bash
python app.py

Open your browser and go to: http://127.0.0.1:5000
```
## 📂 Project Structure

```
     TACHE_3/
    ├── app.py
    ├── crypto_logic.py
    ├── secret.key
    ├── vault/ (Dossier où seront stockés les fichiers cryptés)
    └── templates/
        └── index.html
```

- **app.py :** The Flask server and route management.

- **crypto_logic.py :** The core AES encryption engine.

- **templates/index.html :** The modern web interface.

- **vault/ :** Directory where encrypted/decrypted files are stored.

- **secret.key :** Generated automatically on the first run.


## 📸 Screenshots


Main Interface:
![alt text](./Screenshots/UI_Design.png)

Encryption Process:
![alt text](./Screenshots/Encryption_Proof.png)

This project was developed as part of the Cybersecurity Fellowship at Future Interns.

---
## Auteur

DAVID NADHON
Stagiaire en cybersécurité
Projet réalisé en janvier 2026
