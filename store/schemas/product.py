from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field, validator
from bson import ObjectId


class ProductBase(BaseModel):
    """Schema base do produto"""
    name: str = Field(..., min_length=1, max_length=100, description="Nome do produto")
    quantity: int = Field(..., ge=0, description="Quantidade em estoque")
    price: Decimal = Field(..., gt=0, description="Preço do produto")
    status: bool = Field(default=True, description="Status ativo/inativo")


class ProductCreate(ProductBase):
    """Schema para criação de produto"""
    pass


class ProductUpdate(BaseModel):
    """Schema para atualização de produto"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    quantity: Optional[int] = Field(None, ge=0)
    price: Optional[Decimal] = Field(None, gt=0)
    status: Optional[bool] = None


class ProductInDB(ProductBase):
    """Schema do produto no banco de dados"""
    id: str = Field(alias="_id")
    created_at: datetime
    updated_at: datetime
    
    class Config:
        populate_by_name = True
        json_encoders = {
            ObjectId: str,
            Decimal: float
        }


class ProductResponse(ProductBase):
    """Schema de resposta do produto"""
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        json_encoders = {
            Decimal: float
        }

