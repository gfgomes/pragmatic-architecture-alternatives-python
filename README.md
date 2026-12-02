<div align="center">

# Pragmatic Architecture Alternatives (Python)

**Guia Completo de Arquiteturas Simples e Profissionais — Quando NÃO Usar DDD nem Clean Architecture Pesada (com Exemplos Executáveis em Python Limpo)**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](docs/08-cookbook-comandos-python.md)
[![Patterns](https://img.shields.io/badge/Patterns-5%20Pragmatic%20Architectures-1A7F37?style=for-the-badge)](docs/01-matriz-de-decisao-quando-nao-usar-ddd.md)
[![Zero Overengineering](https://img.shields.io/badge/Philosophy-Zero%20Over--Engineering-6E40C9?style=for-the-badge)](docs/07-evolucao-progressiva-sem-reescrita.md)
[![Companion](https://img.shields.io/badge/Companion-DDD%20%2B%20Clean%20Handbook-BF8700?style=for-the-badge)](https://github.com/gfgomes/ddd-clean-architecture-python-handbook)

[Matriz de Decisão](docs/01-matriz-de-decisao-quando-nao-usar-ddd.md) · [Evolução Sem Reescrita](docs/07-evolucao-progressiva-sem-reescrita.md) · [Cookbook de Comandos](docs/08-cookbook-comandos-python.md) · [Glossário do Zero](docs/09-glossario-termos-tecnicos-e-siglas.md) · [Exemplos Executáveis](examples/README.md)

</div>

---

> [!IMPORTANT]
> **Par oficial do [DDD & Clean Architecture Handbook (Python)](https://github.com/gfgomes/ddd-clean-architecture-python-handbook):**
> Em qualquer empresa real, **70% a 80% do código não precisa de DDD completo nem de 4 camadas cerimoniais**. Este guia apresenta as **5 melhores arquiteturas pragmáticas e enxutas** para subdomínios simples/de apoio, MVPs, backoffices e algoritmos puros — usando **subdomínios reais de E-Commerce** (*Onboarding de Sellers, Catálogo de Produtos, Gestão de Cupons, Relatórios de Vendas e Cálculo de Frete Regional*), **100% executáveis e testados em Python**.

## Mapa de Escolha Rápida

```mermaid
flowchart LR
    Q["Qual é a natureza do módulo?"] --> P1["Fluxo linear / script / job<br/>→ Transaction Script"]
    Q --> P2["CRUD direto centrado em tabela<br/>→ Active Record"]
    Q --> P3["API clássica com regras leves<br/>→ 3 Camadas Enxutas"]
    Q --> P4["Backoffice com muitas features<br/>→ Vertical Slice Architecture"]
    Q --> P5["Cálculo/decisão pura complexa<br/>→ Functional Core / Imperative Shell"]
    Q -.->|"Core Domain crítico<br/>(dinheiro/estoque)"| DDD["DDD + Clean Architecture<br/>(repositório parceiro)"]
```

---

## Índice Completo da Documentação (10 Capítulos)

| # | Capítulo | O que você vai dominar |
| :-: | :--- | :--- |
| **01** | [Matriz de Decisão: Quando NÃO Usar DDD](docs/01-matriz-de-decisao-quando-nao-usar-ddd.md) | Árvore de decisão objetiva e tabela comparativa das 5 alternativas × DDD completo |
| **02** | [Transaction Script](docs/02-transaction-script.md) | Funções procedurais limpas + transação SQL atômica (Fowler / Khononov) |
| **03** | [Active Record](docs/03-active-record.md) | Objeto + validação + persistência juntos sem cerimônia (Fowler / Django / SQLModel) |
| **04** | [3 Camadas Enxutas (Router → Service → Repo)](docs/04-layered-service-layer-enxuto.md) | Organização clássica sem explosão de DTOs nem interfaces vazias |
| **05** | [Vertical Slice Architecture](docs/05-vertical-slice-architecture.md) | Organizar por caso de uso/feature isolada com zero conflito de merge (Jimmy Bogard) |
| **06** | [Functional Core, Imperative Shell](docs/06-functional-core-imperative-shell.md) | Testabilidade de Clean Architecture em < 1ms com 1/5 do boilerplate (Gary Bernhardt) |
| **07** | [Evolução Progressiva Sem Reescrita](docs/07-evolucao-progressiva-sem-reescrita.md) | Sinais concretos para subir 1 degrau cirurgicamente sem "Big Rewrite" |
| **08** | [Cookbook de Comandos Python (Do Zero)](docs/08-cookbook-comandos-python.md) | Exemplo real pronto para cada comando (`unittest`, `pytest`, `ruff`, `uvicorn`/FastAPI) |
| **09** | [Glossário Completo: Termos Técnicos e Siglas](docs/09-glossario-termos-tecnicos-e-siglas.md) | **Do zero:** termos técnicos em linguagem direta + todas as siglas A–Z |
| **10** | [Fontes e Leituras Recomendadas](docs/10-fontes-e-leituras-recomendadas.md) | Fowler (PoEAA), Khononov, Bogard, Bernhardt, Simon Brown e *Cosmic Python* |

---

## 5 Exemplos Executáveis em Python Limpo ([`examples/`](examples/README.md))

| # | Caminho Completo no Repositório | Padrão | Domínio Real de E-Commerce |
| :-: | :--- | :--- | :--- |
| **01** | [`examples/01-transaction-script-seller-onboarding/`](examples/01-transaction-script-seller-onboarding/README.md) | **Transaction Script** | Onboarding de Seller + KYC + log de auditoria em transação SQLite |
| **02** | [`examples/02-active-record-catalog/`](examples/02-active-record-catalog/README.md) | **Active Record** | Catálogo de Produtos (CRUD, validação, publicação e arquivamento) |
| **03** | [`examples/03-layered-lean-coupons/`](examples/03-layered-lean-coupons/README.md) | **3 Camadas Enxutas** | Gestão de Cupons (`repository.py` + `service.py` + `api_fastapi.py`) |
| **04** | [`examples/04-vertical-slice-backoffice/`](examples/04-vertical-slice-backoffice/README.md) | **Vertical Slice Architecture** | Backoffice com 3 fatias independentes (`create_product`, `update_price`, `sales_report`) |
| **05** | [`examples/05-functional-core-shipping/`](examples/05-functional-core-shipping/README.md) | **Functional Core, Imperative Shell** | Cálculo de Frete Regional, Peso Cúbico, Frete Grátis e Sobretaxa Frágil |

---

## Quickstart de 10 Segundos (Zero Dependências Externas!)

```powershell
python -m unittest discover -s examples/01-transaction-script-seller-onboarding -p "test_*.py" -v
python -m unittest discover -s examples/02-active-record-catalog -p "test_*.py" -v
python -m unittest discover -s examples/03-layered-lean-coupons -p "test_*.py" -v
python -m unittest discover -s examples/04-vertical-slice-backoffice -p "test_*.py" -v
python -m unittest discover -s examples/05-functional-core-shipping -p "test_*.py" -v
```
