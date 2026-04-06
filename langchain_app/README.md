# LangChain Application

Application LangChain pour interagir avec les modèles GPT d'OpenAI.

## 📋 Prérequis

- Python 3.8+
- Compte OpenAI avec clé API
- Pip (gestionnaire de paquets Python)

## 🚀 Installation

### 1. Installer les dépendances

```bash
pip install -r ../requirements.txt
```

### 2. Configurer les variables d'environnement

Créez un fichier `.env` à la racine du projet:

```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxx
```

Ou définissez la variable d'environnement directement:

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxx"
```

**Linux/Mac:**
```bash
export OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxxxxxxxx"
```

## 🏃 Lancer l'application

```bash
python langchain_app/app.py
```

## 📝 Utilisation

### Exemple basique

```python
import os
from langchain_core.messages import HumanMessage
from langchain_openai.chat_models import ChatOpenAI

# Initialiser le model
api_key = os.getenv("OPENAI_API_KEY")
chat = ChatOpenAI(model="gpt-4o-mini", openai_api_key=api_key)

# Créer un message
messages = [[HumanMessage(content="Explique FastAPI simplement en français.")]]

# Générer une réponse
result = chat.generate(messages)
text = result.generations[0][0].text
print(text)
```

## 🔧 Modèles disponibles

### GPT-4
- `gpt-4` - Modèle GPT-4 complet
- `gpt-4-turbo` - Version turbo plus rapide
- `gpt-4o` - Optimisé pour les performances

### GPT-3.5
- `gpt-3.5-turbo` - Modèle léger et rapide
- `gpt-4o-mini` - Version mini optimisée (utilisé par défaut)

## 💡 Cas d'usage

### 1. Répondre à des questions

```python
from langchain_core.messages import HumanMessage
from langchain_openai.chat_models import ChatOpenAI

chat = ChatOpenAI(model="gpt-4o-mini")

messages = [[HumanMessage(content="Qu'est-ce que Python?")]]
result = chat.generate(messages)
print(result.generations[0][0].text)
```

### 2. Traduction

```python
messages = [[HumanMessage(content="Traduis 'Hello World' en français")]]
result = chat.generate(messages)
print(result.generations[0][0].text)
```

### 3. Résumé de texte

```python
texte = "Lorem ipsum dolor sit amet..."
prompt = f"Résume ce texte en 3 points:\n\n{texte}"
messages = [[HumanMessage(content=prompt)]]
result = chat.generate(messages)
print(result.generations[0][0].text)
```

### 4. Génération de code

```python
messages = [[HumanMessage(content="Écris une fonction Python pour calculer la fibonacci")]]
result = chat.generate(messages)
print(result.generations[0][0].text)
```

## 🔄 Conversation multi-tours

```python
from langchain_core.messages import HumanMessage, AIMessage

messages = [
    HumanMessage(content="Qui a inventé Python?"),
    AIMessage(content="Guido van Rossum a créé Python en 1991."),
    HumanMessage(content="Quand exactement?")
]

chat = ChatOpenAI(model="gpt-4o-mini")
result = chat.invoke(messages)
print(result.content)
```

## 📊 Configuration des paramètres

```python
chat = ChatOpenAI(
    model="gpt-4o-mini",
    openai_api_key=api_key,
    temperature=0.7,           # 0-2: Créativité (0=déterministe, 2=créatif)
    max_tokens=500,            # Nombre max de tokens à générer
    top_p=0.9,                 # Diversité (nucleus sampling)
)
```

## 🛡️ Gestion des erreurs

```python
try:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY non définie")
    
    chat = ChatOpenAI(model="gpt-4o-mini", openai_api_key=api_key)
    messages = [[HumanMessage(content="Bonjour")]]
    result = chat.generate(messages)
    print(result.generations[0][0].text)
    
except RuntimeError as e:
    print(f"Erreur: {e}")
except Exception as e:
    print(f"Erreur inattendue: {e}")
```

## 📁 Structure des fichiers

```
langchain_app/
├── __init__.py
├── app.py       # Application LangChain
└── README.md
```

## 💰 Coûts

Les requêtes à OpenAI sont facturées selon l'utilisation. Consultez les prix sur:
https://openai.com/pricing

## 🔗 Ressources

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [OpenAI Chat Completions](https://platform.openai.com/docs/guides/gpt)
- [LangChain OpenAI Integration](https://python.langchain.com/docs/integrations/llms/openai)

## ✅ Points clés à vérifier

- [x] LangChain installé
- [x] Clé API OpenAI configurée
- [x] Connexion à l'API validée
- [x] Génération de texte fonctionnelle

## 🚨 Erreurs courantes

### `RuntimeError: OPENAI_API_KEY not found`
- Vérifiez que la variable d'environnement est définie
- Créez le fichier `.env` avec votre clé API

### `AuthenticationError: Invalid authentication`
- Vérifiez que votre clé API est correcte
- Vérifiez que votre compte OpenAI est actif

### `RateLimitError`
- Attendez avant de refaire une requête
- Déployez une stratégie d'attente exponentielle
