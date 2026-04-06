# Advanced Python TPs - 4 Modules Pratiques

📚 **Travaux Pratiques Avancés en Python** : Suite complète de projets couvrant FastAPI, Web Scraping, LangChain et Crawl4AI.

## 📁 Structure du Projet

Ce dépôt contient 4 travaux pratiques indépendants, chacun dans son propre dossier:

```
├── fastapi_postgres/      # API REST avec FastAPI et PostgreSQL
├── web_scraping/          # Web Scraping avec BeautifulSoup
├── langchain_app/         # Intégration LangChain + OpenAI
├── crawl4ai/              # Web Crawler asynchrone
└── README.md              # Ce fichier
```

## 🚀 Guide de Démarrage Rapide

### 1️⃣ Préparation de l'environnement

**Windows (PowerShell):**
```powershell
# Créer un environnement virtuel
python -m venv .venv

# Activer l'environnement
.\.venv\Scripts\Activate.ps1

# Installer toutes les dépendances
pip install -r requirements.txt
```

**Linux/Mac:**
```bash
# Créer un environnement virtuel
python -m venv .venv

# Activer l'environnement
source .venv/bin/activate

# Installer toutes les dépendances
pip install -r requirements.txt
```

### 2️⃣ Configuration PostgreSQL (pour FastAPI)

```bash
# Se connecter à PostgreSQL
psql -U postgres

# Créer la base de données
CREATE DATABASE tp_fastapi;
```

### 3️⃣ Configuration OpenAI (pour LangChain)

Créez un fichier `.env` à la racine du projet:
```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxx
```

### 4️⃣ Installer les navigateurs (pour Crawl4AI)

```bash
playwright install
```

## 📚 Modules Disponibles

### 1. 🚀 FastAPI + PostgreSQL
Construisez une API REST complète avec Base de Données relationnelle.

```bash
cd fastapi_postgres
uvicorn main:app --reload
# Accédez à http://localhost:8000/docs
```

**Contenu:**
- Modèles SQLAlchemy avec ORM
- Endpoints CRUD complets
- Documentation Swagger/OpenAPI
- Gestion de la base de données

📖 [Documentation FastAPI](./fastapi_postgres/README.md)

---

### 2. 🌐 Web Scraping
Extraire et traiter le contenu web avec BeautifulSoup4.

```bash
python web_scraping/scraper.py
```

**Contenu:**
- Requêtes HTTP avec requests
- Parsing HTML et extraction CSS
- Gestion des erreurs et timeouts
- Gestion des sessions et cookies

📖 [Documentation Web Scraping](./web_scraping/README.md)

---

### 3. 🤖 LangChain + OpenAI
Intégration avec modèles de langue GPT pour générer du contenu.

```bash
python langchain_app/app.py
```

**Contenu:**
- Intégration ChatOpenAI
- Messages et conversations
- Génération de texte
- Configuration des modèles

📖 [Documentation LangChain](./langchain_app/README.md)

---

### 4. 🕷️ Crawl4AI
Web crawler performant avec support complet du JavaScript.

```bash
python crawl4ai/crawler.py
```

**Contenu:**
- Crawling asynchrone
- Extraction de contenu HTML/Markdown
- Support JavaScript via Playwright
- Crawling multiple parallèle

📖 [Documentation Crawl4AI](./crawl4ai/README.md)

## 📋 Prérequis Globaux

- **Python:** 3.8+
- **PostgreSQL:** 12+ (pour FastAPI)
- **OpenAI API Key** (pour LangChain)
- **Npm/Node:** (pour Playwright)

## 📦 Dépendances Principales

```text
fastapi              # Framework web
uvicorn              # Serveur ASGI
psycopg2-binary      # Driver PostgreSQL
sqlalchemy           # ORM Python
beautifulsoup4       # Parsing HTML
langchain            # Framework LLM
langchain-openai     # Intégration OpenAI
openai               # API OpenAI
crawl4ai             # Web crawler
playwright           # Automatisation navigateur
requests             # Requêtes HTTP
```

