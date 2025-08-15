# Store API - Projeto de Desenvolvimento Orientado a Testes (TDD)

## Visão Geral do Projeto

Este projeto representa uma implementação prática de uma API RESTful para uma loja, desenvolvida com uma forte ênfase em Test-Driven Development (TDD). Utilizando o framework FastAPI em Python, juntamente com o banco de dados MongoDB para persistência de dados e Pytest para a suíte de testes, o objetivo principal é demonstrar e aplicar os princípios do TDD em um cenário real de desenvolvimento de software. A arquitetura foi cuidadosamente planejada para ser modular e escalável, separando as responsabilidades em Schemas, Usecases e Controllers, o que facilita a manutenção e a expansão futura.

Minha jornada neste projeto foi focada em aprofundar o entendimento e a aplicação do TDD, garantindo que cada funcionalidade fosse precedida por testes robustos. Isso não apenas elevou a qualidade do código, mas também proporcionou uma compreensão mais profunda de como construir aplicações resilientes e bem testadas.

## O que é TDD?

TDD, ou Test-Driven Development, é uma metodologia de desenvolvimento de software que preconiza a escrita de testes automatizados antes mesmo da implementação do código funcional. Este processo iterativo e cíclico é fundamental para garantir a qualidade, a manutenibilidade e a robustez do software.

### O Ciclo do TDD

O TDD segue um ciclo simples e poderoso, frequentemente chamado de 


“Red-Green-Refactor”:

1.  **Vermelho (Red)**: Escreva um teste automatizado para uma nova funcionalidade. Este teste deve falhar, pois a funcionalidade ainda não foi implementada. Isso confirma que o teste está validando o comportamento esperado e que a funcionalidade ainda não existe.
2.  **Verde (Green)**: Escreva o código mínimo necessário para que o teste recém-criado passe. O foco aqui é apenas fazer o teste passar, sem se preocupar com a otimização ou a elegância do código.
3.  **Refatorar (Refactor)**: Uma vez que o teste esteja passando, refatore o código para melhorar sua estrutura, legibilidade e eficiência, sem alterar seu comportamento. Os testes existentes garantem que a refatoração não introduza novos bugs.

Este ciclo garante que o código seja sempre testável, que os testes sejam eficazes e que a base de código permaneça limpa e organizada. É uma abordagem que me permitiu construir funcionalidades de forma incremental e com alta confiança na sua correção.

### Vantagens do TDD

A adoção do TDD trouxe inúmeros benefícios para o desenvolvimento deste projeto, incluindo:

*   **Qualidade de Software Aprimorada**: Ao escrever testes antes do código, sou forçado a pensar na interface e no comportamento esperado de cada componente, resultando em um design mais claro e menos propenso a erros.
*   **Redução de Bugs**: A suíte de testes abrangente atua como uma rede de segurança, capturando regressões e garantindo que as alterações não quebrem funcionalidades existentes.
*   **Documentação Viva**: Os testes servem como uma forma de documentação executável, descrevendo como o código deve se comportar em diferentes cenários.
*   **Facilidade de Manutenção e Refatoração**: Com a confiança proporcionada pelos testes, posso refatorar o código com mais segurança, sabendo que qualquer alteração indesejada será rapidamente identificada.
*   **Colaboração Eficaz**: Em um ambiente de equipe, o TDD promove um entendimento compartilhado do sistema e facilita a integração de novas funcionalidades.

## Detalhes Técnicos da Store API

### Objetivo da Aplicação

O principal objetivo desta aplicação é servir como um recurso educacional prático para o aprendizado de TDD, utilizando tecnologias modernas e relevantes no ecossistema Python. Através do desenvolvimento de uma API de loja, explorei conceitos como validação de dados, persistência em banco de dados NoSQL e a criação de endpoints RESTful, tudo sob a ótica do desenvolvimento orientado a testes.

### Tecnologias Utilizadas

*   **Python**: Linguagem de programação principal.
*   **FastAPI**: Framework web de alta performance para construção de APIs, conhecido por sua velocidade e documentação automática (Swagger/OpenAPI).
*   **MongoDB**: Banco de dados NoSQL baseado em documentos, escolhido por sua flexibilidade e escalabilidade para dados de produtos.
*   **Pydantic**: Biblioteca para validação de dados e gerenciamento de configurações, utilizada para definir os schemas de entrada e saída da API.
*   **Pytest**: Framework de testes robusto e flexível para Python, essencial para a implementação do TDD.
*   **Poetry**: Ferramenta para gerenciamento de dependências e empacotamento de projetos Python, garantindo um ambiente de desenvolvimento consistente.
*   **Docker/Docker Compose**: Utilizados para containerizar a aplicação e o banco de dados, facilitando a configuração do ambiente de desenvolvimento e produção.

### Arquitetura da Aplicação

