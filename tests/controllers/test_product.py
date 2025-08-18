from decimal import Decimal
import pytest
from httpx import AsyncClient


class TestProductController:
    """Testes de integração para o controller de produtos"""
    
    @pytest.fixture
    def sample_product_data(self):
        """Dados de exemplo para produto"""
        return {
            "name": "iPhone 15",
            "quantity": 25,
            "price": 4999.99,
            "status": True
        }
    
    async def test_create_product_success(self, client: AsyncClient, clean_database, sample_product_data):
        """Testa criação bem-sucedida de produto via API"""
        response = await client.post("/products/", json=sample_product_data)
        
        assert response.status_code == 201
        data = response.json()
        
        assert data["name"] == sample_product_data["name"]
        assert data["quantity"] == sample_product_data["quantity"]
        assert data["price"] == sample_product_data["price"]
        assert data["status"] == sample_product_data["status"]
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
    
    async def test_create_product_invalid_data(self, client: AsyncClient, clean_database):
        """Testa criação de produto com dados inválidos"""
        invalid_data = {
            "name": "",  # Nome vazio
            "quantity": -1,  # Quantidade negativa
            "price": 0  # Preço zero
        }
        
        response = await client.post("/products/", json=invalid_data)
        assert response.status_code == 422  # Validation Error
    
    async def test_get_product_success(self, client: AsyncClient, clean_database, sample_product_data):
        """Testa busca bem-sucedida de produto por ID"""
        # Cria um produto
        create_response = await client.post("/products/", json=sample_product_data)
        created_product = create_response.json()
        product_id = created_product["id"]
        
        # Busca o produto
        response = await client.get(f"/products/{product_id}")
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["id"] == product_id
        assert data["name"] == sample_product_data["name"]
        assert data["quantity"] == sample_product_data["quantity"]
    
    async def test_get_product_not_found(self, client: AsyncClient, clean_database):
        """Testa busca de produto inexistente"""
        fake_id = "507f1f77bcf86cd799439011"  # ObjectId válido mas inexistente
        
        response = await client.get(f"/products/{fake_id}")
        
        assert response.status_code == 404
        data = response.json()
        assert "não foi encontrado" in data["detail"]
    
    async def test_get_product_invalid_id(self, client: AsyncClient, clean_database):
        """Testa busca com ID inválido"""
        invalid_id = "invalid_id"
        
        response = await client.get(f"/products/{invalid_id}")
        
        assert response.status_code == 404
    
    async def test_get_products_empty(self, client: AsyncClient, clean_database):
        """Testa listagem de produtos quando não há produtos"""
        response = await client.get("/products/")
        
        assert response.status_code == 200
        data = response.json()
        assert data == []
    
    async def test_get_products_with_data(self, client: AsyncClient, clean_database):
        """Testa listagem de produtos com dados"""
        # Cria alguns produtos
        product1 = {
            "name": "Produto 1",
            "quantity": 10,
            "price": 100.00
        }
        product2 = {
            "name": "Produto 2",
            "quantity": 20,
            "price": 200.00
        }
        
        await client.post("/products/", json=product1)
        await client.post("/products/", json=product2)
        
        # Lista os produtos
        response = await client.get("/products/")
        
        assert response.status_code == 200
        data = response.json()
        
        assert len(data) == 2
        product_names = [p["name"] for p in data]
        assert "Produto 1" in product_names
        assert "Produto 2" in product_names
    
    async def test_get_products_with_price_filter(self, client: AsyncClient, clean_database):
        """Testa listagem de produtos com filtro de preço"""
        # Cria produtos com preços diferentes
        cheap_product = {
            "name": "Produto Barato",
            "quantity": 10,
            "price": 50.00
        }
        expensive_product = {
            "name": "Produto Caro",
            "quantity": 5,
            "price": 6000.00
        }
        medium_product = {
            "name": "Produto Médio",
            "quantity": 8,
            "price": 7000.00
        }
        
        await client.post("/products/", json=cheap_product)
        await client.post("/products/", json=expensive_product)
        await client.post("/products/", json=medium_product)
        
        # Testa filtro de preço (5000 < price < 8000)
        response = await client.get("/products/?min_price=5000&max_price=8000")
        
        assert response.status_code == 200
        data = response.json()
        
        assert len(data) == 2
        product_names = [p["name"] for p in data]
        assert "Produto Caro" in product_names
        assert "Produto Médio" in product_names
        assert "Produto Barato" not in product_names
    
    async def test_get_products_pagination(self, client: AsyncClient, clean_database):
        """Testa paginação na listagem de produtos"""
        # Cria vários produtos
        for i in range(5):
            product_data = {
                "name": f"Produto {i}",
                "quantity": 10,
                "price": 100.00 + i
            }
            await client.post("/products/", json=product_data)
        
        # Testa paginação
        response = await client.get("/products/?skip=2&limit=2")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    async def test_update_product_success(self, client: AsyncClient, clean_database, sample_product_data):
        """Testa atualização bem-sucedida de produto"""
        # Cria um produto
        create_response = await client.post("/products/", json=sample_product_data)
        created_product = create_response.json()
        product_id = created_product["id"]
        
        # Atualiza o produto
        update_data = {
            "name": "iPhone 15 Pro",
            "price": 5999.99
        }
        
        response = await client.patch(f"/products/{product_id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["id"] == product_id
        assert data["name"] == "iPhone 15 Pro"
        assert data["price"] == 5999.99
        assert data["quantity"] == sample_product_data["quantity"]  # Não alterado
    
    async def test_update_product_not_found(self, client: AsyncClient, clean_database):
        """Testa atualização de produto inexistente"""
        fake_id = "507f1f77bcf86cd799439011"
        update_data = {"name": "Novo Nome"}
        
        response = await client.patch(f"/products/{fake_id}", json=update_data)
        
        assert response.status_code == 404
        data = response.json()
        assert "não foi encontrado" in data["detail"]
    
    async def test_update_product_invalid_data(self, client: AsyncClient, clean_database, sample_product_data):
        """Testa atualização com dados inválidos"""
        # Cria um produto
        create_response = await client.post("/products/", json=sample_product_data)
        created_product = create_response.json()
        product_id = created_product["id"]
        
        # Tenta atualizar com dados inválidos
        invalid_update = {
            "name": "",  # Nome vazio
            "price": -100  # Preço negativo
        }
        
        response = await client.patch(f"/products/{product_id}", json=invalid_update)
        assert response.status_code == 422
    
    async def test_delete_product_success(self, client: AsyncClient, clean_database, sample_product_data):
        """Testa exclusão bem-sucedida de produto"""
        # Cria um produto
        create_response = await client.post("/products/", json=sample_product_data)
        created_product = create_response.json()
        product_id = created_product["id"]
        
        # Deleta o produto
        response = await client.delete(f"/products/{product_id}")
        
        assert response.status_code == 204
        
        # Verifica que o produto foi deletado
        get_response = await client.get(f"/products/{product_id}")
        assert get_response.status_code == 404
    
    async def test_delete_product_not_found(self, client: AsyncClient, clean_database):
        """Testa exclusão de produto inexistente"""
        fake_id = "507f1f77bcf86cd799439011"
        
        response = await client.delete(f"/products/{fake_id}")
        
        assert response.status_code == 404
        data = response.json()
        assert "não foi encontrado" in data["detail"]
    
    async def test_root_endpoint(self, client: AsyncClient):
        """Testa o endpoint raiz"""
        response = await client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        
        assert "message" in data
        assert "version" in data
        assert "docs" in data
    
    async def test_health_check_endpoint(self, client: AsyncClient):
        """Testa o endpoint de health check"""
        response = await client.get("/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"

