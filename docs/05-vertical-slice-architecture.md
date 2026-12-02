# 05 — Vertical Slice Architecture (Organizar por Caso de Uso)

> **Referência:** Jimmy Bogard (*Vertical Slice Architecture*) + Simon Brown (*Package by Feature* — Cap. 34 de *Clean Architecture*).

> **Por que tantos times experientes estão trocando Camadas Horizontais por Vertical Slices:** em uma arquitetura tradicional em camadas, adicionar **1 única feature** obriga você a abrir e editar 5 pastas diferentes (`routes/`, `schemas/`, `services/`, `repositories/`, `models/`). Em **Vertical Slice Architecture**, **tudo o que pertence a uma feature mora junto em uma única fatia vertical independente**.

---

## 1. Camadas Horizontais vs. Fatias Verticais

```mermaid
flowchart TB
    subgraph HORIZ["Camadas Horizontais (Alto acoplamento entre features)"]
        R["routes/ (todas as features juntas)"] --> S["services/ (God Service)"] --> D["repositories/ (God Repo)"]
    end

    subgraph VSA["Vertical Slice Architecture (Alta coesão · Baixo acoplamento)"]
        F1["features/create_product.py<br/>(Input + Validação + SQL + Output)"]
        F2["features/update_price.py<br/>(Input + Regra + SQL + Histórico)"]
        F3["features/sales_report.py<br/>(Filtro + Query SQL agregada otimizada)"]
    end
```

---

## 2. Os 4 Superpoderes do Vertical Slice Architecture

1. **Cada fatia escolhe o nível de complexidade certo para ela:**
   - `features/sales_report.py` faz uma **query SQL direta agregada** (`SELECT ... GROUP BY ...`) — zero ORM, zero entidade, máxima performance!
   - `features/create_product.py` usa validação simples + `INSERT`.
   - `features/update_price.py` aplica regra de margem mínima e grava histórico de auditoria.
   - Se amanhã `features/apply_dynamic_pricing/` ficar super complexo, **só essa fatia** usa regras ricas/DDD, sem obrigar o resto do sistema a carregar essa cerimônia!
2. **Zero conflito de merge entre desenvolvedores:** dev A trabalha em `features/create_product.py` e dev B em `features/sales_report.py` — eles quase nunca tocam no mesmo arquivo!
3. **Deletar código fica trivial:** uma feature morreu? Apague 1 arquivo/pasta e acabou — sem código morto esquecido em 4 camadas.
4. **Coesão máxima (CCP na veia):** tudo que muda junto está lado a lado na mesma tela do editor.

---

## 3. Regra de Ouro do Vertical Slice: "Duplicar um pouco é melhor que acoplar errado"

- **Não crie um `shared_services.py` gigante** tentando reaproveitar tudo entre fatias — isso recria o acoplamento horizontal!
- Compartilhe apenas infraestrutura básica (`shared_db.py` com conexão/schema) ou **funções puras genuinamente universais** (ex.: validação de moeda/centavos).
- Só extraia um helper compartilhado quando a **mesma regra de negócio exata** aparecer em **3 ou mais fatias** (Regra dos Três).

Veja o exemplo completo executável com 3 fatias reais de **Backoffice de E-Commerce** (`create_product`, `update_price`, `sales_report`) em:
👉 [`examples/04-vertical-slice-backoffice/`](../examples/04-vertical-slice-backoffice/README.md)

---

**Anterior:** [04 — 3 Camadas Enxutas](04-layered-service-layer-enxuto.md) | **Próximo:** [06 — Functional Core, Imperative Shell (Testabilidade Máxima com Mínimo Boilerplate)](06-functional-core-imperative-shell.md)
