# Crawl4AI

Crawler web performant utilisant Crawl4AI pour l'extraction de contenu avec support async.

## 📋 Prérequis

- Python 3.8+
- Pip (gestionnaire de paquets Python)
- Playwright (installé automatiquement avec crawl4ai)

## 🚀 Installation

### 1. Installer les dépendances

```bash
pip install -r ../requirements.txt
```

### 2. Installer les navigateurs Playwright

Crawl4AI utilise Playwright pour naviguer les sites. Installez les navigateurs:

```bash
playwright install
```

Ou installez un navigateur spécifique:

```bash
playwright install chromium
```

## 🏃 Lancer le crawler

```bash
python crawl4ai/crawler.py
```

## 📝 Utilisation

### Exemple basique asynchrone

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    crawler = AsyncWebCrawler()
    try:
        result = await crawler.arun("https://example.com")
        print(result)
    except Exception as e:
        print(f"Erreur: {e}")

if __name__ == "__main__":
    asyncio.run(main())
```

### Extraction de contenu spécifique

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def scrape_articles():
    crawler = AsyncWebCrawler()
    result = await crawler.arun(
        "https://example.com/articles",
        config={
            "word_count_threshold": 10,
            "screenshot": False,
            "parse_blocks": True,
        }
    )
    return result

asyncio.run(scrape_articles())
```

## ⚙️ Configuration

### Paramètres courants

```python
config = {
    "word_count_threshold": 10,        # Seuil minimum de mots par bloc
    "screenshot": False,               # Capturer une capture d'écran
    "parse_blocks": True,              # Analyser les blocs de contenu
    "cache_mode": "bypass",            # bypass, cached, write
    "markdown_generation_mode": "llm", # Mode pour générer le markdown
}
```

### Modes de cache

- `bypass` - Pas de cache
- `cached` - Utiliser le cache si disponible
- `write` - Écrire en cache

## 🔍 Extraction de markdown

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def crawl_with_markdown():
    crawler = AsyncWebCrawler()
    result = await crawler.arun(
        "https://example.com",
        config={
            "markdown_generation_mode": "llm",
            "parse_blocks": True,
        }
    )
    print(result.markdown)
```

## 📊 Résultats du crawl

```python
# Structure du résultat
result.url                    # URL crawlée
result.html                   # Contenu HTML brut
result.markdown               # Contenu en markdown
result.cleaned_html           # HTML nettoyé
result.media["images"]        # Images extraites
result.media["links"]         # Liens extraits
result.metadata               # Métadonnées (titre, description)
```

## 🚀 Crawling multiple asynchrone

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def crawl_multiple_urls(urls):
    crawler = AsyncWebCrawler()
    tasks = [crawler.arun(url) for url in urls]
    results = await asyncio.gather(*tasks)
    return results

urls = [
    "https://example.com/page1",
    "https://example.com/page2",
    "https://example.com/page3",
]

results = asyncio.run(crawl_multiple_urls(urls))
```

## 🛡️ Gestion des erreurs

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def safe_crawl(url):
    crawler = AsyncWebCrawler()
    try:
        result = await crawler.arun(url, timeout=30)
        if result:
            print(f"✓ Crawlé: {url}")
            return result
        else:
            print(f"✗ Résultat vide: {url}")
    except asyncio.TimeoutError:
        print(f"✗ Timeout: {url}")
    except Exception as e:
        print(f"✗ Erreur pour {url}: {e}")
    return None

asyncio.run(safe_crawl("https://example.com"))
```

## 📈 Performances

### Tips d'optimisation

1. **Crawling parallèle** - Utilisez `asyncio.gather()` pour crawler plusieurs URLs
2. **Lazy loading** - Activez le JS rendering seulement si nécessaire
3. **Caching** - Utilisez le mode cache pour éviter les re-crawls
4. **Timeouts** - Définissez des timeouts appropriés

### Exemple optimisé

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def optimized_crawl():
    crawler = AsyncWebCrawler()
    
    urls = [
        "https://example.com/page1",
        "https://example.com/page2",
        "https://example.com/page3",
    ]
    
    tasks = []
    for url in urls:
        task = crawler.arun(
            url,
            config={"cache_mode": "cached"},
            timeout=20
        )
        tasks.append(task)
    
    results = await asyncio.gather(*tasks, return_exceptions=True)
    return results

asyncio.run(optimized_crawl())
```

## 📁 Structure des fichiers

```
crawl4ai/
├── __init__.py
├── crawler.py   # Crawler principal
└── README.md
```

## 🔗 Ressources

- [Crawl4AI Documentation](https://crawl4ai.com/)
- [Playwright Documentation](https://playwright.dev/)
- [AsyncIO Documentation](https://docs.python.org/3/library/asyncio.html)

## ✅ Points clés à vérifier

- [x] Crawl4AI installé
- [x] Navigateurs Playwright installés
- [x] Crawling asynchrone fonctionnel
- [x] Extraction de contenu operational

## 🚨 Erreurs courantes

### `playwright install failed`
```bash
# Solution: Réinstallez Playwright
pip install --upgrade playwright
playwright install
```

### `Error: Browser is not installed`
```bash
# Solution: Installez les navigateurs
playwright install chromium
```

### `Timeout`
```python
result = await crawler.arun(url, timeout=60)  # Augmentez le timeout
```

## 🌐 Alternatives

Pour des besoins différents, découvrez :
- [Selenium](https://www.selenium.dev/) - Automatisation de navigateur
- [Beautiful Soup](../web_scraping/) - Parsing HTML simple
- [Scrapy](https://scrapy.org/) - Framework de scraping complet
