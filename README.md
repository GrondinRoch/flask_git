# Projet Flask – Test

Petit projet d’apprentissage avec **Python 3.13**, **Flask**, **Jinja2**, **Bootstrap 5** et gestion de configuration via **.env** et `python-dotenv`.

Ce projet sert de base pour expérimenter Flask, Git, GitHub et une structure propre de templates avec héritage.

---

## 🚀 Fonctionnalités

- Page d’accueil (`/`)
- Page About (`/about`)
- Page À propos (`/apropos`)
- Templates Jinja avec héritage (`base/base.html`)
- Intégration Bootstrap 5 (CDN)
- Footer global
- Configuration centralisée (`config.py`)
- Variables d’environnement via `.env`
- Structure propre pour évoluer vers un vrai projet

---

## 📁 Structure du projet

test/
│── app.py
│── config.py
│── .env
│── requirements.txt
│── templates/
│     ├── base/
│     │     └── base.html
│     ├── index.html
│     ├── about.html
│     └── apropos.html
│── static/
└── css/
└── style.css


---

## 🛠️ Installation & exécution

### 1. Cloner le projet

```bash
git clone https://github.com/<ton-pseudo>/test.git
cd test

### 2.Créer un environnement virtuel
sous linux:

python3.13 -m venv .venv
source .venv/bin/activate

ou sous windows:
python3.13 -m venv .venv
 .venv/scripts/activate


### 3. Installer les dependances
pip install -r requirements.txt

### 4. lancer l'application
python app.py
