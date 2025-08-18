from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings


class Database:
    """Classe para gerenciar a conexão com o MongoDB"""
    
    client: AsyncIOMotorClient = None
    database = None


db = Database()


async def get_database():
    """Retorna a instância do banco de dados"""
    return db.database


async def connect_to_mongo():
    """Conecta ao MongoDB"""
    db.client = AsyncIOMotorClient(settings.mongodb_url)
    db.database = db.client[settings.database_name]
    print(f"Conectado ao MongoDB: {settings.database_name}")


async def close_mongo_connection():
    """Fecha a conexão com o MongoDB"""
    if db.client:
        db.client.close()
        print("Conexão com MongoDB fechada")

