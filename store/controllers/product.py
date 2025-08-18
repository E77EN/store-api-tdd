from decimal import Decimal
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from motor.motor_asyncio import AsyncIOMotorDatabase

from ..database import get_database
from ..schemas.product import ProductCreate, ProductUpdate, ProductResponse
from ..usecases.product import ProductUseCase
from ..exceptions.product import (
    ProductNotFound,
    ProductInsertionError,
    ProductUpdateError,
    ProductDeletionError
)

router = APIRouter(prefix="/products", tags=["products"])


def get_product_usecase(database: AsyncIOMotorDatabase = Depends(get_database)) -> ProductUseCase:
    """Dependency para obter o use case de produtos"""
    return ProductUseCase(database)


@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(
    product_data: ProductCreate,
    usecase: ProductUseCase = Depends(get_product_usecase)
) -> ProductResponse:
    """Cria um novo produto"""
    try:
        product = await usecase.create_product(product_data)
        return ProductResponse(**product.model_dump())
    except ProductInsertionError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: str,
    usecase: ProductUseCase = Depends(get_product_usecase)
) -> ProductResponse:
    """Busca um produto por ID"""
    try:
        product = await usecase.get_product_by_id(product_id)
        return ProductResponse(**product.model_dump())
    except ProductNotFound as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.get("/", response_model=List[ProductResponse])
async def get_products(
    skip: int = Query(0, ge=0, description="Número de produtos a pular"),
    limit: int = Query(100, ge=1, le=1000, description="Limite de produtos por página"),
    min_price: Optional[Decimal] = Query(None, ge=0, description="Preço mínimo"),
    max_price: Optional[Decimal] = Query(None, ge=0, description="Preço máximo"),
    usecase: ProductUseCase = Depends(get_product_usecase)
) -> List[ProductResponse]:
    """Lista produtos com filtros opcionais"""
    products = await usecase.get_products(
        skip=skip,
        limit=limit,
        min_price=min_price,
        max_price=max_price
    )
    return [ProductResponse(**product.model_dump()) for product in products]


@router.patch("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: str,
    product_data: ProductUpdate,
    usecase: ProductUseCase = Depends(get_product_usecase)
) -> ProductResponse:
    """Atualiza um produto"""
    try:
        product = await usecase.update_product(product_id, product_data)
        return ProductResponse(**product.model_dump())
    except ProductNotFound as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except ProductUpdateError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: str,
    usecase: ProductUseCase = Depends(get_product_usecase)
):
    """Deleta um produto"""
    try:
        await usecase.delete_product(product_id)
    except ProductNotFound as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except ProductDeletionError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

