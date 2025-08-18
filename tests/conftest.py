import asyncio
import pytest
from motor.motor_asyncio import AsyncIOMotorClient
from httpx import AsyncClient
from store.main import app
from store.database import db


@pytest.fixture(scope="session")
def event_loop():
    """Cria um event loop para toda a sessão de testes"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
async def test_database():
    """Fixture para banco de dados de teste"""
    # Conecta ao banco de teste
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    database = client.test_store_db
    
    # Configura o banco de dados para os testes
    db.client = client
    db.database = database
    
    yield database
    
    # Limpa o banco após os testes
    await client.drop_database("test_store_db")
    client.close()


@pytest.fixture
async def client(test_database):
    """Cliente HTTP para testes de integração"""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
async def clean_database(test_database):
    """Limpa o banco de dados antes de cada teste"""
    await test_database.products.delete_many({})
    yield test_database

