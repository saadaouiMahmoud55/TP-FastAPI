import os

from langchain_core.messages import HumanMessage
from langchain_openai.chat_models import ChatOpenAI

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError(
        "OPENAI_API_KEY introuvable. Définissez la variable d'environnement avant d'exécuter ce script."
    )

chat = ChatOpenAI(model="gpt-4o-mini", openai_api_key=api_key)
messages = [[HumanMessage(content="Explique FastAPI simplement en français.")]]
result = chat.generate(messages)
text = result.generations[0][0].text
print(text)
