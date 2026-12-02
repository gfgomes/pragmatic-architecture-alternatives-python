# 07 — Comecei Simples e o Projeto Cresceu: Como Evoluir Sem Reescrever Tudo

> **O maior medo de quem está começando:** *"E se eu escolher um padrão simples hoje e daqui a 6 meses o sistema ficar enorme? Vou ter que jogar tudo fora e começar do zero?"*
>
> **A boa notícia:** **NÃO!** Você nunca precisa reescrever o projeto inteiro. Você melhora **só o pedaço que começou a doer**, um degrau de cada vez.

---

## 1. O Termômetro de Dor (Quando Subir um Degrau)

Use esta tabela como guia prático no dia a dia:

| Onde você está hoje | Sinal claro de que chegou a hora de evoluir | O que fazer (sem jogar o resto fora!) |
| :--- | :--- | :--- |
| **1. Transaction Script** *(receita de bolo)* | Você copiou e colou os mesmos `if`s de validação em 4 funções diferentes | Junte os dados e validações daquela tabela em um **Active Record** (ou extraia uma função pura) |
| **2. Active Record** *(ficha inteligente)* | O `.save()` começou a mexer em 3 tabelas diferentes e enviar e-mail | Separe em **3 Camadas Enxutas** (`api` → `service` → `repository`) |
| **3. 3 Camadas Enxutas** *(atendente/gerente/estoquista)* | O `service.py` virou um monstro de 700 linhas onde todo mundo esbarra no mesmo arquivo | Quebre cada funcionalidade em seu próprio arquivo com **Vertical Slice** (`features/...`) |
| **4. Vertical Slice** *(1 gaveta por tarefa)* | Uma das fatias tem uma conta cheia de `if`/`else` difícil de testar com banco | Tire a conta para um **Functional Core** puro (`functional_core.py`) só naquela fatia! |
| **5. Qualquer padrão acima** | Um módulo virou o coração financeiro/crítico da empresa (dinheiro real, disputa de estoque, vários times integrando) | Promova **SOMENTE esse módulo crítico** para **DDD + Clean Architecture** seguindo o [repositório parceiro](https://github.com/gfgomes/ddd-clean-architecture-python-handbook)! |

---

## 2. Um Projeto Real Mistura Padrões (e Isso É Ótimo!)

Você **não** precisa escolher um único padrão para a empresa inteira. Num E-Commerce real de sucesso, a pasta `src/` fica limpa e equilibrada assim:

```text
src/
├── seller_onboarding/    # Transaction Script (fluxo simples e direto)
├── catalog/              # Active Record ou Vertical Slice (muitos cadastros e filtros)
├── shipping/             # Functional Core + Imperative Shell (conta pura de frete)
└── checkout/             # DDD + Clean Architecture (dinheiro + estoque concorrente!)
```

Cada pedaço tem **exatamente a complexidade que merece** — nem simples demais a ponto de virar bagunça, nem complexo demais a ponto de travar o time!

---

**Anterior:** [06 — Functional Core, Imperative Shell](06-functional-core-imperative-shell.md) | **Próximo:** [08 — Cookbook de Comandos Python (Do Zero)](08-cookbook-comandos-python.md)
