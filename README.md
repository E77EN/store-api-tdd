# Projeto Store API

## Entendendo o TDD (Test Driven Development)

TDD, ou Desenvolvimento Orientado a Testes, é uma metodologia de desenvolvimento de software que foca na criação de testes automatizados antes mesmo da escrita do código funcional. A ideia principal é que os testes guiem o desenvolvimento, garantindo que o software atenda aos requisitos e seja robusto.

### O Ciclo do TDD: Red, Green, Refactor

O TDD segue um ciclo simples e iterativo, conhecido como Red-Green-Refactor:

1.  **Red (Vermelho): Escreva um teste que falhe.**
    *   Nesta etapa, você escreve um teste para uma nova funcionalidade que ainda não existe. Como a funcionalidade não foi implementada, o teste **deve falhar**. Isso confirma que o teste está funcionando corretamente e que a funcionalidade realmente precisa ser desenvolvida.

2.  **Green (Verde): Escreva o código mínimo para o teste passar.**
    *   Agora, você escreve apenas o código necessário para que o teste que falhou na etapa anterior **passe**. O objetivo aqui não é escrever um código perfeito ou otimizado, mas sim fazer o teste passar o mais rápido possível.

3.  **Refactor (Refatorar): Melhore o código.**
    *   Com o teste passando, você pode refatorar o código, ou seja, melhorá-lo sem alterar seu comportamento. Isso inclui otimizar a estrutura, remover duplicações, melhorar a legibilidade e a manutenção. Como você tem testes automatizados, pode fazer essas alterações com confiança, sabendo que se algo quebrar, o teste irá avisar.

Este ciclo se repete para cada pequena funcionalidade ou requisito do sistema, garantindo um desenvolvimento incremental e com alta qualidade.

### Vantagens do TDD

A adoção do TDD traz diversos benefícios para o processo de desenvolvimento de software:

*   **Qualidade do Código:** Ao escrever testes antes do código, você é forçado a pensar no design e na arquitetura, resultando em um código mais limpo, modular e com menos bugs.
*   **Detecção Precoce de Erros:** Problemas e falhas são identificados logo no início do desenvolvimento, tornando-os mais fáceis e baratos de corrigir.
*   **Documentação Viva:** Os testes atuam como uma documentação executável do sistema, mostrando como cada parte do código deve se comportar.
*   **Confiança na Refatoração:** Com uma suíte de testes robusta, é possível refatorar o código com segurança, sabendo que qualquer alteração que introduza um erro será rapidamente detectada.
*   **Redução de Débito Técnico:** O TDD ajuda a evitar a acumulação de código mal escrito e com problemas, pois a qualidade é priorizada desde o início.
*   **Colaboração Aprimorada:** Facilita a compreensão do código por outros desenvolvedores, pois os testes deixam claro o propósito de cada funcionalidade.




## Store API: Uma Aplicação Educacional com FastAPI e MongoDB

Este projeto, a **Store API**, é uma aplicação desenvolvida com o objetivo principal de demonstrar e ensinar a aplicação prática do TDD (Test Driven Development) utilizando tecnologias modernas e populares no ecossistema Python.

### Objetivo Principal

O foco central desta aplicação é fornecer um ambiente prático para o aprendizado de TDD. Através dela, você poderá:

*   **Aprender TDD na prática:** Entender como o ciclo Red-Green-Refactor se aplica no desenvolvimento de uma API.
*   **Dominar FastAPI:** Conhecer e utilizar um framework web assíncrono e de alta performance para Python.
*   **Trabalhar com MongoDB:** Entender como integrar e manipular dados em um banco de dados NoSQL.
*   **Utilizar Pytest:** Aprender a escrever testes eficientes e abrangentes para diferentes camadas da aplicação (schemas, usecases e controllers).
*   **Compreender Pydantic:** Utilizar esta biblioteca para validação de dados e serialização, garantindo a integridade das informações que transitam pela API.

### O que esta API **É**:

*   Uma ferramenta **educacional** para desenvolvedores que desejam aprofundar seus conhecimentos em TDD, FastAPI, MongoDB e Pytest.
*   Um exemplo prático de como construir uma API robusta e testável, seguindo as melhores práticas de desenvolvimento.
*   Um projeto que enfatiza a importância da qualidade do código e da detecção precoce de erros através de testes automatizados.

### O que esta API **NÃO É**:

