"""
Web Crawler asynchrone utilisant Crawl4AI
Support complet du JavaScript et extraction de contenu
"""
import asyncio
import json
from datetime import datetime

try:
    from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
except ImportError as exc:
    raise ImportError(
        "❌ Le package crawl4ai n'est pas installé.\n"
        "Installez-le avec: pip install crawl4ai\n"
        "Puis installez les navigateurs: playwright install"
    ) from exc

class Crawler:
    """Classe pour crawler des pages web"""
    
    def __init__(self):
        self.crawler = None
    
    async def __aenter__(self):
        self.crawler = AsyncWebCrawler()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.crawler:
            await self.crawler.close()
    
    async def crawl_page(self, url: str, timeout: int = 30):
        """Crawler une page web"""
        try:
            print(f"🌐 Crawling: {url}")
            config = CrawlerRunConfig(
                word_count_threshold=10,
                screenshot=False,
            )
            result = await self.crawler.arun(
                url,
                config=config
            )
            print(f"✅ Page crawlée avec succès")
            return result
        except asyncio.TimeoutError:
            print(f"⏱️  Timeout - Augmentez le timeout")
            return None
        except Exception as e:
            print(f"❌ Erreur lors du crawling: {e}")
            return None
    
    async def crawl_multiple(self, urls: list):
        """Crawler plusieurs pages en parallèle"""
        tasks = [self.crawl_page(url) for url in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return results
    
    def save_result(self, result, filename: str = None):
        """Sauvegarder le résultat en JSON"""
        if not result:
            return None
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"crawl_result_{timestamp}.json"
        
        data = {
            "url": result.url,
            "markdown_length": len(result.markdown) if result.markdown else 0,
            "html_length": len(result.html) if result.html else 0,
            "timestamp": datetime.now().isoformat(),
            "success": True
        }
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"💾 Résultat sauvegardé: {filename}")
        return filename

async def main():
    """Fonction principale"""
    print("🕷️  Web Crawler - Crawl4AI")
    print("-" * 50)
    
    async with Crawler() as crawler:
        # Exemple d'URLs à crawler
        urls = [
            "https://example.com",
        ]
        
        # Crawler une seule page
        print("\n📝 Crawling une page...")
        result = await crawler.crawl_page(urls[0], timeout=30)
        
        if result:
            print(f"\n📊 Résultats:")
            print(f"  URL: {result.url}")
            print(f"  Status: ✅ Succès")
            print(f"  Markdown length: {len(result.markdown) if result.markdown else 0} chars")
            print(f"  HTML length: {len(result.html) if result.html else 0} chars")
            
            # Sauvegarder le résultat
            crawler.save_result(result, "crawl_result.json")
            
            # Afficher un aperçu du markdown
            if result.markdown:
                preview = result.markdown[:500]
                print(f"\n📄 Aperçu du contenu (500 premiers caractères):\n")
                print(preview)
                print("...")
        
        print("\n✅ Crawling terminé!")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n⚙️  Crawling interrompu par l'utilisateur")
    except Exception as e:
        print(f"❌ Erreur: {e}")
        print("\n💡 Solution:")
        print("  1. Vérifiez que Crawl4AI est installé: pip install crawl4ai")
        print("  2. Installez les navigateurs: playwright install")
        print("  3. Vérifiez votre connexion internet")
