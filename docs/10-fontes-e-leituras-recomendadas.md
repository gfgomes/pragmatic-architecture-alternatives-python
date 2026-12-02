# 10 — Fontes e Leituras Recomendadas

Este handbook sintetiza os principais autores que defendem **pragmatismo arquitetural** — usar o padrão certo para o nível certo de complexidade, sem dogmatismo:

| Autor / Obra | Conceitos Centrais Usados Neste Handbook |
| :--- | :--- |
| **Martin Fowler** — *Patterns of Enterprise Application Architecture (PoEAA)* | Definição clássica de **Transaction Script**, **Active Record**, **Table Module**, **Service Layer** e quando evoluir para **Domain Model** |
| **Vlad Khononov** — *Learning Domain-Driven Design* (O'Reilly) | Matriz prática relacionando **Core / Supporting / Generic Subdomains** à escolha entre Transaction Script, Active Record e Domain Model (Caps. 5–7) |
| **Jimmy Bogard** — *Vertical Slice Architecture* ([jimmybogard.com](https://www.jimmybogard.com/vertical-slice-architecture/)) | Organização por fatias verticais autocontidas por caso de uso, reduzindo acoplamento entre features |
| **Gary Bernhardt** — *Boundaries* (SCNA 2012) | Origem do padrão **Functional Core, Imperative Shell** (testabilidade de 1ms sem mocks usando funções puras + borda de I/O) |
| **Simon Brown** — *Clean Architecture*, Cap. 34 (*The Missing Chapter*) | Comparação pragmática entre *Package by Layer*, *Package by Feature* e *Package by Component* |
| **Harry Percival & Bob Gregory** — *Architecture Patterns with Python ("Cosmic Python")* ([cosmicpython.com](https://www.cosmicpython.com/)) | Boas práticas de Python limpo, testes rápidos e quando adotar (ou não!) abstrações extras |

---

### Repositório Parceiro (Quando a Complexidade REALMENTE Exige DDD + Clean Architecture)
👉 [**gfgomes/ddd-clean-architecture-python-handbook**](https://github.com/gfgomes/ddd-clean-architecture-python-handbook) — Quando o módulo atingir a complexidade de um **Core Domain** (Checkout anti-overselling, Split de Pagamentos, Ledger de Dupla Entrada, Anti-Corruption Layer e Fitness Function de Arquitetura via AST), siga para o handbook parceiro!

---

**Anterior:** [09 — Glossário Completo](09-glossario-termos-tecnicos-e-siglas.md) | **Voltar ao início:** [README](../README.md)