A arquitetura da Store API foi projetada para ser limpa e modular, seguindo princípios que promovem a separação de responsabilidades e a testabilidade. Os principais componentes incluem:

*   **Schemas**: Definidos com Pydantic, são responsáveis pela validação e serialização/desserialização dos dados de entrada e saída da API. Garantem que os dados estejam sempre no formato esperado.
*   **Usecases (Casos de Uso)**: Contêm a lógica de negócio da aplicação. São responsáveis por orquestrar as operações, interagir com o banco de dados e aplicar as regras de negócio. A separação da lógica de negócio em usecases facilita a testabilidade e a reutilização.
*   **Controllers**: Atuam como a camada de interface da API, recebendo as requisições HTTP, chamando os usecases apropriados e retornando as respostas HTTP. São a ponte entre o mundo exterior e a lógica de negócio.
*   **Exceções Customizadas**: Implementei exceções personalizadas para lidar com cenários específicos de erro, como `NotFound` ou `DuplicatedProduct`, proporcionando mensagens de erro claras e amigáveis ao usuário.

Esta estrutura me permitiu desenvolver cada parte da aplicação de forma isolada, testando-as independentemente antes de integrá-las, o que foi crucial para manter a qualidade e a estabilidade do projeto.

### Diagramas de Sequência para o Módulo de Produtos

Para ilustrar o fluxo de interação entre os componentes da API, utilizei diagramas de sequência Mermaid. Estes diagramas são incorporados diretamente no README, oferecendo uma representação visual clara de como as operações são processadas.

#### Diagrama de Criação de Produto

```mermaid
sequenceDiagram
    title Create Product
    Client->>+API: Request product creation
    Note right of Client: POST /products

    API->>API: Validate body

    alt Invalid body
        API->Client: Error Response
        Note right of Client: Status Code: 422 - Unprocessable Entity
    end

    API->>+Database: Request product creation
    alt Error on insertion
        API->Client: Error Response
        note right of Client: Status Code: 500 - Internal Server Error
        end
    Database->>-API: Successfully created

    API->>-Client: Successful Response
    Note right of Client: Status Code: 201 - Created

```

#### Diagrama de Listagem de Produtos

```mermaid
sequenceDiagram
    title List Products
    Client->>+API: Request products list
    Note right of Client: GET /products

    API->>+Database: Request products list

    Database->>-API: Successfully queried

    API->>-Client: Successful Response
    Note right of Client: Status Code: 200 - Ok
```

#### Diagrama de Detalhamento de um Produto

```mermaid
sequenceDiagram
    title Get Product
    Client->>+API: Request product
    Note right of Client: GET /products/{id}<br/> Path Params:<br/>    - id: <id>

    API->>+Database: Request product
    alt Error on query
        API->Client: Error Response
        Note right of Client: Status Code: 500 - Internal Server Error
    else Product not found
        API->Client: Error Response
        Note right of Client: Status Code: 404 - Not Found
        end

    Database->>-API: Successfully queried

    API->>-Client: Successful Response
    Note right of Client: Status Code: 200 - Ok
```

#### Diagrama de Atualização de Produto

```mermaid
sequenceDiagram
    title PUT Product
    Client->>+API: Request product update
    Note right of Client: PUT /products/{id}<br/> Path Params:<br/>    - id: <id>

    API->>API: Validate body

    alt Invalid body
        API->Client: Error Response
        Note right of Client: Status Code: 422 - Unprocessable Entity
    end

    API->>+Database: Request product
    alt Product not found
        API->Client: Error Response
        Note right of Client: Status Code: 404 - Not Found
        end

    Database->>-API: Successfully updated

    API->>-Client: Successful Response
    Note right of Client: Status Code: 200 - Ok
```

#### Diagrama de Exclusão de Produto

```mermaid
sequenceDiagram
    title Delete Product
    Client->>+API: Request product delete
    Note right of Client: DELETE /products/{id}<br/> Path Params:<br/>    - id: <id>

    API->>+Database: Request product
    alt Product not found
        API->Client: Error Response
        Note right of Client: Status Code: 404 - Not Found
        end

    Database->>-API: Successfully deleted

    API->>-Client: Successful Response
    Note right of Client: Status Code: 204 - No content
```

## Desafios Implementados

Durante o desenvolvimento deste projeto, enfrentei e implementei soluções para os seguintes desafios, conforme proposto no escopo original:

*   **Criação (POST /products/)**
    *   **Mapeamento de Exceções**: Implementei um tratamento robusto para erros de inserção no banco de dados, garantindo que quaisquer falhas sejam capturadas na camada de controller e retornadas ao usuário de forma clara e informativa.

