# Padrão 03 — Arquitetura em 3 Camadas Enxutas (Gestão de Cupons)

> **Caminho completo no repositório:** `examples/03-layered-lean-coupons/`

Separação clássica e limpa em **API (`api_fastapi.py`) → Service (`service.py`) → Repository (`repository.py`)**, sem explosão de DTOs nem interfaces vazias.

## Mapa Completo de Caminhos

| Arquivo (caminho completo no repo) | Camada | Responsabilidade |
| :--- | :--- | :--- |
| `examples/03-layered-lean-coupons/repository.py` | Data / Repository | SQLite direto + `@dataclass Coupon` |
| `examples/03-layered-lean-coupons/service.py` | Business / Service | Regras de criação, valor mínimo de pedido e resgate atômico |
| `examples/03-layered-lean-coupons/api_fastapi.py` | Web / Router | Endpoints FastAPI `/v1/coupons` e `/v1/coupons/{code}/apply` |
| `examples/03-layered-lean-coupons/test_coupons.py` | Tests | Testes da camada de serviço + SQLite `:memory:` |

## Comandos Prontos para Rodar

```powershell
# 1. Rodar testes (zero dependências externas)
python -m unittest discover -s examples/03-layered-lean-coupons -p "test_*.py" -v

# 2. (Opcional — após `pip install -e ".[web]"`) Subir API FastAPI na porta 8000
$env:PYTHONPATH = "examples/03-layered-lean-coupons"
uvicorn api_fastapi:app --reload --port 8000
```
