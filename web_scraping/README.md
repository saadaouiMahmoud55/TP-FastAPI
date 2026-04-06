# Web Scraping

Outil de web scraping utilisant BeautifulSoup4 pour extraire et traiter le contenu HTML.

## 📋 Prérequis

- Python 3.8+
- Pip (gestionnaire de paquets Python)

## 🚀 Installation

### Installer les dépendances

```bash
pip install -r ../requirements.txt
```

Les principales bibliothèques utilisées:
- `requests` - Pour faire des requêtes HTTP
- `beautifulsoup4` - Pour parser et naviguer le HTML
- `lxml` - Parser HTML performant (optionnel)

## 🏃 Lancer le scraper

```bash
python web_scraping/scraper.py
```

## 📝 Utilisation

### Scraper basique

```python
import requests
from bs4 import BeautifulSoup

# Télécharger la page
response = requests.get("https://example.com", timeout=15)

# Parser le HTML
soup = BeautifulSoup(response.text, "html.parser")

# Extraire des éléments
titles = soup.find_all("h2")
for title in titles:
    print(title.text)
```

### Avec gestion des erreurs

```python
import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

def get_request_session():
    session = requests.Session()
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

session = get_request_session()
response = session.get("https://example.com", timeout=10)
soup = BeautifulSoup(response.text, "html.parser")
```

## 📚 Sélecteurs CSS courants

```python
# Par tag
soup.find("p")
soup.find_all("div")

# Par classe
soup.find(class_="container")
soup.find_all(class_="item")

# Par ID
soup.find(id="header")

# Par attribut
soup.find_all("a", href=True)

# Sélecteur CSS
soup.select("div.container > p")
soup.select_one(".title")
```

## 🔍 Exemple complet

```python
import requests
from bs4 import BeautifulSoup
import csv

url = "https://example.com"
response = requests.get(url, timeout=15)
soup = BeautifulSoup(response.text, "html.parser")

# Extraire les données
data = []
for item in soup.find_all("div", class_="product"):
    title = item.find("h2").text.strip()
    price = item.find("span", class_="price").text.strip()
    data.append({"title": title, "price": price})

# Sauvegarder en CSV
with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "price"])
    writer.writeheader()
    writer.writerows(data)
```

## ⚙️ Configuration avancée

### Headers personnalisés

```python
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
response = requests.get(url, headers=headers)
```

### Gestion des cookies

```python
session = requests.Session()
response = session.get(url)  # Les cookies sont automatiquement gérés
```

## 🛡️ Bonnes pratiques

1. **Respecter robots.txt** - Vérifiez les règles de scraping du site
2. **Limiter la fréquence** - Ajoutez des délais entre les requêtes
3. **User-Agent** - Utilisez un User-Agent réaliste
4. **Gestion des erreurs** - Gérez les timeouts et les erreurs réseau
5. **Termes de service** - Vérifiez les conditions d'utilisation du site

## 🚨 Limitations et considérations

- Certains sites bloquent le scraping
- Les sites JavaScript peuvent nécessiter Selenium ou Playwright
- Respectez la bande passante du serveur cible
- Certains sites peuvent nécessiter une authentification

## 📦 Alternatives pour JavaScript

Pour les sites qui utilisent JavaScript pour charger le contenu, considérez:

- [Selenium](https://www.selenium.dev/) - Automatisation de navigateur
- [Playwright](https://playwright.dev/) - Automatisation de navigateur moderne
- [Crawl4AI](../crawl4ai/) - Crawler optimisé dans ce projet

## 📁 Structure des fichiers

```
web_scraping/
├── __init__.py
├── scraper.py    # Scraper principal
└── README.md
```

## 💾 Fichiers de sortie

- `output.csv` - Données extraites en CSV
- `output.json` - Données extraites en JSON
- `output.xlsx` - Données extraites en Excel (nécessite openpyxl)

## 🔗 Ressources

- [BeautifulSoup Documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Requests Documentation](https://docs.python-requests.org/)
- [CSS Selectors Reference](https://www.w3schools.com/cssref/selectors.asp)
