#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script de test complet du projet
"""
print("=" * 60)
print("TESTS DU PROJET FASTAPI + POSTGRESQL + WEB SCRAPING + LANGCHAIN + CRAWL4AI")
print("=" * 60)

# === TEST 1: Database ===
print("\n[1/5] TEST DATABASE")
print("-" * 60)
try:
    from sqlalchemy import text
    from fastapi_postgres.database import DATABASE_URL, engine
    print(f"✅ Import database OK")
    print(f"   DATABASE_URL: {DATABASE_URL}")
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print(f"✅ DB Connection OK: {result.scalar()}")
    except Exception as e:
        print(f"❌ DB Connection FAILED: {e}")
except Exception as e:
    print(f"❌ Import database FAILED: {e}")

# === TEST 2: FastAPI ===
print("\n[2/5] TEST FASTAPI")
print("-" * 60)
try:
    from fastapi_postgres.main import app
    routes_count = len(app.routes)
    print(f"✅ FastAPI import OK")
    print(f"   Routes count: {routes_count}")
except Exception as e:
    print(f"❌ FastAPI import FAILED: {e}")

# === TEST 3: Web Scraping ===
print("\n[3/5] TEST WEB SCRAPING")
print("-" * 60)
try:
    import web_scraping.scraper as scraper_module
    print(f"✅ Web scraping import OK")
    print(f"   Module: {scraper_module.__file__}")
except Exception as e:
    print(f"❌ Web scraping import FAILED: {e}")

# === TEST 4: Langchain ===
print("\n[4/5] TEST LANGCHAIN")
print("-" * 60)
try:
    from langchain_app.app import get_api_key, create_chat_model
    print(f"✅ Langchain import OK")
    api_key = get_api_key()
    print(f"   API Key status: {'✅ SET' if api_key and api_key.startswith('sk-') else '⚠️ TEST KEY'}")
except Exception as e:
    print(f"❌ Langchain import FAILED: {e}")

# === TEST 5: Crawl4AI ===
print("\n[5/5] TEST CRAWL4AI")
print("-" * 60)
try:
    from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
    print(f"✅ Crawl4AI import OK")
    print(f"   AsyncWebCrawler: Available")
    print(f"   CrawlerRunConfig: Available")
except Exception as e:
    print(f"❌ Crawl4AI import FAILED: {e}")

print("\n" + "=" * 60)
print("TESTS TERMINÉS")
print("=" * 60)#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script de test complet du projet
"""
print("=" * 60)
print("TESTS DU PROJET FASTAPI + POSTGRESQL + WEB SCRAPING + LANGCHAIN + CRAWL4AI")
print("=" * 60)

# === TEST 1: Database ===
print("\n[1/5] TEST DATABASE")
print("-" * 60)
try:
    from sqlalchemy import text
    from fastapi_postgres.database import DATABASE_URL, engine
    print(f"✅ Import database OK")
    print(f"   DATABASE_URL: {DATABASE_URL}")
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print(f"✅ DB Connection OK: {result.scalar()}")
    except Exception as e:
        print(f"❌ DB Connection FAILED: {e}")
except Exception as e:
    print(f"❌ Import database FAILED: {e}")

# === TEST 2: FastAPI ===
print("\n[2/5] TEST FASTAPI")
print("-" * 60)
try:
    from fastapi_postgres.main import app
    routes_count = len(app.routes)
    print(f"✅ FastAPI import OK")
    print(f"   Routes count: {routes_count}")
except Exception as e:
    print(f"❌ FastAPI import FAILED: {e}")

# === TEST 3: Web Scraping ===
print("\n[3/5] TEST WEB SCRAPING")
print("-" * 60)
try:
    import web_scraping.scraper as scraper_module
    print(f"✅ Web scraping import OK")
    print(f"   Module: {scraper_module.__file__}")
except Exception as e:
    print(f"❌ Web scraping import FAILED: {e}")

# === TEST 4: Langchain ===
print("\n[4/5] TEST LANGCHAIN")
print("-" * 60)
try:
    from langchain_app.app import get_api_key, create_chat_model
    print(f"✅ Langchain import OK")
    api_key = get_api_key()
    print(f"   API Key status: {'✅ SET' if api_key and api_key.startswith('sk-') else '⚠️ TEST KEY'}")
except Exception as e:
    print(f"❌ Langchain import FAILED: {e}")

# === TEST 5: Crawl4AI ===
print("\n[5/5] TEST CRAWL4AI")
print("-" * 60)
try:
    from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
    print(f"✅ Crawl4AI import OK")
    print(f"   AsyncWebCrawler: Available")
    print(f"   CrawlerRunConfig: Available")
except Exception as e:
    print(f"❌ Crawl4AI import FAILED: {e}")

print("\n" + "=" * 60)
print("TESTS TERMINÉS")
print("=" * 60)

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

load_dotenv()

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://<user>:<password>@127.0.0.1:5432/tp_fastapi",
)

engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)