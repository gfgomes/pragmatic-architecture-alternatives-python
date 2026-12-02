# Exemplos Executáveis — 5 Arquiteturas Pragmáticas em Python

> Todos os exemplos usam **subdomínios reais de E-Commerce** (zero TODO list!) e rodam direto com **Python 3.10+ puro** (`sqlite3` + `unittest` da biblioteca padrão).
>
> **Apoio:** [08 — Cookbook de Comandos](../docs/08-cookbook-comandos-python.md) · [09 — Glossário do Zero](../docs/09-glossario-termos-tecnicos-e-siglas.md)

| # | Caminho Completo no Repositório | Padrão | Comando para Rodar Testes |
| :-: | :--- | :--- | :--- |
| **01** | [`examples/01-transaction-script-seller-onboarding/`](01-transaction-script-seller-onboarding/README.md) | **Transaction Script** | `python -m unittest discover -s examples/01-transaction-script-seller-onboarding -p "test_*.py" -v` |
| **02** | [`examples/02-active-record-catalog/`](02-active-record-catalog/README.md) | **Active Record** | `python -m unittest discover -s examples/02-active-record-catalog -p "test_*.py" -v` |
| **03** | [`examples/03-layered-lean-coupons/`](03-layered-lean-coupons/README.md) | **3 Camadas Enxutas** | `python -m unittest discover -s examples/03-layered-lean-coupons -p "test_*.py" -v` |
| **04** | [`examples/04-vertical-slice-backoffice/`](04-vertical-slice-backoffice/README.md) | **Vertical Slice Architecture** | `python -m unittest discover -s examples/04-vertical-slice-backoffice -p "test_*.py" -v` |
| **05** | [`examples/05-functional-core-shipping/`](05-functional-core-shipping/README.md) | **Functional Core, Imperative Shell** | `python -m unittest discover -s examples/05-functional-core-shipping -p "test_*.py" -v` |