Installez tout avec: `pip install -r requirements.txt`

## 🎯 Cas d'Usage

| Module | Utilisation |
|--------|-----------|
| **FastAPI + PostgreSQL** | APIs REST, applications web backend, CRUD opérations |
| **Web Scraping** | Extraction de données, monitoring de contenu, collecte d'info |
| **LangChain** | Chatbots, génération de texte, analyse de contenu, traduction |
| **Crawl4AI** | Indexation web, extraction dynamique, crawling SEO |

## 🔧 Commandes Utiles

### Développement

```bash
# Lancer FastAPI en mode développement
cd fastapi_postgres && uvicorn main:app --reload

# Tester le scraper web
python web_scraping/scraper.py

# Exécuter l'app LangChain
python langchain_app/app.py

# Crawler un site
python crawl4ai/crawler.py
```

### Maintenance

```bash
# Mettre à jour les dépendances
pip install -r requirements.txt --upgrade

# Vérifier les packages installés
pip list

# Générer requirements.txt
pip freeze > requirements.txt
```

## 📚 Ressources d'Apprentissage

- **FastAPI:** https://fastapi.tiangolo.com/
- **SQLAlchemy:** https://docs.sqlalchemy.org/
- **BeautifulSoup:** https://www.crummy.com/software/BeautifulSoup/bs4/doc/
- **LangChain:** https://python.langchain.com/
- **Crawl4AI:** https://crawl4ai.com/
- **PostgreSQL:** https://www.postgresql.org/docs/

## 🐛 Dépannage

### Erreur de connexion PostgreSQL
- Vérifiez que PostgreSQL est en cours d'exécution
- Vérifiez les identifiants dans `fastapi_postgres/database.py`

### Erreur OPENAI_API_KEY
- Créez ou mettez à jour le fichier `.env`
- Ou définissez la variable d'environnement

### Playwright non installé
```bash
playwright install
```

### Port 8000 déjà utilisé
```bash
# Utiliser un autre port
uvicorn main:app --port 8001
```

## ✅ Checklist de Validation

- [ ] Environnement virtuel créé et activé
- [ ] Dépendances installées (`pip install -r requirements.txt`)
- [ ] PostgreSQL installé et base de données créée
- [ ] Clé OpenAI configurée dans `.env`
- [ ] Navigateurs Playwright installés (`playwright install`)
- [ ] FastAPI démarre sans erreurs (`uvicorn main:app --reload`)
- [ ] Web scraper fonctionne
- [ ] LangChain se connecte à OpenAI
- [ ] Crawl4AI crawle les pages sans erreurs

## 📝 Notes Importantes

1. **Sécurité**: Ne commitez jamais votre `.env` avec les clés API
2. **Performance**: Utilisez les configurations recommandées pour chaque module
3. **Environnement**: Les scripts supposent un environnement virtuel activé
4. **Versions**: Testés avec Python 3.8-3.11

## 🤝 Contribution

Pour ajouter des améliorations ou corriger des bugs:
1. Créez une branche feature
2. Faites vos modifications
3. Testez vos changements
4. Soumettez une Pull Request

## 📄 Licence

Ce projet est fourni à des fins éducatives.

---

**Besoin d'aide ?** Consultez le README.md de chaque module pour des détails spécifiques.

**Dernier mise à jour:** Avril 2026

### LangChain

- Configurer la variable d'environnement `OPENAI_API_KEY`

```bash
setx OPENAI_API_KEY "votre_cle_api"
# pour PowerShell, utilisez $env:OPENAI_API_KEY="votre_cle_api"
```

```bash
python langchain_app/app.py
```

### Crawl4AI

- Installer les dépendances puis télécharger les navigateurs Playwright :

```bash
pip install -r requirements.txt
playwright install
```

```bash
python crawl4ai/crawler.py
```
