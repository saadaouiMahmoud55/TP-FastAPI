"""
Web Scraper utilisant BeautifulSoup4
Extrait et traite le contenu HTML de sites web
"""
import requests
from bs4 import BeautifulSoup
import urllib3
import csv
from datetime import datetime

# Désactiver les avertissements SSL
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class WebScraper:
    """Classe pour scraper des pages web"""
    
    def __init__(self, timeout=15):
        self.timeout = timeout
        self.session = requests.Session()
    
    def scrape_page(self, url: str, verify_ssl=False):
        """Scraper une page web"""
        try:
            response = self.session.get(url, timeout=self.timeout, verify=verify_ssl)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            print(f"❌ Erreur lors du scraping de {url}: {e}")
            return None
    
    def parse_html(self, html: str):
        """Parser le contenu HTML"""
        if not html:
            return None
        return BeautifulSoup(html, "html.parser")
    
    def extract_titles(self, soup: BeautifulSoup):
        """Extraire les titres h2"""
        titles = soup.find_all("h2")
        return [t.text.strip() for t in titles]
    
    def extract_links(self, soup: BeautifulSoup):
        """Extraire tous les liens"""
        links = soup.find_all("a", href=True)
        return [{"text": link.text.strip(), "url": link["href"]} for link in links]
    
    def extract_paragraphs(self, soup: BeautifulSoup):
        """Extraire tous les paragraphes"""
        paragraphs = soup.find_all("p")
        return [p.text.strip() for p in paragraphs]

def main():
    """Fonction principale"""
    scraper = WebScraper()
    
    # URL d'exemple
    url = "https://example.com"
    
    print(f"🌐 Scraping de {url}...")
    
    # Scraper la page
    html = scraper.scrape_page(url)
    if not html:
        return
    
    # Parser le HTML
    soup = scraper.parse_html(html)
    if not soup:
        return
    
    # Extraire les données
    print("\n📝 Titres (h2):")
    titles = scraper.extract_titles(soup)
    for i, title in enumerate(titles, 1):
        print(f"  {i}. {title}")
    
    print("\n🔗 Liens:")
    links = scraper.extract_links(soup)
    for i, link in enumerate(links[:5], 1):  # Afficher les 5 premiers
        print(f"  {i}. {link['text']} -> {link['url']}")
    
    print("\n📄 Paragraphes:")
    paragraphs = scraper.extract_paragraphs(soup)
    for i, para in enumerate(paragraphs[:3], 1):  # Afficher les 3 premiers
        print(f"  {i}. {para[:100]}...")
    
    print("\n✅ Scraping terminé!")

if __name__ == "__main__":
    main()
