# 02 — Transaction Script (A Receita de Bolo Passo a Passo)

> **Analogia:** pense em uma **receita de bolo**. Passo 1: confira se tem os ingredientes (validação). Passo 2: misture e leve ao forno (grava no banco). Passo 3: entregue o bolo pronto (retorna o resultado). **Uma função faz o passo a passo inteiro do começo ao fim.**

---

## 1. O Que É na Prática?

Em vez de criar várias classes e camadas, cada ação do sistema é **uma função Python comum e direta**.

No nosso exemplo real — **cadastro e aprovação de vendedores (Sellers) em um Marketplace** — temos apenas 3 funções em **1 único arquivo** (`examples/01-transaction-script-seller-onboarding/seller_onboarding.py`):
- `register_seller(...)` → valida nome, e-mail e CNPJ (14 dígitos), salva o vendedor como `PENDING_KYC` *(aguardando conferência de documentos)* e grava uma linha no histórico de auditoria.
- `approve_seller(...)` → confere se o vendedor existe e está esperando aprovação, muda para `ACTIVE` e grava quem aprovou.
- `suspend_seller(...)` → exige um motivo obrigatório, muda para `SUSPENDED` e grava o motivo.

```mermaid
flowchart LR
    A["1. Chegam os dados<br/>(nome, CNPJ, e-mail)"] --> B["2. Valida tudo<br/>(CNPJ tem 14 dígitos?)"]
    B --> C["3. Abre transação SQL<br/>(salva vendedor + salva log)"]
    C --> D["4. Devolve o vendedor criado"]
```

---

## 2. O Segredo de Ouro: A Transação "Tudo ou Nada" (`with conn:`)

Repare neste trecho real de `examples/01-transaction-script-seller-onboarding/seller_onboarding.py`:

```python
with conn:
    conn.execute(
        "INSERT INTO sellers (seller_id, legal_name, cnpj, email, status) VALUES (?, ?, ?, ?, ?)",
        (seller_id, clean_name, clean_cnpj, email.strip().lower(), "PENDING_KYC"),
    )
    conn.execute(
        "INSERT INTO seller_audit_log (seller_id, action, actor) VALUES (?, ?, ?)",
        (seller_id, "REGISTERED", "self-service"),
    )
```

- **Por que o `with conn:` importa?** Ele garante **"tudo ou nada"**: se o segundo `INSERT` (o log de auditoria) der erro, o primeiro `INSERT` (o vendedor) é **desfeito automaticamente**. O banco nunca fica pela metade!
- **Por que usamos `?` no SQL em vez de `f"VALUES ('{cnpj}')"`?** Porque passar os valores separados (`?`) impede invasores de injetarem comandos maliciosos no banco (*SQL Injection*).

---

## 3. Quando Usar e Quando Parar de Usar

- **Use sem medo quando:** o fluxo é curto e linear (10 a 50 linhas por função), como cadastro, aprovação simples, envio de e-mail, importação de arquivo CSV ou robô agendado.
- **Sinal de alerta (hora de mudar):** quando você perceber que copiou e colou os mesmos `if`s de validação em 4 ou 5 funções diferentes.

### Erro Comum de Iniciantes
Escrever **uma única função gigante de 400 linhas** fazendo 5 coisas diferentes. Transaction Script bom tem **várias funções curtinhas e fáceis de ler** (uma por ação).

---

## 4. Rode Agora e Faça o Mini-Desafio

```powershell
python -m unittest discover -s examples/01-transaction-script-seller-onboarding -p "test_*.py" -v
```

**Mini-Desafio (5 min):** abra `examples/01-transaction-script-seller-onboarding/seller_onboarding.py` e crie uma 4ª função `reactivate_seller(conn, seller_id, actor)` que só permite reativar um vendedor que esteja com status `'SUSPENDED'`, gravando `"REACTIVATED"` no `seller_audit_log`. Depois adicione um teste em `test_seller_onboarding.py`!

👉 Veja todos os caminhos em [`examples/01-transaction-script-seller-onboarding/README.md`](../examples/01-transaction-script-seller-onboarding/README.md).

---

**Anterior:** [01 — Como Escolher a Arquitetura](01-matriz-de-decisao-quando-nao-usar-ddd.md) | **Próximo:** [03 — Active Record (A Ficha Inteligente)](03-active-record.md)
