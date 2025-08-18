from decimal import Decimal
import pytest
from pydantic import ValidationError
from store.schemas.product import ProductCreate, ProductUpdate


class TestProductCreate:
    """Testes para o schema ProductCreate"""
    
    def test_product_create_valid_data(self):
        """Testa criação de produto com dados válidos"""
        product_data = {
            "name": "Smartphone",
            "quantity": 10,
            "price": Decimal("999.99"),
            "status": True
        }
        
        product = ProductCreate(**product_data)
        
        assert product.name == "Smartphone"
        assert product.quantity == 10
        assert product.price == Decimal("999.99")
        assert product.status is True
    
    def test_product_create_default_status(self):
        """Testa que o status padrão é True"""
        product_data = {
            "name": "Notebook",
            "quantity": 5,
            "price": Decimal("2500.00")
        }
        
        product = ProductCreate(**product_data)
        assert product.status is True
    
    def test_product_create_invalid_name_empty(self):
        """Testa validação de nome vazio"""
        product_data = {
            "name": "",
            "quantity": 10,
            "price": Decimal("999.99")
        }
        
        with pytest.raises(ValidationError) as exc_info:
            ProductCreate(**product_data)
        
        assert "String should have at least 1 character" in str(exc_info.value)
    
    def test_product_create_invalid_name_too_long(self):
        """Testa validação de nome muito longo"""
        product_data = {
            "name": "a" * 101,  # 101 caracteres
            "quantity": 10,
            "price": Decimal("999.99")
        }
        
        with pytest.raises(ValidationError) as exc_info:
            ProductCreate(**product_data)
        
        assert "String should have at most 100 characters" in str(exc_info.value)
    
    def test_product_create_invalid_quantity_negative(self):
        """Testa validação de quantidade negativa"""
        product_data = {
            "name": "Produto",
            "quantity": -1,
            "price": Decimal("999.99")
        }
        
        with pytest.raises(ValidationError) as exc_info:
            ProductCreate(**product_data)
        
        assert "Input should be greater than or equal to 0" in str(exc_info.value)
    
    def test_product_create_invalid_price_zero(self):
        """Testa validação de preço zero"""
        product_data = {
            "name": "Produto",
            "quantity": 10,
            "price": Decimal("0")
        }
        
        with pytest.raises(ValidationError) as exc_info:
            ProductCreate(**product_data)
        
        assert "Input should be greater than 0" in str(exc_info.value)
    
    def test_product_create_invalid_price_negative(self):
        """Testa validação de preço negativo"""
        product_data = {
            "name": "Produto",
            "quantity": 10,
            "price": Decimal("-10.00")
        }
        
        with pytest.raises(ValidationError) as exc_info:
            ProductCreate(**product_data)
        
        assert "Input should be greater than 0" in str(exc_info.value)


class TestProductUpdate:
    """Testes para o schema ProductUpdate"""
    
    def test_product_update_partial_data(self):
        """Testa atualização parcial de produto"""
        update_data = {
            "name": "Novo Nome",
            "price": Decimal("1500.00")
        }
        
        product_update = ProductUpdate(**update_data)
        
        assert product_update.name == "Novo Nome"
        assert product_update.price == Decimal("1500.00")
        assert product_update.quantity is None
        assert product_update.status is None
    
    def test_product_update_empty_data(self):
        """Testa atualização sem dados"""
        product_update = ProductUpdate()
        
        assert product_update.name is None
        assert product_update.quantity is None
        assert product_update.price is None
        assert product_update.status is None
    
    def test_product_update_invalid_name_empty(self):
        """Testa validação de nome vazio na atualização"""
        update_data = {"name": ""}
        
        with pytest.raises(ValidationError) as exc_info:
            ProductUpdate(**update_data)
        
        assert "String should have at least 1 character" in str(exc_info.value)
    
    def test_product_update_invalid_quantity_negative(self):
        """Testa validação de quantidade negativa na atualização"""
        update_data = {"quantity": -5}
        
        with pytest.raises(ValidationError) as exc_info:
            ProductUpdate(**update_data)
        
        assert "Input should be greater than or equal to 0" in str(exc_info.value)
    
    def test_product_update_invalid_price_zero(self):
        """Testa validação de preço zero na atualização"""
        update_data = {"price": Decimal("0")}
        
        with pytest.raises(ValidationError) as exc_info:
            ProductUpdate(**update_data)
        
        assert "Input should be greater than 0" in str(exc_info.value)

