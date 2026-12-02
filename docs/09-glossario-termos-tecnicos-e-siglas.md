# 09 — Glossário Completo: Termos Técnicos, Siglas e Acrônimos (Do Zero)

> **Guia pensado do zero:** todo termo técnico de arquitetura, backoffice de e-commerce ou Python — e toda sigla usada neste handbook — está explicado aqui em linguagem direta.

---

## Parte 1 — Dicionário de Termos Técnicos (A–Z)

- **Active Record:** padrão onde o próprio objeto de dados (ex.: `ProductRecord`) carrega os métodos de validação e persistência (`save()`, `find_by_sku()`, `publish()`), sem separar repositório e entidade.
- **Big Rewrite:** tentativa arriscada de jogar fora e reescrever um sistema inteiro de uma vez. Em vez disso, adote *evolução progressiva* migrando apenas o módulo que ficou complexo.
- **Boilerplate:** código repetitivo e cerimonial (ex.: criar 5 interfaces e 4 DTOs idênticos) que não adiciona regra de negócio real.
- **Coesão (*Cohesion*):** grau em que coisas que mudam juntas moram perto umas das outras (forte em Vertical Slice Architecture).
- **Functional Core, Imperative Shell (FCIS):** arquitetura de 2 partes onde toda lógica de cálculo/decisão vive em **funções puras** (sem I/O) e uma casca fina (*Shell*) apenas lê dados do banco/rede, chama o núcleo e grava o resultado.
- **Função Pura (*Pure Function*):** função que, para as mesmas entradas, sempre retorna exatamente a mesma saída e não produz efeitos colaterais (não toca banco, disco, rede, variáveis globais ou relógio do sistema).
- **God Service:** anti-pattern onde um único arquivo `service.py` cresce para milhares de linhas acumulando dezenas de responsabilidades não relacionadas.
- **Monólito Modular:** aplicação publicada como um único serviço/processo, porém organizada internamente em módulos bem isolados que podem usar arquiteturas diferentes conforme a complexidade de cada um.
- **Onboarding (de Seller):** fluxo de cadastro, validação cadastral (CNPJ/documentos) e aprovação de um novo vendedor em um marketplace.
- **Over-Engineering:** aplicar arquitetura pesada (DDD completo, microserviços, mensageria complexa) em um problema simples que seria melhor resolvido com um código direto e limpo.
- **Peso Cúbico (Frete):** cálculo logístico usado por transportadoras para pacotes leves mas volumosos (`(altura * largura * comprimento) / fator_cubagem`), cobrando o maior valor entre o peso real e o peso cúbico.
- **Query Parametrizada:** consulta SQL onde os valores entram como parâmetros separados (`?` ou `%s`), nunca concatenados como string — proteção fundamental contra *SQL Injection*.
- **Regra dos Três (*Rule of Three*):** diretriz prática de refatoração — espere o mesmo padrão/regra se repetir 3 vezes antes de criar uma abstração compartilhada prematura.
- **Side Effect (Efeito Colateral):** qualquer interação com o mundo externo além de devolver um valor (escrever no banco, enviar HTTP/e-mail, ler `datetime.now()`, alterar estado global).
- **Subdomínio (Core / Supporting / Generic):** classificação estratégica de cada parte do negócio. Este handbook foca nos **Supporting** e **Generic** (onde simplicidade gera mais retorno).
- **Transaction Script:** padrão onde cada operação de negócio é uma função procedural direta executando validação + comandos SQL dentro de uma transação atômica.
- **Transação Atômica (`with conn:`):** bloco de banco de dados "tudo ou nada": se a segunda query falhar, a primeira é desfeita automaticamente (*rollback*).
- **Type Hints (Anotações de Tipo):** sintaxe do Python (`def f(x: int) -> str:`) que documenta contratos e permite checagem estática com `mypy` ou `pyright`.
- **Vertical Slice Architecture:** estilo de organização onde o código é fatiado **por caso de uso / feature** (`features/create_product.py`, `features/sales_report.py`), mantendo input, validação, SQL e saída juntos em cada fatia.

---

## Parte 2 — Todas as Siglas e Acrônimos (A–Z)

| Sigla | Significado por Extenso | Contexto Prático neste Handbook |
| :--- | :--- | :--- |
| **API** | *Application Programming Interface* | Endpoints HTTP (ex.: `/v1/coupons`) ou contratos Python entre módulos |
| **CCP** | *Common Closure Principle* | Princípio de coesão: agrupar o que muda junto (a base teórica do Vertical Slice Architecture) |
| **CEP** | *Código de Endereçamento Postal* | Prefixo postal usado no exemplo de cálculo de frete por região |
| **CI / CI/CD** | *Continuous Integration / Continuous Delivery* | Automação de testes e validação no GitHub Actions |
| **CNPJ** | *Cadastro Nacional da Pessoa Jurídica* | Identificador fiscal de empresas/sellers no Brasil (validado no exemplo de Onboarding) |
| **CRUD** | *Create, Read, Update, Delete* | Operações básicas de criação, leitura, atualização e remoção de registros |
| **CSV** | *Comma-Separated Values* | Planilha de texto separada por vírgulas (exemplo típico de script ETL / Transaction Script) |
| **DDD** | *Domain-Driven Design* | Modelagem centrada em domínios complexos (aprofundada no repositório parceiro) |
| **DTO** | *Data Transfer Object* | Objeto simples de transporte de dados entre camadas |
| **ETL** | *Extract, Transform, Load* | Rotinas de extração, transformação e carga de dados (caso clássico de Transaction Script) |
| **FCIS** | *Functional Core, Imperative Shell* | Padrão arquitetural separando funções puras (Core) de I/O fino (Shell) |
| **HTTP** | *Hypertext Transfer Protocol* | Protocolo web usado na borda FastAPI |
| **I/O** | *Input / Output* | Operações externas (banco, arquivo, rede) concentradas na casca imperativa |
| **JSON** | *JavaScript Object Notation* | Formato de payload da API REST |
| **KYC** | *Know Your Customer / Know Your Seller* | Processo de verificação cadastral/documental de novos vendedores antes de aprovar vendas |
| **MVP** | *Minimum Viable Product* | Produto mínimo viável focado em validar valor de negócio com velocidade |
| **ORM** | *Object-Relational Mapping* | Mapeador entre objetos Python e tabelas SQL (ex.: Django ORM, SQLAlchemy, SQLModel) |
| **PoEAA** | *Patterns of Enterprise Application Architecture* | Livro clássico de Martin Fowler que catalogou Transaction Script, Active Record e Domain Model |
| **PR** | *Pull Request* | Pedido de revisão e integração de código no GitHub |
| **REST** | *Representational State Transfer* | Estilo arquitetural para APIs HTTP |
| **SKU** | *Stock Keeping Unit* | Código único identificador de um produto no catálogo/estoque |
| **SQL** | *Structured Query Language* | Linguagem de consulta relacional usada nos exemplos com `sqlite3` |
| **VSA** | *Vertical Slice Architecture* | Arquitetura organizada por fatias verticais de casos de uso/features |

---

**Anterior:** [08 — Cookbook de Comandos Python](08-cookbook-comandos-python.md) | **Próximo:** [10 — Fontes e Leituras Recomendadas](10-fontes-e-leituras-recomendadas.md)
