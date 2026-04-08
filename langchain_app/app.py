"""
Application LangChain pour interagir avec les modèles GPT
"""
import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai.chat_models import ChatOpenAI

# Charger les variables d'environnement
load_dotenv()

def get_api_key():
    """Récupérer la clé API OpenAI"""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  OPENAI_API_KEY non trouvée. Utilisation d'une clé de test (remplacez par votre vraie clé)")
        api_key = "sk-test-key-replace-with-real-key"  # Clé de test
    return api_key

def create_chat_model(api_key: str, model: str = "gpt-4o-mini", temperature: float = 0.7):
    """Créer un modèle de chat"""
    return ChatOpenAI(
        model=model,
        openai_api_key=api_key,
        temperature=temperature
    )

def simple_chat(chat_model: ChatOpenAI, prompt: str):
    """Chat simple sans contexte"""
    messages = [[HumanMessage(content=prompt)]]
    result = chat_model.generate(messages)
    return result.generations[0][0].text

def contextual_chat(chat_model: ChatOpenAI, system_prompt: str, user_prompt: str):
    """Chat avec contexte système"""
    messages = [
        [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
    ]
    result = chat_model.generate(messages)
    return result.generations[0][0].text

def main():
    """Fonction principale"""
    print("🤖 Application LangChain + OpenAI")
    print("-" * 50)
    
    try:
        # Obtenir la clé API
        api_key = get_api_key()
        print("✅ Clé API trouvée")
        
        # Créer le modèle de chat
        chat = create_chat_model(api_key)
        print("✅ Modèle ChatGPT initialisé (gpt-4o-mini)")
        
        # Exemple 1: Chat simple
        print("\n📝 Exemple 1: Chat Simple")
        print("-" * 50)
        prompt = "Explique FastAPI simplement en français en 3 lignes."
        print(f"❓ Question: {prompt}\n")
        response = simple_chat(chat, prompt)
        print(f"🤖 Réponse:\n{response}\n")
        
        # Exemple 2: Chat contextuel
        print("\n📝 Exemple 2: Chat Contextuel")
        print("-" * 50)
        system_prompt = "Tu es un expert en Python et tu expliques les concepts de manière pédagogique."
        user_prompt = "C'est quoi un décorateur en Python?"
        print(f"👤 Contexte: {system_prompt}")
        print(f"❓ Question: {user_prompt}\n")
        response = contextual_chat(chat, system_prompt, user_prompt)
        print(f"🤖 Réponse:\n{response}\n")
        
        # Exemple 3: Traduction
        print("\n📝 Exemple 3: Traduction")
        print("-" * 50)
        prompt = "Traduis 'Hello World, how are you?' en français"
        print(f"❓ Question: {prompt}\n")
        response = simple_chat(chat, prompt)
        print(f"🤖 Réponse: {response}\n")
        
        print("✅ Tous les exemples ont fonctionné!")
        
    except RuntimeError as e:
        print(f"❌ Erreur: {e}")
        exit(1)
    except Exception as e:
        print(f"❌ Erreur inattendue: {e}")
        exit(1)

if __name__ == "__main__":
    main()
