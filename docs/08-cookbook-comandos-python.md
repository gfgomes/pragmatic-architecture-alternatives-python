# 08 — Cookbook de Comandos Python (Guia do Zero)

> **Todo comando listado abaixo tem um exemplo real pronto para copiar e executar.** Todos os 5 pacotes de exemplo rodam com Python 3.10+ puro (zero instalação externa obrigatória para rodar os testes!), usando `sqlite3` e `unittest` da biblioteca padrão.
>
> *Dúvida sobre algum termo técnico ou sigla? Consulte o [09 — Glossário Completo: Termos Técnicos e Siglas](09-glossario-termos-tecnicos-e-siglas.md).*

---

## 1. Rodar os Testes de Todos os 5 Padrões Agora (Zero Instalação!)

```powershell
# Conferir versão do Python
python --version

# Padrão 1 — Transaction Script (Onboarding de Seller)
python -m unittest discover -s examples/01-transaction-script-seller-onboarding -p "test_*.py" -v

# Padrão 2 — Active Record (Catálogo de Produtos)
python -m unittest discover -s examples/02-active-record-catalog -p "test_*.py" -v

# Padrão 3 — 3 Camadas Enxutas (Gestão de Cupons)
python -m unittest discover -s examples/03-layered-lean-coupons -p "test_*.py" -v

# Padrão 4 — Vertical Slice Architecture (Backoffice: criar produto, alterar preço, relatório SQL)
python -m unittest discover -s examples/04-vertical-slice-backoffice -p "test_*.py" -v

# Padrão 5 — Functional Core, Imperative Shell (Cálculo de Frete Regional + Casca SQLite)
python -m unittest discover -s examples/05-functional-core-shipping -p "test_*.py" -v
```

**No Linux / macOS (Bash):**
```bash
for dir in examples/0*; do
  echo "=== Testando $dir ==="
  python3 -m unittest discover -s "$dir" -p "test_*.py" -v
done
```

---

## 2. Ambiente Virtual (`venv`), Pytest, Ruff, Mypy e API FastAPI

```powershell
# 1. Criar e ativar ambiente virtual no Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar dependências opcionais (FastAPI + Pytest + Ruff + Mypy)
pip install -e ".[dev,web]"

# 3. Rodar TODOS os 5 pacotes de exemplo de uma vez com pytest
pytest -v

# 4. Rodar linter e checagem de formatação com Ruff
ruff check examples/
ruff format --check examples/

# 5. Subir a API HTTP FastAPI do Padrão 3 (Gestão de Cupons em 3 Camadas Enxutas)
$env:PYTHONPATH = "examples/03-layered-lean-coupons"
uvicorn api_fastapi:app --reload --port 8000
```

### Testando a API FastAPI de Cupons (com o servidor rodando na porta 8000)
```powershell
# 1. Criar um cupom promocional
$body = @{ code = "PROMO15"; discount_pct = 15; max_uses = 50; min_order_cents = 10000 } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/v1/coupons" -ContentType "application/json" -Body $body

# 2. Aplicar o cupom em um pedido de R$ 200,00 (20000 centavos)
$apply = @{ order_total_cents = 20000 } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/v1/coupons/PROMO15/apply" -ContentType "application/json" -Body $apply
```

---

## 3. Verificar Sintaxe de Todos os Arquivos Python do Repositório

```powershell
python -m compileall -q examples/
```

---

**Anterior:** [07 — Evolução Progressiva Sem Reescrita](07-evolucao-progressiva-sem-reescrita.md) | **Próximo:** [09 — Glossário Completo: Termos Técnicos e Siglas](09-glossario-termos-tecnicos-e-siglas.md)
