# 01 — Matriz de Decisão: Quando NÃO Usar DDD nem Clean Architecture Pesada

> **Verdade incômoda da engenharia de software:** usar DDD completo + Clean Architecture de 4 camadas + 12 interfaces para um cadastro de catálogo ou relatório administrativo **não é "boas práticas"** — é **over-engineering** que atrasa entregas, multiplica boilerplate e dificulta manutenção.
>
> Este handbook é o par complementar do [**DDD & Clean Architecture Handbook (Python)**](https://github.com/gfgomes/ddd-clean-architecture-python-handbook): lá você aprende a dominar **complexidade alta**; aqui você aprende as **5 melhores arquiteturas simples e profissionais** para os **70–80% do código de qualquer empresa** onde simplicidade vence!

---

## 1. A Árvore de Decisão Pragmática (Baseada em Khononov & Fowler)

Antes de escolher uma arquitetura, responda **3 perguntas objetivas** sobre o módulo (não sobre a empresa inteira — módulos diferentes do mesmo sistema podem usar padrões diferentes!):

1. **As regras de negócio são complexas, com muitas invariantes acopladas e estado rico?** (ex.: Checkout anti-overselling + Ledger de Partida Dobrada → **Sim**; Cadastro de produto / CRUD de cupom / Onboarding simples → **Não**).
2. **Existe algoritmo puro pesado de cálculo/decisão sem estado complexo de ciclo de vida?** (ex.: Cálculo de frete por CEP/peso/volume/tabela de transportadora → **Sim!**).
3. **O módulo tem muitas features independentes que mudam separadamente (telas, relatórios, endpoints de backoffice)?** (ex.: Painel administrativo de E-Commerce → **Sim!**).

```mermaid
flowchart TD
    START["Novo Módulo / Projeto"] --> Q1{"Regras complexas com<br/>muitas invariantes e dinheiro/estoque?"}
    Q1 -->|"Sim (Core Domain)"| DDD["DDD Tático + Clean Architecture<br/>(ver repo complementar!)"]
    Q1 -->|"Não"| Q2{"Algoritmo puro de cálculo/regra<br/>(frete, imposto, pontuação)?"}
    Q2 -->|"Sim"| FCIS["5. Functional Core / Imperative Shell<br/>(Núcleo puro + Casca fina I/O)"]
    Q2 -->|"Não"| Q3{"Várias features independentes<br/>(endpoints, relatórios, comandos)?"}
    Q3 -->|"Sim"| VSA["4. Vertical Slice Architecture<br/>(1 arquivo/pasta por caso de uso)"]
    Q3 -->|"Não"| Q4{"CRUD com validações simples<br/>sobre tabelas bem definidas?"}
    Q4 -->|"Sim (muito simples)"| AR["2. Active Record<br/>(Objeto + SQL juntos)"]
    Q4 -->|"Sim (com 2-3 passos por fluxo)"| TS["1. Transaction Script ou<br/>3. Layered Enxuto (Router→Service→Repo)"]
```

---

## 2. Comparativo Direto das 5 Alternativas Simples × DDD Completo

| Arquitetura | Complexidade | Boilerplate | Melhor Uso no E-Commerce | Quando ABANDONAR e evoluir |
| :--- | :---: | :---: | :--- | :--- |
| **1. Transaction Script** | Mínima | Quase zero | Onboarding de Seller, scripts ETL, webhooks simples, jobs agendados | Quando a mesma validação começa a ser copiada em 5 scripts diferentes |
| **2. Active Record** | Baixa | Muito baixo | Catálogo de Produtos (CRUD + publicar/arquivar), cadastro de categorias/endereços | Quando uma entidade passa a coordenar 4 tabelas com regras cruzadas complexas |
| **3. Layered Enxuto (3 camadas)** | Baixa–Média | Baixo | Gestão de Cupons promocionais, backoffice tradicional em time júnior/pleno | Quando `Service` vira um "God Service" de 1.500 linhas mexido por 5 devs ao mesmo tempo |
| **4. Vertical Slice Architecture** | Média | Baixo | Backoffice completo com dezenas de telas, relatórios e comandos independentes | Quando regras pesadas são compartilhadas entre muitas fatias (extraia um núcleo puro ou domínio!) |
| **5. Functional Core / Imperative Shell** | Média | Muito baixo | **Cálculo de Frete, Impostos, Precificação, Elegibilidade de Promoção** | Quando há máquina de estados longa com múltiplas entidades persistidas juntas |
| **DDD + Clean Architecture** *(repo parceiro)* | Alta | Médio–Alto | Checkout anti-overselling, Split de Pagamentos, Ledger Contábil | **Não use** em CRUD simples, protótipos ou subdomínios genéricos |

---

## 3. Regra de Ouro do Arquiteto Sênior

> **Escolha a arquitetura MAIS SIMPLES que mantém o código fácil de ler, testar e mudar hoje — e que deixa uma porta de saída limpa caso o módulo cresça amanhã.**

Em um mesmo E-Commerce Python profissional, é completamente normal e saudável ter:
- `src/checkout/` e `src/payments/` → **DDD + Clean Architecture** (Core Domain crítico)
- `src/shipping/` → **Functional Core / Imperative Shell** (algoritmo puro de frete)
- `src/catalog/` → **Active Record** ou **Vertical Slice** (CRUD + filtros + relatórios)
- `src/seller_onboarding/` → **Transaction Script** (fluxo linear passo a passo)

---

**Próximo capítulo:** [02 — Transaction Script (O Poder da Simplicidade Linear)](02-transaction-script.md)
