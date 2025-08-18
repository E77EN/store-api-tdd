# Instruções de Execução - Store API

## Pré-requisitos

- Python 3.11+
- Poetry (gerenciador de dependências)
- Docker e Docker Compose (para MongoDB)
- MongoDB (local ou via Docker)

## Instalação

### 1. Instalar Poetry (se não tiver)
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### 2. Instalar dependências do projeto
```bash
cd store_api_project
poetry install
```

### 3. Configurar variáveis de ambiente
```bash
cp .env.example .env
# Edite o arquivo .env conforme necessário
```

## Executando o MongoDB

### Opção 1: Via Docker Compose (Recomendado)
```bash
docker-compose up -d mongodb
```

### Opção 2: MongoDB local
Certifique-se de que o MongoDB está rodando na porta 27017.

## Executando a Aplicação

### Desenvolvimento
```bash
# Via Poetry
poetry run uvicorn store.main:app --reload --host 0.0.0.0 --port 8000

# Ou via Makefile
make run
```

### Produção via Docker
```bash
docker-compose up --build
```

## Executando os Testes

### Todos os testes
```bash
poetry run pytest -v
```

### Apenas testes de schema (funcionam sem MongoDB)
```bash
poetry run pytest tests/schemas/ -v
```

### Testes com cobertura
```bash
make test-cov
```

## Acessando a API

- **URL da API**: http://localhost:8000
- **Documentação Swagger**: http://localhost:8000/docs
- **Documentação ReDoc**: http://localhost:8000/redoc

## Endpoints Disponíveis

- `GET /` - Informações da API
- `GET /health` - Health check
- `POST /products/` - Criar produto
- `GET /products/` - Listar produtos (com filtros opcionais)
- `GET /products/{id}` - Obter produto por ID
- `PATCH /products/{id}` - Atualizar produto
- `DELETE /products/{id}` - Deletar produto

## Exemplos de Uso

### Criar um produto
```bash
curl -X POST "http://localhost:8000/products/" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Smartphone",
       "quantity": 10,
       "price": 999.99,
       "status": true
     }'
```

### Listar produtos com filtro de preço
```bash
curl "http://localhost:8000/products/?min_price=5000&max_price=8000"
```

### Atualizar um produto
```bash
curl -X PATCH "http://localhost:8000/products/{product_id}" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Smartphone Pro",
       "price": 1299.99
     }'
```

## Estrutura do Projeto

```
store_api_project/
├── store/                  # Código principal
│   ├── controllers/        # Controllers FastAPI
│   ├── usecases/          # Lógica de negócio
│   ├── schemas/           # Schemas Pydantic
│   ├── exceptions/        # Exceções customizadas
│   ├── config.py          # Configurações
│   ├── database.py        # Conexão MongoDB
│   └── main.py            # Aplicação principal
├── tests/                 # Testes
├── docs/                  # Documentação
├── pyproject.toml         # Configuração Poetry
├── Makefile              # Comandos úteis
├── docker-compose.yml    # Docker Compose
├── Dockerfile            # Container da aplicação
└── README.md             # Documentação principal
```

## Desafios Implementados

1. **Create**: Mapeamento de exceções para erros de inserção
2. **Update**: Exceção de Not Found quando produto não encontrado
3. **Filtros**: Filtro de preço implementado (min_price e max_price)

## Troubleshooting

### Erro de conexão com MongoDB
- Verifique se o MongoDB está rodando
- Confirme a URL de conexão no arquivo .env
- Para Docker: `docker-compose logs mongodb`

### Erro ao instalar dependências
- Verifique se o Poetry está instalado corretamente
- Execute: `poetry install --no-cache`

### Testes falhando
- Para testes que dependem do MongoDB, certifique-se de que ele está rodando
- Execute apenas testes de schema: `poetry run pytest tests/schemas/ -v`

