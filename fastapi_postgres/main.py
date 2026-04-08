import sys
import os
from pathlib import Path

# Ajouter le répertoire parent au path
sys.path.insert(0, str(Path(__file__).parent.parent))

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from fastapi_postgres.database import SessionLocal, engine
from fastapi_postgres.models import Base, User

# Créer les tables (avec gestion d'erreur)
try:
    Base.metadata.create_all(bind=engine)
    print("✅ Tables créées avec succès")
except Exception as e:
    print(f"⚠️  Impossible de créer les tables: {e}")
    print("L'application continuera sans créer les tables automatiquement")

app = FastAPI(
    title="FastAPI + PostgreSQL TP",
    description="API CRUD pour les utilisateurs",
    version="1.0.0"
)

# Dépendance pour obtenir la session DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def startup_event():
    """Événement au démarrage de l'application"""
    print("✅ Application démarrée")
    Base.metadata.create_all(bind=engine)

@app.get("/", tags=["Root"])
def read_root():
    """Point d'entrée racine"""
    return {
        "message": "Bienvenue sur l'API FastAPI",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health", tags=["Health"])
def health_check():
    """Vérifier la santé de l'application"""
    return {"status": "✅ Healthy"}

@app.post("/users/", tags=["Users"])
def create_user(name: str, email: str, db: Session = Depends(get_db)):
    """Créer un nouvel utilisateur"""
    # Vérifier si l'email existe déjà
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email déjà utilisé")
    
    user = User(name=name, email=email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {
        "message": "Utilisateur créé avec succès",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
    }

@app.get("/users/", tags=["Users"])
def get_users(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """Récupérer tous les utilisateurs"""
    users = db.query(User).offset(skip).limit(limit).all()
    return {
        "total": len(users),
        "users": users
    }

@app.get("/users/{user_id}", tags=["Users"])
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Récupérer un utilisateur par ID"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    return user

@app.put("/users/{user_id}", tags=["Users"])
def update_user(user_id: int, name: str, email: str, db: Session = Depends(get_db)):
    """Mettre à jour un utilisateur"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    
    user.name = name
    user.email = email
    db.commit()
    db.refresh(user)
    return {
        "message": "Utilisateur mis à jour",
        "user": user
    }

@app.delete("/users/{user_id}", tags=["Users"])
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """Supprimer un utilisateur"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    
    db.delete(user)
    db.commit()
    return {"message": "Utilisateur supprimé"}
