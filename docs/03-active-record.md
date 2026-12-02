# 03 — Active Record (A Ficha Inteligente que Sabe se Guardar)

> **Analogia:** imagine uma **ficha de produto de papel** numa loja. Só que essa ficha é mágica: você escreve o nome e o preço nela, e ela mesma confere se o preço não está zerado (`validate()`) e se guarda sozinha na gaveta certa do arquivo (`save()`).

---

## 1. O Que É na Prática?

No padrão **Active Record**, **uma única classe representa a tabela do banco E guarda os métodos para salvar, buscar e atualizar aquela linha**.

Olhe como fica natural ler o código no nosso exemplo de **Catálogo de Produtos** (`examples/02-active-record-catalog/product_record.py`):

```python
# Criar e salvar um produto como rascunho:
tenis = ProductRecord("SKU-TENIS-42", "Tênis Runner Pro", "calcados", 49900)
tenis.save(conn)

# Publicar o produto na vitrine da loja:
tenis.publish(conn)

# Buscar depois pelo código SKU:
encontrado = ProductRecord.find_by_sku(conn, "SKU-TENIS-42")
```

**Olha a simplicidade:** em vez de criar 4 arquivos (`Entity`, `Port`, `Repository`, `Mapper`), você resolve o cadastro completo do catálogo em **1 arquivo de ~80 linhas**!

> **Curiosidade:** se um dia você usar **Django** (Python) ou **Ruby on Rails**, você já estará usando Active Record — é o padrão nativo desses frameworks!

---

## 2. Por Que Funciona Tão Bem para Cadastros (CRUD)?

- **Fácil de entender:** cada coluna da tabela `products` é um campo da classe `ProductRecord`.
- **Regras simples no lugar certo:** se alguém tentar salvar um produto com `price_cents=0` ou publicar um produto que já foi `ARCHIVED`, o próprio `ProductRecord` barra na hora!
- **Rápido de construir:** ideal para MVPs (primeira versão do produto), cadastros de suporte e tabelas administrativas.

---

## 3. Onde o Active Record Começa a Dar Dor de Cabeça?

Fique atento a dois sinais:
1. **O `.save()` começa a fazer coisas demais:** se salvar um produto dispara e-mail, atualiza estoque, chama API de frete e calcula comissão tudo dentro da mesma classe, ela vira uma bagunça difícil de testar.
2. **A regra envolve 3 ou 4 tabelas juntas:** Active Record funciona super bem quando 1 classe = 1 tabela. Quando a regra mistura várias tabelas diferentes, vá para **3 Camadas Enxutas** ou **Vertical Slice**.

---

## 4. Rode Agora e Faça o Mini-Desafio

```powershell
python -m unittest discover -s examples/02-active-record-catalog -p "test_*.py" -v
```

**Mini-Desafio (5 min):** abra `examples/02-active-record-catalog/product_record.py` e adicione um método `apply_discount(self, conn, percent: int)` que reduz `self.price_cents` garantindo que o preço nunca fique menor que `100` centavos (R$ 1,00) e salva no banco!

👉 Veja todos os caminhos em [`examples/02-active-record-catalog/README.md`](../examples/02-active-record-catalog/README.md).

---

**Anterior:** [02 — Transaction Script](02-transaction-script.md) | **Próximo:** [04 — 3 Camadas Enxutas (Atendente, Gerente e Estoquista)](04-layered-service-layer-enxuto.md)
