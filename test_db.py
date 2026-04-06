from database import engine

try:
    conn = engine.connect()
    print("Connexion réussie ✅")
    conn.close()
except Exception as e:
    print("Erreur ❌", e)