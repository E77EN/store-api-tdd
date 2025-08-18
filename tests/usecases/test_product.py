from decimal import Decimal
import pytest
from bson import ObjectId
from store.schemas.product import ProductCreate, ProductUpdate
from store.usecases.product import ProductUseCase
from store.exceptions.product import ProductNotFound, ProductInsertionError


class TestProductUseCase:
    """Testes para ProductUseCase"""
    
    @pytest.fixture
    def product_usecase(self, clean_database):
        """Fixture para ProductUseCase"""
        return ProductUseCase(clean_database)
    
    @pytest.fixture
    def sample_product_data(self):
        """Dados de exemplo para produto"""
        return ProductCreate(
            name="Smartphone Samsung",
            quantity=15,
            price=Decimal("1299.99"),
            status=True
        )
    
    async def test_create_product_success(self, product_usecase, sample_product_data):
        """Testa criação bem-sucedida de produto"""
        product = await product_usecase.create_product(sample_product_data)
        
        assert product.name == sample_product_data.name
        assert product.quantity == sample_product_data.quantity
        assert product.price == sample_product_data.price
        assert product.status == sample_product_data.status
        assert product.id is not None
        assert product.created_at is not None
        assert product.updated_at is not None
    
    async def test_get_product_by_id_success(self, product_usecase, sample_product_data):
        """Testa busca bem-sucedida de produto por ID"""
        # Cria um produto
        created_product = await product_usecase.create_product(sample_product_data)
        
        # Busca o produto criado
        found_product = await product_usecase.get_product_by_id(created_product.id)
        
        assert found_product.id == created_product.id
        assert found_product.name == created_product.name
        assert found_product.quantity == created_product.quantity
        assert found_product.price == created_product.price
    
    async def test_get_product_by_id_not_found(self, product_usecase):
        """Testa busca de produto inexistente"""
        fake_id = str(ObjectId())
        
        with pytest.raises(ProductNotFound) as exc_info:
            await product_usecase.get_product_by_id(fake_id)
        
        assert fake_id in str(exc_info.value)
    
    async def test_get_product_by_id_invalid_id(self, product_usecase):
        """Testa busca com ID inválido"""
        invalid_id = "invalid_id"
        
        with pytest.raises(ProductNotFound):
            await product_usecase.get_product_by_id(invalid_id)
    
    async def test_get_products_empty_list(self, product_usecase):
        """Testa listagem de produtos quando não há produtos"""
        products = await product_usecase.get_products()
        assert products == []
    
    async def test_get_products_with_data(self, product_usecase):
        """Testa listagem de produtos com dados"""
        # Cria alguns produtos
        product1_data = ProductCreate(
            name="Produto 1",
            quantity=10,
            price=Decimal("100.00")
        )
        product2_data = ProductCreate(
            name="Produto 2",
            quantity=20,
            price=Decimal("200.00")
        )
        
        await product_usecase.create_product(product1_data)
        await product_usecase.create_product(product2_data)
        
        # Lista os produtos
        products = await product_usecase.get_products()
        
        assert len(products) == 2
        assert any(p.name == "Produto 1" for p in products)
        assert any(p.name == "Produto 2" for p in products)
    
    async def test_get_products_with_price_filter(self, product_usecase):
        """Testa listagem de produtos com filtro de preço"""
        # Cria produtos com preços diferentes
        cheap_product = ProductCreate(
            name="Produto Barato",
            quantity=10,
            price=Decimal("50.00")
        )
        expensive_product = ProductCreate(
            name="Produto Caro",
            quantity=5,
            price=Decimal("6000.00")
        )
        medium_product = ProductCreate(
            name="Produto Médio",
            quantity=8,
            price=Decimal("7000.00")
        )
        
        await product_usecase.create_product(cheap_product)
        await product_usecase.create_product(expensive_product)
        await product_usecase.create_product(medium_product)
        
        # Testa filtro de preço (5000 < price < 8000)
        filtered_products = await product_usecase.get_products(
            min_price=Decimal("5000"),
            max_price=Decimal("8000")
        )
        
        assert len(filtered_products) == 2
        product_names = [p.name for p in filtered_products]
        assert "Produto Caro" in product_names
        assert "Produto Médio" in product_names
        assert "Produto Barato" not in product_names
    
    async def test_update_product_success(self, product_usecase, sample_product_data):
        """Testa atualização bem-sucedida de produto"""
        # Cria um produto
        created_product = await product_usecase.create_product(sample_product_data)
        
        # Atualiza o produto
        update_data = ProductUpdate(
            name="Nome Atualizado",
            price=Decimal("1500.00")
        )
        
        updated_product = await product_usecase.update_product(
            created_product.id, 
            update_data
        )
        
        assert updated_product.id == created_product.id
        assert updated_product.name == "Nome Atualizado"
        assert updated_product.price == Decimal("1500.00")
        assert updated_product.quantity == created_product.quantity  # Não alterado
        assert updated_product.updated_at > created_product.updated_at
    
    async def test_update_product_not_found(self, product_usecase):
        """Testa atualização de produto inexistente"""
        fake_id = str(ObjectId())
        update_data = ProductUpdate(name="Novo Nome")
        
        with pytest.raises(ProductNotFound):
            await product_usecase.update_product(fake_id, update_data)
    
    async def test_delete_product_success(self, product_usecase, sample_product_data):
        """Testa exclusão bem-sucedida de produto"""
        # Cria um produto
        created_product = await product_usecase.create_product(sample_product_data)
        
        # Deleta o produto
        result = await product_usecase.delete_product(created_product.id)
        assert result is True
        
        # Verifica que o produto foi deletado
        with pytest.raises(ProductNotFound):
            await product_usecase.get_product_by_id(created_product.id)
    
    async def test_delete_product_not_found(self, product_usecase):
        """Testa exclusão de produto inexistente"""
        fake_id = str(ObjectId())
        
        with pytest.raises(ProductNotFound):
            await product_usecase.delete_product(fake_id)

