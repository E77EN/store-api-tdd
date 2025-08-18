from datetime import datetime
from decimal import Decimal
from typing import List, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo.errors import DuplicateKeyError, PyMongoError

from ..schemas.product import ProductCreate, ProductUpdate, ProductInDB
from ..exceptions.product import (
    ProductNotFound,
    ProductInsertionError,
    ProductUpdateError,
    ProductDeletionError
)


class ProductUseCase:
    """Use cases para produtos"""
    
    def __init__(self, database: AsyncIOMotorDatabase):
        self.database = database
        self.collection = database.products
    
    async def create_product(self, product_data: ProductCreate) -> ProductInDB:
        """Cria um novo produto"""
        try:
            now = datetime.utcnow()
            product_dict = product_data.model_dump()
            product_dict.update({
                "created_at": now,
                "updated_at": now
            })
            
            result = await self.collection.insert_one(product_dict)
            
            if not result.inserted_id:
                raise ProductInsertionError("Falha ao inserir produto")
            
            created_product = await self.collection.find_one({"_id": result.inserted_id})
            created_product["_id"] = str(created_product["_id"])
            
            return ProductInDB(**created_product)
            
        except DuplicateKeyError:
            raise ProductInsertionError("Produto já existe")
        except PyMongoError as e:
            raise ProductInsertionError(f"Erro no banco de dados: {str(e)}")
    
    async def get_product_by_id(self, product_id: str) -> ProductInDB:
        """Busca um produto por ID"""
        try:
            object_id = ObjectId(product_id)
        except Exception:
            raise ProductNotFound(product_id)
        
        product = await self.collection.find_one({"_id": object_id})
        
        if not product:
            raise ProductNotFound(product_id)
        
        product["_id"] = str(product["_id"])
        return ProductInDB(**product)
    
    async def get_products(
        self, 
        skip: int = 0, 
        limit: int = 100,
        min_price: Optional[Decimal] = None,
        max_price: Optional[Decimal] = None
    ) -> List[ProductInDB]:
        """Lista produtos com filtros opcionais"""
        filter_query = {}
        
        # Filtro de preço
        if min_price is not None or max_price is not None:
            price_filter = {}
            if min_price is not None:
                price_filter["$gte"] = float(min_price)
            if max_price is not None:
                price_filter["$lte"] = float(max_price)
            filter_query["price"] = price_filter
        
        cursor = self.collection.find(filter_query).skip(skip).limit(limit)
        products = []
        
        async for product in cursor:
            product["_id"] = str(product["_id"])
            products.append(ProductInDB(**product))
        
        return products
    
    async def update_product(self, product_id: str, product_data: ProductUpdate) -> ProductInDB:
        """Atualiza um produto"""
        try:
            object_id = ObjectId(product_id)
        except Exception:
            raise ProductNotFound(product_id)
        
        # Verifica se o produto existe
        existing_product = await self.collection.find_one({"_id": object_id})
        if not existing_product:
            raise ProductNotFound(product_id)
        
        try:
            # Prepara os dados para atualização
            update_data = product_data.model_dump(exclude_unset=True)
            if update_data:
                update_data["updated_at"] = datetime.utcnow()
                
                result = await self.collection.update_one(
                    {"_id": object_id},
                    {"$set": update_data}
                )
                
                if result.modified_count == 0:
                    raise ProductUpdateError("Nenhuma modificação foi realizada")
            
            # Retorna o produto atualizado
            updated_product = await self.collection.find_one({"_id": object_id})
            updated_product["_id"] = str(updated_product["_id"])
            
            return ProductInDB(**updated_product)
            
        except PyMongoError as e:
            raise ProductUpdateError(f"Erro no banco de dados: {str(e)}")
    
    async def delete_product(self, product_id: str) -> bool:
        """Deleta um produto"""
        try:
            object_id = ObjectId(product_id)
        except Exception:
            raise ProductNotFound(product_id)
        
        # Verifica se o produto existe
        existing_product = await self.collection.find_one({"_id": object_id})
        if not existing_product:
            raise ProductNotFound(product_id)
        
        try:
            result = await self.collection.delete_one({"_id": object_id})
            
            if result.deleted_count == 0:
                raise ProductDeletionError("Falha ao deletar produto")
            
            return True
            
        except PyMongoError as e:
            raise ProductDeletionError(f"Erro no banco de dados: {str(e)}")