*   **Atualização (PATCH /products/{id})**
    *   **Exceção `Not Found`**: Modifiquei o método de atualização para lançar uma exceção `NotFound` quando o produto a ser atualizado não é encontrado. Esta exceção é tratada na controller, resultando em uma mensagem amigável para o usuário, indicando que o recurso não existe.
    *   **Atualização de `updated_at`**: Garanti que o campo `updated_at` seja automaticamente atualizado para o timestamp atual sempre que um produto for modificado. Além disso, permiti a flexibilidade de modificar manualmente o campo `updated_at` caso seja necessário para cenários específicos.

*   **Filtros (GET /products/)**
    *   **Filtro de Preço**: Desenvolvi a funcionalidade de filtrar produtos por faixa de preço. Agora é possível listar produtos dentro de um intervalo de preços específico, por exemplo, `price > 5000` e `price < 8000`, o que é extremamente útil para consultas de catálogo.

Esses desafios foram cruciais para aprofundar meu conhecimento em tratamento de erros, manipulação de dados e otimização de consultas, resultando em uma API mais completa e funcional.

## Como Rodar o Projeto

Para configurar e executar a Store API em seu ambiente local, siga os passos abaixo:

### Pré-requisitos

Certifique-se de ter as seguintes ferramentas instaladas:

*   **Python 3.9+**
*   **Poetry**: Para gerenciamento de dependências. Se não tiver, instale com `pip install poetry`.
*   **Docker** e **Docker Compose**: Para rodar o MongoDB e a aplicação em contêineres.

### Configuração do Ambiente

1.  **Clone o Repositório**:
    ```bash
    git clone https://github.com/E77EN/store-api-tdd.git
    cd store-api-tdd
    ```

2.  **Instale as Dependências com Poetry**:
    ```bash
    poetry install
    ```

3.  **Ative o Ambiente Virtual do Poetry**:
    ```bash
    poetry shell
    ```

### Executando com Docker Compose (Recomendado)

Esta é a maneira mais fácil de levantar a aplicação e o banco de dados:

1.  **Inicie os Contêineres**:
    ```bash
    docker-compose up --build -d
    ```
    Isso irá construir as imagens, iniciar o contêiner do MongoDB e o contêiner da API em segundo plano.

2.  **Verifique o Status dos Contêineres**:
    ```bash
    docker-compose ps
    ```

3.  **Acesse a API**: A API estará disponível em `http://localhost:8000`.
    A documentação interativa (Swagger UI) pode ser acessada em `http://localhost:8000/docs`.
    A documentação ReDoc pode ser acessada em `http://localhost:8000/redoc`.

### Executando Localmente (Sem Docker para a API)

Se preferir rodar a API diretamente em seu ambiente local (ainda usando MongoDB via Docker):

1.  **Inicie apenas o Contêiner do MongoDB**:
    ```bash
    docker-compose up -d mongodb
    ```

2.  **Execute a Aplicação Python** (certifique-se de estar no ambiente shell do Poetry):
    ```bash
    python -m uvicorn store.main:app --host 0.0.0.0 --port 8000 --reload
    ```

## Testes

Para executar a suíte de testes, certifique-se de que o ambiente virtual do Poetry esteja ativado (`poetry shell`) e que o MongoDB de teste esteja configurado (o `docker-compose.yml` já inclui um serviço de MongoDB para testes).

```bash
pytest
```

Isso executará todos os testes unitários e de integração, garantindo a cobertura e a correção das funcionalidades.

## Endpoints da API

A Store API oferece os seguintes endpoints para gerenciamento de produtos:

*   **`POST /products/`**: Cria um novo produto.
*   **`GET /products/`**: Lista todos os produtos, com suporte a filtros de preço (`min_price` e `max_price`).
*   **`GET /products/{id}`**: Busca um produto específico pelo seu ID.
*   **`PATCH /products/{id}`**: Atualiza parcialmente um produto existente.
*   **`DELETE /products/{id}`**: Deleta um produto pelo seu ID.

## Considerações Finais

Este projeto foi uma experiência enriquecedora na aplicação prática do TDD e no desenvolvimento de APIs robustas com FastAPI e MongoDB. Acredito que a estrutura e as práticas adotadas aqui servem como um excelente ponto de partida para qualquer projeto que busque alta qualidade e manutenibilidade. Estou orgulhoso do resultado e da jornada de aprendizado que ele representou.

## Links Úteis e Referências

*   [Documentação do Poetry](https://python-poetry.org/docs/)
*   [Documentação do FastAPI](https://fastapi.tiangolo.com/)
*   [Documentação do MongoDB](https://www.mongodb.com/docs/)
*   [Documentação do Pydantic](https://docs.pydantic.dev/latest/)
*   [Documentação do Pytest](https://docs.pytest.org/en/stable/)
*   [Mermaid Live Editor](https://mermaid.live/)

---

**Autor**: E77EN
**Data**: 15 de Agosto de 2025


