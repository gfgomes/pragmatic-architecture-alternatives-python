# 05 — Vertical Slice Architecture (Uma Gaveta Pronta por Tarefa)

> **Analogia:** imagine guardar seus materiais escolares de dois jeitos diferentes:
> - **Jeito tradicional (por camadas):** uma gaveta só com capas, outra só com folhas, outra só com canetas. Para estudar Matemática, você precisa abrir **4 gavetas diferentes**.
> - **Vertical Slice (por funcionalidade):** uma pasta completa de **Matemática**, outra completa de **Português**, outra de **História**. Precisa mexer em "Relatório de Vendas"? Você abre **1 único arquivo** e tudo está lá!

---

## 1. Por Que Novatos (e Sêniores!) Adoram Vertical Slice

Em projetos com muitas telas ou endpoints (como um painel administrativo de E-Commerce), o jeito tradicional em camadas faz você pular entre 5 pastas diferentes toda vez que quer entender **uma única tela**.

No **Vertical Slice Architecture** (`examples/04-vertical-slice-backoffice/`), cada funcionalidade mora no seu próprio arquivo dentro de `features/`:

```text
examples/04-vertical-slice-backoffice/
├── shared_db.py                  # Apenas conexão/tabelas básicas
└── features/
    ├── create_product.py         # TUDO sobre criar produto (entrada + validação + SQL + saída)
    ├── update_price.py           # TUDO sobre mudar preço (regra de margem 10% + SQL + histórico)
    └── sales_report.py           # TUDO sobre relatório (1 query SQL GROUP BY super rápida!)
```

### Olha a mágica que acontece:
1. **Para entender ou consertar uma tela, você abre 1 arquivo só.**
2. **Cada arquivo usa só o que precisa:** `sales_report.py` faz uma query `SELECT ... GROUP BY` direta no banco (ultra-rápida!), sem precisar criar classe `Product` nem `Sale`! Já `update_price.py` protege a margem mínima de 10% e grava histórico.
3. **Se uma funcionalidade deixar de existir, você apaga 1 arquivo** — zero sobra esquecida pelo projeto.
4. **Duas pessoas trabalhando juntas quase nunca dão conflito de Git**, porque cada uma mexe no arquivo da sua própria feature.

---

## 2. Dica de Ouro para Não Estragar o Vertical Slice

> **Não tenha medo de repetir 3 linhas de código entre duas fatias diferentes!**

Iniciantes às vezes criam um arquivo `utils_tudo.py` tentando reaproveitar qualquer 2 linhas entre `create_product.py` e `update_price.py`. Isso volta a amarrar uma feature na outra! Só crie uma função compartilhada quando a **mesma regra exata** aparecer em **3 ou mais features** (*Regra dos Três*).

---

## 3. Rode Agora e Faça o Mini-Desafio

```powershell
python -m unittest discover -s examples/04-vertical-slice-backoffice -p "test_*.py" -v
```

**Mini-Desafio (5 min):** crie uma 4ª fatia em `examples/04-vertical-slice-backoffice/features/low_margin_products.py` com a função `handle_low_margin_products(conn, max_margin_pct=20.0)` que retorna todos os produtos cuja margem esteja abaixo de 20%, e adicione um teste em `test_vertical_slices.py`!

👉 Veja todos os caminhos em [`examples/04-vertical-slice-backoffice/README.md`](../examples/04-vertical-slice-backoffice/README.md).

---

**Anterior:** [04 — 3 Camadas Enxutas](04-layered-service-layer-enxuto.md) | **Próximo:** [06 — Functional Core, Imperative Shell (A Calculadora e o Mensageiro)](06-functional-core-imperative-shell.md)
