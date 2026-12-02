# Padrão 05 — Functional Core, Imperative Shell (Cálculo de Frete Regional)

> **Caminho completo no repositório:** `examples/05-functional-core-shipping/`

Separa 100% da lógica complexa de negócio (peso cúbico, regra de frete grátis, sobretaxa de item frágil, tabela regional e cálculo de data útil de entrega) em **funções puras** (`functional_core.py`) e mantém o banco de dados confinado em uma casca fina (`imperative_shell.py`).

## Mapa Completo de Caminhos

| Arquivo (caminho completo no repo) | Camada FCIS | Responsabilidade |
| :--- | :--- | :--- |
| `examples/05-functional-core-shipping/functional_core.py` | **Functional Core** | 100% funções puras e `@dataclass(frozen=True)` — zero I/O, zero `datetime.now()`, zero mocks |
| `examples/05-functional-core-shipping/imperative_shell.py` | **Imperative Shell** | Casca SQLite fina: lê tarifa regional → chama `calculate_shipping_quote()` → salva cotação |
| `examples/05-functional-core-shipping/test_shipping_fcis.py` | Tests | Testes unitários instantâneos do Core + teste integrado da Casca |

## Comando Pronto para Rodar

```powershell
python -m unittest discover -s examples/05-functional-core-shipping -p "test_*.py" -v
```
