# Changelog

Todas as mudanças relevantes deste handbook são documentadas aqui seguindo [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## [1.0.0] - 2026-12-02

### Adicionado
- **10 capítulos completos sobre arquiteturas pragmáticas simples:** Matriz de Decisão, Transaction Script, Active Record, 3 Camadas Enxutas, Vertical Slice Architecture, Functional Core / Imperative Shell, Evolução Progressiva Sem Reescrita, Cookbook de Comandos, Glossário do Zero e Fontes.
- **5 pacotes executáveis em Python limpo sobre subdomínios reais de E-Commerce** (Onboarding de Seller, Catálogo de Produtos, Gestão de Cupons com borda FastAPI, Backoffice em Vertical Slices e Cálculo de Frete em Functional Core / Imperative Shell), todos testados com `unittest` + SQLite real.
- **CI automático (`.github/workflows/ci-validate-handbook.yml`):** executa todos os testes dos 5 padrões e valida todos os links Markdown a cada push/PR.
