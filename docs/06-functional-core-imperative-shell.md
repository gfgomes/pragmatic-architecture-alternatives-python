# 06 — Functional Core, Imperative Shell (Testabilidade Máxima, Zero Boilerplate)

> **Referência:** Gary Bernhardt (*Boundaries*, 2012) — um dos padrões mais adorados em Python moderno por entregar **quase todos os benefícios de testabilidade da Clean Architecture com 1/5 do número de arquivos e zero mocks!**

---

## 1. A Ideia em Uma Frase

Separe seu código em **apenas 2 partes**:

1. **Functional Core (`functional_core.py`):** 100% **funções puras** + `@dataclass(frozen=True)`. Recebe dados imutáveis, calcula a decisão/resultado e devolve dados imutáveis. **Zero banco, zero HTTP, zero `datetime.now()`, zero `random`, zero mocks nos testes!**
2. **Imperative Shell (`imperative_shell.py`):** uma casca fina e burra que faz o I/O — **lê** os dados do banco/HTTP → **chama** o Functional Core → **salva/envia** o resultado.

```mermaid
flowchart LR
    subgraph SHELL["Imperative Shell (I/O fino — sem 'if' complexo)"]
        R["1. Lê tabela de frete e CEP do banco"]
        W["3. Salva cotação gerada no banco"]
    end

    subgraph CORE["Functional Core (100% Funções Puras · Testado em < 1ms)"]
        FN["2. calculate_shipping_quote(cart, rate_table, today)<br/>Peso cúbico, frete grátis, sobretaxa frágil, prazo útil"]
    end

    R --> FN --> W
```

---

## 2. Por Que FCIS É Tão Bom em Python (e Quando Bate Clean Architecture Clássica)

| Comparativo | Clean Architecture Clássica | Functional Core, Imperative Shell (FCIS) |
| :--- | :--- | :--- |
| **Testes sem banco/mocks** | Precisa criar `Protocol` + `InMemoryFake` + injetar no Use Case | **Chame a função pura direto:** `calculate_shipping_quote(cart, table)` — 3 linhas de teste! |
| **Número de arquivos** | 5–8 arquivos por módulo | **2 arquivos** (`functional_core.py` + `imperative_shell.py`) |
| **Controle de tempo / aleatoriedade** | Injetar interface `ClockPort` | Passe `today: date` como parâmetro simples da função! |
| **Melhor uso real no E-Commerce** | Fluxos com estado transacional longo (Checkout + Estoque + Ledger) | **Cálculo de Frete, Impostos, Precificação Dinâmica, Regras de Cupom, Score Antifraude, Agendamento** |

> **Dica de Ouro:** mesmo dentro de projetos grandes com DDD ou Vertical Slice, usar **Functional Core** para regras de cálculo e decisão torna os testes 10x mais simples e confiáveis!

Veja o exemplo completo executável de **Cálculo de Frete Regional, Peso Cúbico, Frete Grátis e Sobretaxa de Frágil** em:
👉 [`examples/05-functional-core-shipping/`](../examples/05-functional-core-shipping/README.md)

---

**Anterior:** [05 — Vertical Slice Architecture](05-vertical-slice-architecture.md) | **Próximo:** [07 — Evolução Progressiva Sem Reescrita (Do Simples ao DDD)](07-evolucao-progressiva-sem-reescrita.md)