*   Uma aplicação pronta para produção em larga escala sem modificações. Embora seja um exemplo de boa prática, ela é otimizada para fins educacionais.
*   Uma API que se comunica com sistemas externos (como gateways de pagamento, sistemas de estoque de terceiros, etc.). Seu escopo é focado na lógica interna da loja.

### Solução Proposta: Uma API Simples e Testável

A Store API foi projetada para ser um exemplo claro de como criar uma aplicação com testes abrangentes. Ela demonstra a construção de testes para:

*   **Schemas:** Validação da estrutura dos dados de entrada e saída da API.
*   **Usecases (Casos de Uso):** Testes da lógica de negócio da aplicação, garantindo que as operações (como criar um produto, listar produtos) funcionem como esperado.
*   **Controllers (Camada de Apresentação):** Testes de integração que verificam a comunicação entre a API e as camadas de negócio e dados, simulando requisições HTTP.

### Arquitetura

A arquitetura da Store API segue princípios de modularidade, facilitando a compreensão e a manutenção. Embora o README original mencione um "Diagrama de C4 da Store API", para uma compreensão mais detalhada, podemos descrever a estrutura lógica:

*   **Camada de Apresentação (Controllers):** Responsável por receber as requisições HTTP, validar os dados de entrada e chamar os casos de uso apropriados. É a interface da API com o mundo exterior.
*   **Camada de Negócio (Usecases):** Contém a lógica de negócio da aplicação. É aqui que as regras de negócio são implementadas e as operações são coordenadas.
*   **Camada de Dados (Schemas e Database):** Define a estrutura dos dados (Schemas) e lida com a interação com o banco de dados (Database). O MongoDB é utilizado como o sistema de gerenciamento de banco de dados.

### Banco de Dados: MongoDB

O MongoDB é um banco de dados NoSQL baseado em documentos, o que o torna flexível e escalável. Nesta aplicação, ele é utilizado para armazenar as informações dos produtos da loja. A escolha do MongoDB permite demonstrar a integração de uma API Python com um banco de dados não relacional, que é muito comum em aplicações modernas.




## StoreAPI: Módulo de Produtos e Desafios

O módulo de Produtos é um componente central da Store API, demonstrando as operações CRUD (Create, Read, Update, Delete) para itens da loja. Para ilustrar o fluxo de dados e interações, o projeto original menciona "Diagramas de sequência para o módulo de Produtos". Embora os diagramas em si não estejam incluídos no README, podemos descrever o que cada um representaria para um entendimento completo:

*   **Diagrama de criação de produto:** Mostraria o fluxo desde a requisição de criação de um novo produto pela API, passando pela validação dos dados, interação com o banco de dados para inserção, até a resposta de sucesso ou erro.
*   **Diagrama de listagem de produtos:** Detalharia como a API recebe uma requisição para listar produtos, consulta o banco de dados, formata os resultados e os retorna ao solicitante.
*   **Diagrama de detalhamento de um produto:** Explicaria o processo de busca e exibição dos detalhes de um produto específico, dado seu identificador.
*   **Diagrama de atualização de produto:** Ilustraria como uma requisição de atualização de um produto é processada, incluindo a validação dos novos dados, a modificação no banco de dados e a resposta da API.
*   **Diagrama de exclusão de produto:** Descreveria o fluxo para remover um produto do sistema, desde a requisição até a confirmação da exclusão no banco de dados.

### Desafio Final: Aprimorando a API

O "Desafio Final" proposto no README original são exercícios práticos para aprimorar a API, aplicando os conceitos de TDD e tratamento de exceções. Eles são cruciais para solidificar o aprendizado e tornar a API mais robusta. Vamos detalhá-los:

*   **Create (Criação):**
    *   **Mapear uma exceção, caso dê algum erro de inserção e capturar na controller:** Isso significa que, se ocorrer um problema ao tentar salvar um novo produto no banco de dados (por exemplo, dados inválidos, falha de conexão), a API deve ser capaz de identificar esse erro, transformá-lo em uma exceção específica e tratá-la na camada de `controllers` (onde as requisições são recebidas). O objetivo é retornar uma mensagem de erro clara e amigável para o usuário da API, em vez de um erro genérico do sistema.

