# FastAPI + PostgreSQL

Application CRUD complète utilisant FastAPI et PostgreSQL avec SQLAlchemy ORM.

## 📋 Prérequis

- Python 3.8+
- PostgreSQL installé et en cours d'exécution
- Pip (gestionnaire de paquets Python)

## 🚀 Installation

### 1. Créer la base de données PostgreSQL

```bash
# Se connecter à PostgreSQL
psql -U postgres

# Créer la base de données
CREATE DATABASE tp_fastapi;

# Vérifier la création
\l
```

### 2. Installer les dépendances

```bash
pip install -r ../requirements.txt
```

### 3. Configuration

Modifier `database.py` si nécessaire pour ajuster la chaîne de connexion PostgreSQL:

```python
SQLALCHEMY_DATABASE_URL = "postgresql://username:password@localhost:5432/tp_fastapi"
```

## 🏃 Lancer l'application

```bash
cd fastapi_postgres
uvicorn main:app --reload
```

L'application sera disponible à: `http://localhost:8000`

## 📚 Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📝 Endpoints disponibles

### GET /
Retourne un message de bienvenue

**Response:**
```json
{
  "message": "Hello FastAPI"
}
```

### POST /users/
Crée un nouvel utilisateur

**Parameters:**
- `name` (string): Nom de l'utilisateur
- `email` (string): Email de l'utilisateur

**Response:**
```json
{
  "message": "User created",
  "user_id": 1
}
```

### GET /users/
Récupère tous les utilisateurs

**Response:**
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com"
  }
]
```

## 📁 Structure des fichiers

```
fastapi_postgres/
├── __init__.py
├── main.py          # Point d'entrée FastAPI
├── database.py      # Configuration de la base de données
├── models.py        # Modèles SQLAlchemy
└── README.md
```

## 🔗 Connexion à la base de données

### Via psql (ligne de commande)

```bash
psql -h 127.0.0.1 -U postgres -d tp_fastapi
```

### Via Python

```python
from fastapi_postgres.database import SessionLocal
db = SessionLocal()
users = db.query(User).all()
```

## 🐛 Dépannage

### Erreur: "could not connect to server"
- Vérifiez que PostgreSQL est en cours d'exécution
- Vérifiez les identifiants et le port

### Erreur: "database tp_fastapi does not exist"
- Créez la base de données via `CREATE DATABASE tp_fastapi;`

### Erreur: "password authentication failed"
- Vérifiez le mot de passe PostgreSQL dans `database.py`

## 📚 Ressources supplémentaires

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM Documentation](https://docs.sqlalchemy.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

## ✅ Points clés à vérifier

- [x] Application FastAPI fonctionnelle
- [x] Connexion PostgreSQL établie
- [x] Endpoints CRUD implémentés
- [x] Documentation Swagger disponible
