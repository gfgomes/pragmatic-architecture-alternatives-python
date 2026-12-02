# 06 — Functional Core, Imperative Shell (A Calculadora e o Mensageiro)

> **Analogia:** imagine um escritório com **2 papéis bem simples**:
> - **A Calculadora (`functional_core.py`):** você entrega os números na mão dela (peso da caixa, dimensões, preço, se é frágil, tarifa da região e data de hoje) e ela devolve o valor do frete e a data de entrega. Ela **não abre banco de dados, não usa internet e não olha o relógio do computador**.
> - **O Mensageiro (`imperative_shell.py`):** ele vai no banco buscar a tarifa do CEP, entrega tudo na mão da Calculadora, pega a resposta pronta e salva a cotação no banco. **Ele não faz nenhuma conta nem tem `if` complicado.**

---

## 1. Por Que Esse Padrão É Um "Superpoder" em Python?

O nome técnico em inglês assusta (*Functional Core, Imperative Shell*), mas na prática são **apenas 2 arquivos**!

```mermaid
flowchart LR
    A["Mensageiro (imperative_shell.py)<br/>1. Busca tarifa do CEP no banco"] --> B["Calculadora (functional_core.py)<br/>2. Calcula peso cúbico, frete grátis,<br/>frágil e dias úteis (100% puro!)"]
    B --> C["Mensageiro (imperative_shell.py)<br/>3. Salva cotação no banco"]
```

### Veja a diferença gigante na hora de testar:
Para testar uma regra difícil de frete (ex.: *"se o pedido passar de R$ 299 ganha frete grátis, MAS se tiver item frágil perde o frete grátis e paga R$ 15 extras"*), você **não precisa subir banco, nem criar mock, nem simular relógio**! Olhe o teste real:

```python
vase = PackageItem("SKU-VASO", weight_grams=1200, height_cm=20, width_cm=20, length_cm=20, price_cents=40000, fragile=True)
quote = calculate_shipping_quote((vase,), rate_sp, quote_date=date(2026, 12, 1))
assert quote.shipping_cents == 3400  # Passa em 0,001 segundo!
```

**Dica de ouro para novatos:** repare que até a data (`quote_date=date(2026, 12, 1)`) entra como parâmetro! Por quê? Se você usasse `date.today()` dentro da conta, o teste passaria na terça-feira e quebraria no sábado por causa do fim de semana. Passando a data como argumento, o teste funciona **em qualquer dia do ano, para sempre**.

---

## 2. Quando Usar Este Padrão?

Sempre que o problema tiver **muitas regras de cálculo ou decisão** (vários `if`/`else`), como:
- Cálculo de frete e prazo em dias úteis (nosso exemplo real!);
- Cálculo de impostos, juros, parcelamento ou comissões;
- Regras de desconto progressivo ou elegibilidade de promoção;
- Pontuação de risco / antifraude.

---

## 3. Rode Agora e Faça o Mini-Desafio

```powershell
python -m unittest discover -s examples/05-functional-core-shipping -p "test_*.py" -v
```

**Mini-Desafio (5 min):** em `examples/05-functional-core-shipping/functional_core.py`, adicione uma regra: se `rate.region == "NORTE"`, some `2` dias úteis extras ao prazo se o pacote tiver mais de `5` kg cobráveis. Escreva 1 teste novo em `test_shipping_fcis.py` — repare como você nem precisa encostar no SQLite para testar!

👉 Veja todos os caminhos em [`examples/05-functional-core-shipping/README.md`](../examples/05-functional-core-shipping/README.md).

---

**Anterior:** [05 — Vertical Slice Architecture](05-vertical-slice-architecture.md) | **Próximo:** [07 — Comecei Simples e o Projeto Cresceu: Como Evoluir Sem Reescrever Tudo](07-evolucao-progressiva-sem-reescrita.md)
