import asyncio

try:
    from crawl4ai import AsyncWebCrawler
except ImportError as exc:
    raise ImportError(
        "Le package crawl4ai n'est pas installé. Installez-le avec `pip install crawl4ai`."
    ) from exc

async def main():
    crawler = AsyncWebCrawler()
    try:
        result = await crawler.arun("https://example.com")
        print(result)
    except Exception as exc:
        print("Crawl4AI failed:", exc)
        print("Si les navigateurs Playwright manquent, exécutez : playwright install")
        raise

if __name__ == "__main__":
    asyncio.run(main())
