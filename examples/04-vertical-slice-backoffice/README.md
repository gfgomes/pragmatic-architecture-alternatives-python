# Padrão 04 — Vertical Slice Architecture (Backoffice de E-Commerce)

> **Caminho completo no repositório:** `examples/04-vertical-slice-backoffice/`

Cada caso de uso do backoffice vive em **1 único arquivo autocontido** dentro de `features/`: input, validação, regra, SQL e output juntos — zero `God Service` e zero conflito de merge entre features.

## Mapa Completo de Caminhos

| Arquivo (caminho completo no repo) | Fatia / Papel |
| :--- | :--- |
| `examples/04-vertical-slice-backoffice/shared_db.py` | Apenas bootstrap mínimo de schema SQLite (sem lógica de negócio!) |
| `examples/04-vertical-slice-backoffice/features/create_product.py` | **Fatia 1:** Criar produto com preço e custo de aquisição |
| `examples/04-vertical-slice-backoffice/features/update_price.py` | **Fatia 2:** Alterar preço protegendo margem mínima + gravar histórico |
| `examples/04-vertical-slice-backoffice/features/sales_report.py` | **Fatia 3:** Relatório agregado via SQL puro (`GROUP BY`) — zero ORM, máxima performance |
| `examples/04-vertical-slice-backoffice/test_vertical_slices.py` | Testes cobrindo as 3 fatias independentes |

## Comando Pronto para Rodar

```powershell
python -m unittest discover -s examples/04-vertical-slice-backoffice -p "test_*.py" -v
```
