<div align="center">

# Arquitetura de Código Simples na Prática (Python para Novatos)

**Guia Passo a Passo com Linguagem Fácil, Analogias do Dia a Dia e Exemplos Reais em Python — Para Organizar Projetos Sem Complicar com DDD**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](docs/08-cookbook-comandos-python.md)
[![Beginner Friendly](https://img.shields.io/badge/Did%C3%A1tica-Do%20Zero%20para%20Novatos-1A7F37?style=for-the-badge)](docs/00-comecando-do-absoluto-zero.md)
[![Patterns](https://img.shields.io/badge/Padr%C3%B5es-5%20Alternativas%20Simples-6E40C9?style=for-the-badge)](docs/01-matriz-de-decisao-quando-nao-usar-ddd.md)
[![Next Level](https://img.shields.io/badge/Pr%C3%B3ximo%20N%C3%ADvel-DDD%20%2B%20Clean%20Handbook-BF8700?style=for-the-badge)](https://github.com/gfgomes/ddd-clean-architecture-python-handbook)

[Comece Aqui (Do Zero)](docs/00-comecando-do-absoluto-zero.md) · [Qual Escolher?](docs/01-matriz-de-decisao-quando-nao-usar-ddd.md) · [Comandos Prontos](docs/08-cookbook-comandos-python.md) · [Glossário Fácil](docs/09-glossario-termos-tecnicos-e-siglas.md) · [Exemplos](examples/README.md)

</div>

---

> [!TIP]
> **Novo em arquitetura de software?** Comece pelo capítulo **[00 — Começando do Absoluto Zero](docs/00-comecando-do-absoluto-zero.md)**. Tudo aqui é explicado com analogias simples (cozinha, receita de bolo, ficha de loja, atendente/gerente/estoquista, calculadora e mensageiro) e traz **mini-desafios de 5 minutos** para você praticar no código real!

## Qual Jeito de Organizar o Código Escolher? (Resumo Visual)

```mermaid
flowchart LR
    Q["O que você está programando?"] --> P1["Passo a passo linear<br/>→ Transaction Script<br/>(Receita de bolo)"]
    Q --> P2["Cadastro de tabela (CRUD)<br/>→ Active Record<br/>(Ficha inteligente)"]
    Q --> P3["API com algumas regras<br/>→ 3 Camadas Enxutas<br/>(Atendente → Gerente → Estoquista)"]
    Q --> P4["Várias telas e relatórios<br/>→ Vertical Slice<br/>(1 gaveta por tarefa)"]
    Q --> P5["Contas cheias de if/else<br/>→ Functional Core / Shell<br/>(Calculadora + Mensageiro)"]
    Q -.->|"Problema financeiro/estoque<br/>muito complexo"| DDD["DDD + Clean Architecture<br/>(repositório parceiro)"]
```

---

## Trilha de Leitura Fácil (Leia na Ordem `00` → `10`)

| # | Capítulo | Analogia / O que você vai aprender |
| :-: | :--- | :--- |
| **00** | [Começando do Absoluto Zero](docs/00-comecando-do-absoluto-zero.md) | **A Analogia da Cozinha:** o que é arquitetura e as 4 palavras essenciais sem jargão |
| **01** | [Como Escolher Sem Chutar (Matriz de Decisão)](docs/01-matriz-de-decisao-quando-nao-usar-ddd.md) | Teste das 4 perguntas para escolher a arquitetura certa em 1 minuto |
| **02** | [Transaction Script](docs/02-transaction-script.md) | **Receita de bolo:** 1 função limpa + transação "tudo ou nada" no banco + mini-desafio |
| **03** | [Active Record](docs/03-active-record.md) | **Ficha inteligente:** objeto que sabe se validar e se salvar no banco + mini-desafio |
| **04** | [3 Camadas Enxutas](docs/04-layered-service-layer-enxuto.md) | **Atendente → Gerente → Estoquista:** API separada de regra e SQL + mini-desafio |
| **05** | [Vertical Slice Architecture](docs/05-vertical-slice-architecture.md) | **1 gaveta pronta por tarefa:** 1 arquivo completo por funcionalidade + mini-desafio |
| **06** | [Functional Core, Imperative Shell](docs/06-functional-core-imperative-shell.md) | **Calculadora + Mensageiro:** contas puras testadas em 1 milissegundo sem banco + mini-desafio |
| **07** | [Comecei Simples e Cresceu: Como Evoluir](docs/07-evolucao-progressiva-sem-reescrita.md) | **Termômetro de dor:** como melhorar só o pedaço que cresceu sem reescrever tudo |
| **08** | [Cookbook de Comandos Python (Do Zero)](docs/08-cookbook-comandos-python.md) | Todos os comandos explicados passo a passo com exemplos prontos para copiar |
| **09** | [Glossário Fácil: Termos Técnicos e Siglas](docs/09-glossario-termos-tecnicos-e-siglas.md) | Qualquer palavra técnica ou sigla explicada em português simples (A–Z) |
| **10** | [Fontes e Próximos Passos](docs/10-fontes-e-leituras-recomendadas.md) | Autores clássicos e link para o repositório parceiro de DDD + Clean Architecture |

---

## 5 Exemplos Reais em Python para Rodar e Mexer ([`examples/`](examples/README.md))

| # | Caminho Completo no Repositório | Padrão | Exemplo Real de Loja Online (Zero TODO!) |
| :-: | :--- | :--- | :--- |
| **01** | [`examples/01-transaction-script-seller-onboarding/`](examples/01-transaction-script-seller-onboarding/README.md) | **Transaction Script** | Cadastro e aprovação de vendedores + histórico de auditoria |
| **02** | [`examples/02-active-record-catalog/`](examples/02-active-record-catalog/README.md) | **Active Record** | Catálogo de produtos (criar, publicar, arquivar e filtrar) |
| **03** | [`examples/03-layered-lean-coupons/`](examples/03-layered-lean-coupons/README.md) | **3 Camadas Enxutas** | Cupons de desconto (valor mínimo, limite de usos e API FastAPI) |
| **04** | [`examples/04-vertical-slice-backoffice/`](examples/04-vertical-slice-backoffice/README.md) | **Vertical Slice** | Painel da loja: criar produto, mudar preço com margem mínima e relatório de vendas |
| **05** | [`examples/05-functional-core-shipping/`](examples/05-functional-core-shipping/README.md) | **Functional Core / Shell** | Calculadora de frete (peso cúbico, frete grátis, item frágil e dias úteis) |

---

## Rode Todos os Testes Agora (Sem Instalar Nada!)

Abra o terminal na pasta do repositório e cole:

```powershell
python -m unittest discover -s examples/01-transaction-script-seller-onboarding -p "test_*.py" -v
python -m unittest discover -s examples/02-active-record-catalog -p "test_*.py" -v
python -m unittest discover -s examples/03-layered-lean-coupons -p "test_*.py" -v
python -m unittest discover -s examples/04-vertical-slice-backoffice -p "test_*.py" -v
python -m unittest discover -s examples/05-functional-core-shipping -p "test_*.py" -v
```
