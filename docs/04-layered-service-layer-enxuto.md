# 04 — Arquitetura em 3 Camadas Enxutas (Router → Service → Repository)

> **O "feijão com arroz" bem feito:** quando Transaction Script ou Active Record já começam a misturar HTTP com SQL, mas Clean Architecture + DDD completo ainda seria exagero, a arquitetura em **3 Camadas Enxutas** oferece organização cristalina com quase zero burocracia.

---

## 1. Anatomia das 3 Camadas Pragmáticas

```mermaid
flowchart LR
    API["1. API / Router (api_fastapi.py)<br/>Valida HTTP + chama Service"] --> SVC["2. Service (service.py)<br/>Regras simples + orquestração"]
    SVC --> REPO["3. Repository (repository.py)<br/>SQL limpo + retorna dataclasses"]
    REPO <--> DB[("Banco de Dados")]
```

### Qual a diferença prática para Clean Architecture completa?
1. **Sem camada separada de Ports/Protocols obrigatória:** o `Service` recebe o `CouponRepository` direto (em Python, você ainda pode passar um substituto em testes ou usar SQLite `:memory:` em 1ms!).
2. **Sem duplicação tripla de DTOs:** `Coupon` é uma única `@dataclass` usada entre `repository.py` e `service.py` — só a borda HTTP (`api_fastapi.py`) tem seu schema Pydantic de request.
3. **Sem Aggregates / Domain Events / ACL** quando o domínio não precisa disso.

---

## 2. Como Evitar o "God Service" nas 3 Camadas

O maior risco da arquitetura em camadas é todo código novo cair dentro de um único `ecommerce_service.py` de 2.000 linhas. Evite isso com 3 regras simples:
1. **1 Service por recurso/subdomínio pequeno** (`coupon_service.py`, `catalog_service.py`), nunca um `app_service.py` gigante.
2. **Zero objetos HTTP (`Request`, `HTTPException`) dentro do `service.py`** — levante exceções Python simples (`CouponNotFoundError`, `CouponExpiredError`) e deixe o router traduzir para `404`/`422`.
3. **Quando um recurso crescer além de 6–8 endpoints independentes**, migre o módulo para **Vertical Slice Architecture** (próximo capítulo!).

Veja o exemplo completo executável de **Gestão de Cupons Promocionais** (incluindo borda FastAPI) em:
👉 [`examples/03-layered-lean-coupons/`](../examples/03-layered-lean-coupons/README.md)

---

**Anterior:** [03 — Active Record](03-active-record.md) | **Próximo:** [05 — Vertical Slice Architecture (Organizar por Feature / Caso de Uso)](05-vertical-slice-architecture.md)