*   **Update (Atualização):**
    *   **Modifique o método de patch para retornar uma exceção de Not Found, quando o dado não for encontrado:** Ao tentar atualizar um produto que não existe no banco de dados, a API deve lançar uma exceção de "Não Encontrado" (`Not Found`).
    *   **A exceção deve ser tratada na controller, pra ser retornada uma mensagem amigável pro usuário:** Assim como no desafio de criação, essa exceção de "Não Encontrado" deve ser capturada e tratada na camada de `controllers`, retornando uma mensagem de erro que seja fácil de entender para quem está usando a API.
    *   **Ao alterar um dado, a data de `updated_at` deve corresponder ao time atual, permitir modificar `updated_at` também:** Quando um produto é atualizado, o campo `updated_at` (data da última atualização) deve ser automaticamente preenchido com a data e hora atuais. Além disso, o desafio sugere que, em alguns casos, seja possível modificar manualmente esse campo, o que pode ser útil para fins de teste ou correção de dados.

*   **Filtros:**
    *   **Cadastre produtos com preços diferentes:** Para testar a funcionalidade de filtros, é necessário ter produtos com uma variedade de preços no banco de dados.
    *   **Aplique um filtro de preço, assim: `(price > 5000 and price < 8000)`:** Este desafio propõe a implementação de uma funcionalidade de busca que permita filtrar produtos por faixa de preço. Por exemplo, buscar todos os produtos cujo preço seja maior que 5000 e menor que 8000. Isso demonstra a capacidade da API de realizar consultas mais complexas no banco de dados.




## Preparando o Ambiente de Desenvolvimento

Para começar a trabalhar com a Store API, é fundamental configurar o ambiente de desenvolvimento corretamente. O projeto sugere o uso de **Pyenv** e **Poetry**, que são ferramentas excelentes para gerenciar versões do Python e dependências de projetos, respectivamente.

### Pyenv: Gerenciamento de Versões do Python

O Pyenv permite que você instale e gerencie múltiplas versões do Python em sua máquina, facilitando a alternância entre elas para diferentes projetos. Isso evita conflitos de dependências e garante que cada projeto utilize a versão específica do Python para a qual foi desenvolvido.

*   **Instalação do Pyenv:** As instruções de instalação variam de acordo com o seu sistema operacional. Geralmente, envolve clonar o repositório do Pyenv e adicionar algumas linhas ao seu arquivo de configuração do shell (`.bashrc`, `.zshrc`, etc.).
*   **Instalando uma versão do Python:** Com o Pyenv instalado, você pode facilmente instalar a versão do Python necessária para o projeto (por exemplo, `pyenv install 3.9.x`).
*   **Definindo a versão local:** Dentro do diretório do projeto, você pode definir a versão do Python a ser usada com `pyenv local 3.9.x`.

### Poetry: Gerenciamento de Dependências e Ambientes Virtuais

O Poetry é uma ferramenta moderna para gerenciamento de dependências e pacotes Python. Ele simplifica a criação de ambientes virtuais, a instalação de dependências e a publicação de pacotes.

*   **Instalação do Poetry:** Siga as instruções oficiais do Poetry para instalá-lo em seu sistema.
*   **Instalando dependências:** Dentro do diretório do projeto, com a versão correta do Python ativada pelo Pyenv, execute `poetry install` para instalar todas as dependências listadas no arquivo `pyproject.toml` do projeto.
*   **Executando comandos:** Você pode executar comandos dentro do ambiente virtual do Poetry usando `poetry run <comando>`, por exemplo, `poetry run pytest` para rodar os testes.

### Links Úteis de Documentação

Para aprofundar seus conhecimentos e consultar a documentação oficial das ferramentas e bibliotecas utilizadas neste projeto, recomendamos os seguintes links:

*   **FastAPI:** [https://fastapi.tiangolo.com/](https://fastapi.tiangolo.com/)
*   **MongoDB:** [https://www.mongodb.com/docs/](https://www.mongodb.com/docs/)
*   **Pytest:** [https://docs.pytest.org/](https://docs.pytest.org/)
*   **Pydantic:** [https://pydantic-docs.helpmanual.io/](https://pydantic-docs.helpmanual.io/)
*   **Pyenv:** [https://github.com/pyenv/pyenv](https://github.com/pyenv/pyenv)
*   **Poetry:** [https://python-poetry.org/docs/](https://python-poetry.org/docs/)

Esperamos que este README detalhado ajude qualquer pessoa a entender e começar a trabalhar com a Store API de forma eficiente!


