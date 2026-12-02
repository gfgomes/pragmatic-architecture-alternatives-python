# 01 — Como Escolher a Arquitetura Certa Sem Chutar (Matriz de Decisão)

> **Ideia principal:** você **não** precisa usar o mesmo padrão no sistema inteiro, nem começar com a arquitetura mais complexa do mercado. Escolha sempre o jeito **mais simples** que resolve bem o problema de hoje.

---

## 1. Por Que Muita Gente Erra ao Começar com DDD?

Quando um iniciante ouve falar de **DDD (Domain-Driven Design)** e **Clean Architecture**, é comum achar que *"código profissional = muitos arquivos, muitas pastas e muitas interfaces"*.

Na vida real acontece o oposto:
- Para **cadastrar um produto** ou **gerar um relatório de vendas**, criar 8 arquivos só deixa o código lento de escrever e difícil de ler.
- DDD e Clean Architecture são ferramentas incríveis, mas feitas para **problemas realmente difíceis** (ex.: checkout com 500 pessoas disputando o último item em estoque, ou divisão financeira de dinheiro entre vendedores).
- Nos outros **70% a 80% do sistema**, padrões mais simples são **mais rápidos, mais claros e dão menos bugs**.

*(Quando você tiver um módulo realmente complexo, temos o repositório parceiro: [**DDD & Clean Architecture Handbook (Python)**](https://github.com/gfgomes/ddd-clean-architecture-python-handbook).)*

---

## 2. O Teste das 4 Perguntas (Escolha em 1 Minuto)

Olhe para a funcionalidade que você precisa programar **agora** e siga o caminho abaixo:

```mermaid
flowchart TD
    START["O que vou programar hoje?"] --> Q1{"Tem regras financeiras ou de estoque<br/>muito complexas que custam dinheiro se errar?"}
    Q1 -->|"Sim"| DDD["Use DDD + Clean Architecture<br/>(ver repositório parceiro)"]
    Q1 -->|"Não"| Q2{"É uma conta cheia de regras<br/>(ex.: frete, imposto, preço, juros)?"}
    Q2 -->|"Sim"| FCIS["5. Functional Core / Imperative Shell<br/>(Calculadora pura + Casca fina)"]
    Q2 -->|"Não"| Q3{"É um painel com várias telas,<br/>filtros e relatórios diferentes?"}
    Q3 -->|"Sim"| VSA["4. Vertical Slice Architecture<br/>(1 arquivo completo por funcionalidade)"]
    Q3 -->|"Não"| Q4{"É um cadastro direto de tabela<br/>(criar, editar, listar, apagar)?"}
    Q4 -->|"Sim (bem direto)"| AR["2. Active Record<br/>(Ficha que sabe se salvar)"]
    Q4 -->|"Sim (com 2 ou 3 passos extras)"| TS["1. Transaction Script ou<br/>3. 3 Camadas Enxutas"]
```

---

## 3. Tabela Resumo (Sem Complicação)

| Se o seu trabalho hoje é... | Use este padrão | Quantos arquivos? | Exemplo real neste repo |
| :--- | :--- | :---: | :--- |
| Um passo a passo linear (cadastrar vendedor + gravar log) | **1. Transaction Script** | 1 arquivo | `examples/01-transaction-script-seller-onboarding/` |
| Cadastro simples de tabela (criar/publicar/arquivar produto) | **2. Active Record** | 1 arquivo | `examples/02-active-record-catalog/` |
| API web pequena onde você quer separar rota, regra e SQL | **3. 3 Camadas Enxutas** | 3 arquivos | `examples/03-layered-lean-coupons/` |
| Várias funcionalidades independentes no mesmo projeto | **4. Vertical Slice** | 1 por feature | `examples/04-vertical-slice-backoffice/` |
| Regra de cálculo cheia de `if`/`else` (frete, imposto, desconto) | **5. Functional Core / Shell** | 2 arquivos | `examples/05-functional-core-shipping/` |

---

## 4. Mini-Desafio (2 Minutos)

Pense em uma loja online que você usa todo dia. Qual padrão você escolheria para cada pedaço?
1. Tela para o lojista editar título e foto de um produto → **Active Record** (ou **Vertical Slice**).
2. Robô que roda à meia-noite para desativar cupons vencidos → **Transaction Script**.
3. Calculadora que descobre o preço do frete e quantos dias úteis leva para chegar no CEP do cliente → **Functional Core, Imperative Shell**.

Simples assim! Agora vamos ver cada um dos 5 padrões com calma e código real.

---

**Anterior:** [00 — Começando do Absoluto Zero](00-comecando-do-absoluto-zero.md) | **Próximo:** [02 — Transaction Script (A Receita de Bolo)](02-transaction-script.md)
