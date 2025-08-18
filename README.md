# Store API - TDD Project

## Descrição

Este projeto é uma API de loja desenvolvida seguindo os princípios do TDD (Test Driven Development) usando FastAPI, MongoDB e Pytest.

## Tecnologias Utilizadas

- **FastAPI**: Framework web moderno e rápido para construção de APIs
- **MongoDB**: Banco de dados NoSQL
- **Pydantic**: Validação de dados
- **Pytest**: Framework de testes
- **Motor**: Driver assíncrono para MongoDB
- **Poetry**: Gerenciamento de dependências

## Estrutura do Projeto

```
store_api_project/
├── store/                  # Código principal da aplicação
│   ├── __init__.py
│   ├── main.py            # Aplicação FastAPI
│   ├── config.py          # Configurações
│   ├── database.py        # Conexão com MongoDB
│   ├── schemas/           # Schemas Pydantic
│   ├── usecases/          # Lógica de negócio
│   ├── controllers/       # Controllers da API
│   └── exceptions/        # Exceções customizadas
├── tests/                 # Testes
├── docs/                  # Documentação
├── pyproject.toml         # Configuração do Poetry
├── Makefile              # Comandos úteis
└── docker-compose.yml    # Configuração Docker
```

## Instalação

1. Clone o repositório
2. Instale as dependências:
   ```bash
   make install
   ```

3. Execute o MongoDB via Docker:
   ```bash
   docker-compose up -d mongodb
   ```

## Execução

Para executar a aplicação:
```bash
make run
```

A API estará disponível em: http://localhost:8000

## Testes

Para executar os testes:
```bash
make test
```

Para executar os testes com cobertura:
```bash
make test-cov
```

## Endpoints

- `POST /products/` - Criar produto
- `GET /products/` - Listar produtos
- `GET /products/{id}` - Obter produto por ID
- `PATCH /products/{id}` - Atualizar produto
- `DELETE /products/{id}` - Deletar produto

## Desafio Final

O projeto inclui os seguintes desafios implementados:

1. **Create**: Mapeamento de exceções para erros de inserção
2. **Update**: Exceção de Not Found quando dado não for encontrado
3. **Filtros**: Filtro de preço (price > 5000 and price < 8000)

## Documentação da API

Acesse a documentação interativa em: http://localhost:8000/docs

