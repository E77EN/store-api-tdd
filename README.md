# Projeto Store API

Este projeto, a **Store API**, foi desenvolvido com o objetivo principal de demonstrar e ensinar a aplicação prática do **TDD (Test Driven Development)**. Para isso, utilizei tecnologias modernas e populares no ecossistema Python, como FastAPI e MongoDB.

O foco central desta aplicação é ser um guia prático para o aprendizado de TDD. Através dela, você poderá:

*   **Aprender TDD na prática:** Entender como o ciclo *Red-Green-Refactor* se aplica no desenvolvimento de uma API.
*   **Dominar FastAPI:** Conhecer e utilizar um framework web assíncrono e de alta performance.
*   **Trabalhar com MongoDB:** Aprender a integrar e manipular dados em um banco de dados NoSQL.
*   **Utilizar Pytest:** Escrever testes eficientes para as diferentes camadas da aplicação.
*   **Compreender Pydantic:** Usar esta biblioteca para validação e serialização de dados.

### O que esta API É:
*   Uma **ferramenta educacional** para quem deseja aprofundar conhecimentos em TDD, FastAPI, MongoDB e Pytest.
*   Um **exemplo prático** de como construir uma API robusta e testável, seguindo boas práticas de desenvolvimento.

### O que esta API NÃO É:
*   Uma aplicação pronta para produção em larga escala sem modificações.
*   Uma API que se comunica com sistemas externos (como gateways de pagamento ou sistemas de estoque de terceiros).

## Entendendo o TDD (Test Driven Development)

TDD, ou Desenvolvimento Orientado a Testes, é uma metodologia que foca na criação de testes automatizados *antes* da escrita do código funcional. A ideia é que os testes guiem o desenvolvimento, garantindo que o software atenda aos requisitos e seja robusto.

### O Ciclo do TDD: Red, Green, Refactor

O TDD segue um ciclo simples e iterativo, conhecido como **Red-Green-Refactor**:

![Diagrama do Ciclo TDD](https://i.imgur.com/eB44a1s.png )

1.  **🔴 Red (Vermelho):** Escrevo um teste para uma funcionalidade que ainda não existe. Como a funcionalidade não foi implementada, o teste irá falhar. Isso confirma que o teste está funcionando e que a nova funcionalidade é realmente necessária.
2.  **🟢 Green (Verde):** Escrevo o código mínimo necessário para que o teste anterior passe. O objetivo aqui não é criar um código perfeito, mas sim fazer o teste passar o mais rápido possível.
3.  **🔵 Refactor (Refatorar):** Com o teste passando, eu posso refatorar o código, ou seja, melhorá-lo sem alterar seu comportamento. Isso inclui otimizar a estrutura, remover duplicações e melhorar a legibilidade. Como tenho testes automatizados, posso fazer essas alterações com confiança.

Este ciclo se repete para cada pequena funcionalidade, garantindo um desenvolvimento incremental e com alta qualidade.

## Arquitetura da Store API

A arquitetura da Store API foi pensada para ser modular, facilitando a compreensão e a manutenção. Ela é dividida nas seguintes camadas:

*   **Camada de Apresentação (Controllers):** Responsável por receber as requisições HTTP, validar os dados e chamar os casos de uso.
*   **Camada de Negócio (Usecases):** Contém a lógica e as regras de negócio da aplicação.
*   **Camada de Dados (Schemas e Database):** Define a estrutura dos dados (Schemas) e lida com a interação com o banco de dados MongoDB.

## Desafio Final: Aprimorando a API

Para solidificar o aprendizado, propus alguns exercícios práticos para aprimorar a API, aplicando os conceitos de TDD e tratamento de exceções.

| Operação | Desafio |
| :--- | :--- |
| **Create** | Mapear exceções de inserção no banco e capturá-las na `controller` para retornar um erro amigável. |
| **Update** | Modificar o método `patch` para retornar uma exceção de `Not Found` caso o dado não seja encontrado. A exceção deve ser tratada na `controller`. Além disso, o campo `updated_at` deve ser atualizado automaticamente com a data e hora atuais. |
| **Filtros** | Cadastrar produtos com preços diferentes e implementar um filtro que permita buscar itens por faixa de preço (ex: `price > 5000 and price < 8000`). |

## Preparando o Ambiente de Desenvolvimento

Para rodar este projeto, recomendo o uso de **Pyenv** e **Poetry**.

1.  **Pyenv (Gerenciador de Versões do Python):**
    *   Permite instalar e gerenciar múltiplas versões do Python.
    *   Para instalar a versão correta, use: `pyenv install 3.9.x`
    *   Para definir a versão no diretório do projeto: `pyenv local 3.9.x`

2.  **Poetry (Gerenciador de Dependências):**
    *   Simplifica a gestão de dependências e ambientes virtuais.
    *   Após instalar o Poetry e com o Pyenv configurado, execute `poetry install` para instalar todas as dependências do projeto.
    *   Para rodar comandos, como os testes, use: `poetry run pytest`

## Links Úteis

Para aprofundar os conhecimentos, deixo aqui a documentação oficial das ferramentas e bibliotecas utilizadas:

*   [FastAPI](https://fastapi.tiangolo.com/ )
*   [MongoDB](https://www.mongodb.com/docs/ )
*   [Pytest](https://docs.pytest.org/ )
*   [Pydantic](https://pydantic-docs.helpmanual.io/ )
*   [Pyenv](https://github.com/pyenv/pyenv )
*   [Poetry](https://python-poetry.org/docs/ )
