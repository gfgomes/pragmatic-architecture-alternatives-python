# Padrão 02 — Active Record (Catálogo de Produtos)

> **Caminho completo no repositório:** `examples/02-active-record-catalog/`

O próprio objeto `ProductRecord` encapsula seus dados, validações básicas e métodos de persistência (`save`, `find_by_sku`, `publish`, `archive`, `list_published`) — ideal para subdomínios de apoio centrados em CRUD.

## Mapa Completo de Caminhos

| Arquivo (caminho completo no repo) | Responsabilidade |
| :--- | :--- |
| `examples/02-active-record-catalog/product_record.py` | Active Record `ProductRecord` com validação e SQLite direto |
| `examples/02-active-record-catalog/test_product_record.py` | Testes de criação, publicação, arquivamento e filtros |

## Comando Pronto para Rodar

```powershell
python -m unittest discover -s examples/02-active-record-catalog -p "test_*.py" -v
```
