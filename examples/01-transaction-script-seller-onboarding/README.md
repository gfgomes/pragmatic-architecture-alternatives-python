# Padrão 01 — Transaction Script (Onboarding de Seller)

> **Caminho completo no repositório:** `examples/01-transaction-script-seller-onboarding/`

Fluxo linear de cadastro, aprovação KYC e suspensão de vendedores em um marketplace usando funções diretas + transação atômica SQLite (`with conn:`) — zero boilerplate.

## Mapa Completo de Caminhos

| Arquivo (caminho completo no repo) | Responsabilidade |
| :--- | :--- |
| `examples/01-transaction-script-seller-onboarding/seller_onboarding.py` | Funções procedurais diretas (`register_seller`, `approve_seller`, `suspend_seller`) + auditoria na mesma transação |
| `examples/01-transaction-script-seller-onboarding/test_seller_onboarding.py` | Testes automatizados em SQLite `:memory:` |

## Comando Pronto para Rodar

```powershell
python -m unittest discover -s examples/01-transaction-script-seller-onboarding -p "test_*.py" -v
```
