import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Charger les variables d'environnement
load_dotenv()

# Configuration de la base de données
DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:SaaMah@127.0.0.1:5433/tp_fastapi",
)

# Créer le moteur SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    echo=False,  # Mettre True pour voir les requêtes SQL
    pool_pre_ping=True,  # Vérifier la connexion avant l'utiliser
)

# Créer la session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
