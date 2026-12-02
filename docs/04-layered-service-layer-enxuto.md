# 04 — 3 Camadas Enxutas (O Atendente, o Gerente e o Estoquista)

> **Analogia:** imagine uma loja bem organizada com **3 pessoas**, cada uma com um papel claro:
> 1. **Atendente (`api_fastapi.py`):** fala com o cliente na porta (recebe o JSON da internet e devolve o status HTTP `200`, `404` ou `422`). **Não decide regras.**
> 2. **Gerente (`service.py`):** sabe as regras da loja (*"o cupom só vale em pedidos acima de R$ 100"*, *"desconto máximo é 90%"*). **Não sabe nada de HTTP nem de SQL.**
> 3. **Estoquista (`repository.py`):** sabe abrir o banco de dados, buscar e salvar linhas com SQL. **Não inventa regras de negócio.**

---

## 1. Como as 3 Camadas Conversam

```mermaid
flowchart LR
    AT["1. Atendente (api_fastapi.py)<br/>Recebe HTTP e devolve resposta"] --> GER["2. Gerente (service.py)<br/>Valida regras de cupom"]
    GER --> EST["3. Estoquista (repository.py)<br/>Executa SQL no banco"]
    EST <--> DB[("Banco SQLite / Postgres")]
```

Olhe por que isso é tão bom para quem está começando a construir APIs:
- **Testar fica super fácil:** você consegue testar o **Gerente (`service.py`)** direto em Python, sem precisar subir o servidor FastAPI nem fazer requisições HTTP!
- **Código organizado sem exagero:** são apenas **3 arquivos** fáceis de navegar em `examples/03-layered-lean-coupons/` — sem criar 15 interfaces ou 10 classes extras de DTO.

---

## 2. Regra de Ouro que Evita Bagunça

> **Nunca coloque `HTTPException` (do FastAPI) dentro do `service.py`!**

Por quê? Porque se amanhã você quiser usar o mesmo `CouponService` dentro de um script de terminal ou de um robô agendado, ele não depende da internet. No `service.py`, levante erros simples do Python (`CouponNotFoundError`, `CouponRuleViolationError`). Quem traduz esses erros para `404` ou `422` é o **Atendente (`api_fastapi.py`)**.

### Erro Comum de Iniciantes ("God Service")
Colocar **toda a loja inteira** (cupons + produtos + usuários + entregas + pagamentos) dentro de um único `main_service.py` de 2.000 linhas. Em vez disso, faça **1 Service pequeno por assunto** (`coupon_service.py`, `catalog_service.py`).

---

## 3. Rode Agora e Faça o Mini-Desafio

```powershell
python -m unittest discover -s examples/03-layered-lean-coupons -p "test_*.py" -v
```

**Mini-Desafio (5 min):** em `examples/03-layered-lean-coupons/service.py`, adicione um método `deactivate_coupon(code)` (e o `UPDATE coupons SET active = 0` no `repository.py`). Depois escreva um teste em `test_coupons.py` provando que tentar aplicar um cupom desativado lança `CouponNotFoundError`.

👉 Veja todos os caminhos em [`examples/03-layered-lean-coupons/README.md`](../examples/03-layered-lean-coupons/README.md).

---

**Anterior:** [03 — Active Record](03-active-record.md) | **Próximo:** [05 — Vertical Slice Architecture (Uma Gaveta Pronta por Tarefa)](05-vertical-slice-architecture.md)
