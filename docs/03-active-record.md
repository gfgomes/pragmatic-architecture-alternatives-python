# 03 — Active Record (Objeto + Persistência Sem Cerimônia)

> **Referências:** Martin Fowler (*PoEAA*) · Vlad Khononov (*Learning DDD*, Cap. 5) · Filosofia do Django ORM / Rails / SQLModel.

---

## 1. O Que É Active Record?

No padrão **Active Record**, **o próprio objeto que representa uma linha do banco também sabe se validar, salvar, buscar e atualizar** (`product.save(conn)`, `Product.find_by_sku(conn, "SKU-1")`, `product.publish(conn)`).

Enquanto em Clean Architecture + DDD você separa `Product` (domínio) + `ProductRepository` (contrato) + `SQLiteProductRepository` (adaptador) + `ProductMapper` (4 arquivos), no Active Record tudo vive em **1 único módulo limpo**!

```mermaid
flowchart LR
    CALLER["Rota HTTP / Script"] --> AR["ProductRecord<br/>(dados + validação + publish() + save() + find_by_sku())"]
    AR <--> DB[("Tabela products (SQLite / PostgreSQL)")]
```

---

## 2. Quando Active Record Brilha (e Quando Vira Armadilha)

### Excelente para:
- **Subdomínios centrados em dados (CRUD estruturado):** Catálogo de Produtos (criar, editar descrição, publicar, arquivar, buscar por categoria), cadastro de clientes, endereços, configurações de loja.
- **Prototipagem séria e MVPs** que podem ficar meses em produção antes de precisar de algo maior.
- Projetos em **Django** ou **SQLModel**, onde o próprio framework já entrega Active Record idiomático.

### Armadilhas (sinais de que o Active Record ficou pequeno):
- Um único método `.save()` começa a disparar 8 *side effects* ocultos (envia e-mail, debita estoque, chama gateway de pagamento, atualiza outra tabela).
- A classe passa de ~250 linhas misturando consultas de relatório complexas com regras financeiras críticas.
- **Solução quando chegar nesse ponto:** mantenha o Active Record no catálogo e extraia **apenas a lógica complexa** para um serviço/módulo dedicado!

Veja o exemplo completo executável de **Catálogo de Produtos** em:
👉 [`examples/02-active-record-catalog/`](../examples/02-active-record-catalog/README.md)

---

**Anterior:** [02 — Transaction Script](02-transaction-script.md) | **Próximo:** [04 — Arquitetura em 3 Camadas Enxutas (Router → Service → Repository)](04-layered-service-layer-enxuto.md)
