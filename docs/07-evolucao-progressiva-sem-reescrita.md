# 07 — Evolução Progressiva Sem Reescrita (Do Simples ao DDD)

> **O maior medo de quem escolhe uma arquitetura simples:** *"E se o sistema crescer muito depois? Vou ter que reescrever tudo do zero?"*
> **Resposta curta:** **NÃO**, desde que você saiba reconhecer os **gatilhos objetivos** de evolução e migre **um módulo/fatia de cada vez** (nunca o repositório inteiro em um "Big Rewrite").

---

## 1. A Escada de Evolução Arquitetural

```mermaid
flowchart LR
    S1["1. Transaction Script<br/>(1 função + SQL)"] -->|"Mesma regra repetida<br/>em 3+ lugares"| S2["2. Active Record ou<br/>3 Camadas Enxutas"]
    S2 -->|"Features crescendo<br/>e gerando conflito de merge"| S3["3. Vertical Slice<br/>(1 arquivo por caso de uso)"]
    S3 -->|"Cálculos/regras puras<br/>ficando complexas"| S4["4. Functional Core<br/>dentro da fatia"]
    S4 -->|"Invariantes críticas,<br/>dinheiro/estoque/múltiplos contextos"| S5["5. DDD + Clean Architecture<br/>SÓ nesse módulo crítico!"]
```

---

## 2. Sinais Concretos (Gatilhos) para Subir um Degrau

| Você está em... | Sinal de dor real no dia a dia | Próximo passo cirúrgico (sem reescrever o resto!) |
| :--- | :--- | :--- |
| **Transaction Script** | Copiou a mesma validação de CNPJ/preço em 4 funções diferentes | Extraia as validações para um **Active Record** ou uma função pura compartilhada |
| **Active Record** | `.save()` tem efeitos colaterais demais ou 1 tabela não representa mais o caso de uso | Mova a orquestração para um **Service** (3 Camadas) ou **Vertical Slice** |
| **3 Camadas Enxutas** | `coupon_service.py` passou de 600 linhas e todo PR dá conflito de merge | Quebre por caso de uso em **Vertical Slices** (`features/create_coupon.py`, `features/redeem_coupon.py`, `features/coupon_report.py`) |
| **Vertical Slice** | Precisa criar 8 mocks de banco só para testar um cálculo complexo de frete/imposto | Extraia o cálculo para um **Functional Core** (`functional_core.py`) puro sem I/O |
| **Functional Core / Vertical Slice** | O módulo virou **Core Domain** (dinheiro real, concorrência de estoque, integração com outros times/contextos) | Promova **apenas esse módulo** para **DDD + Clean Architecture** (Aggregate + Ports + ACL + Fitness Function via AST) seguindo o [DDD & Clean Architecture Handbook](https://github.com/gfgomes/ddd-clean-architecture-python-handbook)! |

---

## 3. Regra de Ouro da Coexistência

Um sistema profissional **não precisa ser homogêneo**! Dentro do mesmo repositório Python (Monólito Modular), você pode ter:
- `src/backoffice/features/` em **Vertical Slice**
- `src/shipping/` em **Functional Core, Imperative Shell**
- `src/seller_onboarding/` em **Transaction Script**
- `src/checkout/` e `src/payments/` em **DDD + Clean Architecture**

Cada parte paga **exatamente** o nível de complexidade que o seu problema real exige — nem mais, nem menos.

---

**Anterior:** [06 — Functional Core, Imperative Shell](06-functional-core-imperative-shell.md) | **Próximo:** [08 — Cookbook de Comandos Python (Do Zero)](08-cookbook-comandos-python.md)
