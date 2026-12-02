# 02 — Transaction Script (O Poder da Simplicidade Linear)

> **Referências:** Martin Fowler (*Patterns of Enterprise Application Architecture*) · Vlad Khononov (*Learning Domain-Driven Design*, Cap. 5).

---

## 1. O Que É Transaction Script?

É o padrão mais simples e subestimado da engenharia de software: **cada operação de negócio é uma função procedural direta** que:
1. Valida a entrada,
2. Executa as operações no banco dentro de **uma transação atômica** (`with conn:`),
3. Retorna o resultado.

Sem hierarquia de classes, sem fábricas, sem 4 camadas de DTOs. **Qualquer desenvolvedor júnior entende o arquivo inteiro em 2 minutos.**

```mermaid
flowchart LR
    IN["Entrada (dados do Seller)"] --> FN["Função register_seller(conn, ...)"]
    FN --> VAL["1. Valida CNPJ/e-mail"]
    VAL --> TX["2. Transação SQL (INSERT seller + INSERT audit_log)"]
    TX --> OUT["3. Retorna dict / dataclass"]
```

---

## 2. Quando Usar (e Quando Evitar)

### Use Transaction Script quando:
- O fluxo é **linear e procedimental** (ex.: cadastrar seller, importar planilha CSV de preços, processar webhook simples, gerar relatório diário, rodar job de limpeza).
- O time precisa entregar rápido sem dívida de abstração prematura.
- Cada transação tem regras simples que não precisam ser reaproveitadas em 10 lugares diferentes.

### Evite Transaction Script quando:
- Você percebe que está **copiando e colando as mesmas regras de negócio** entre 5 ou 6 funções diferentes (sinal de que está na hora de extrair um **Functional Core** ou **Domain Model**).

---

## 3. Como Deixar um Transaction Script Profissional em Python

"Simples" **não** significa "bagunçado". Um Transaction Script profissional segue 4 regras:
1. **Funções pequenas e coesas** com *type hints* claros (`def approve_seller(conn: sqlite3.Connection, seller_id: str, reviewer: str) -> SellerRecord:`).
2. **Transação explícita** (`with conn:`) — nunca deixe metade gravada se a segunda query falhar!
3. **Queries parametrizadas** (`?` / `%s`) — zero concatenação de strings SQL.
4. **Testes automatizados rápidos** usando SQLite `:memory:`.

Veja o exemplo completo executável em:
👉 [`examples/01-transaction-script-seller-onboarding/`](../examples/01-transaction-script-seller-onboarding/README.md)

---

**Anterior:** [01 — Matriz de Decisão](01-matriz-de-decisao-quando-nao-usar-ddd.md) | **Próximo:** [03 — Active Record (Objeto + Persistência Sem Cerimônia)](03-active-record.md)
