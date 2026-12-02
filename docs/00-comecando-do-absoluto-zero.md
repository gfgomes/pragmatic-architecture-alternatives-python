# 00 — Começando do Absoluto Zero: O Que É Arquitetura de Código?

> **Para quem é este guia:** se você já sabe escrever funções e classes básicas em Python, mas trava na hora de decidir *"em que pasta coloco esse arquivo?"* ou *"preciso mesmo criar 10 arquivos só para cadastrar um produto?"*, você está no lugar certo!

---

## 1. A Analogia da Cozinha (Entenda em 30 Segundos)

Imagine que você decidiu cozinhar em casa:

- **Sem organização nenhuma (tudo num único arquivo `app.py` de 2.000 linhas):** é como jogar panelas, temperos, pratos limpos, lixo e contas de luz tudo em cima da mesma mesa. Na primeira semana até funciona. No segundo mês, você leva 20 minutos para achar o sal e derruba um prato toda vez que pega uma faca.
- **Organização exagerada (DDD completo + 4 camadas para um projeto pequeno):** é como construir uma cozinha industrial de restaurante 5 estrelas com 4 gerentes, crachá e formulário em 3 vias... só para fazer um pão com ovo de manhã. Você gasta mais tempo preenchendo papel do que cozinhando!
- **Arquitetura Pragmática (o foco deste guia):** é ter **exatamente a organização certa para o tamanho do que você está fazendo hoje** — simples de entender, fácil de testar e pronta para crescer se um dia virar um restaurante grande.

---

## 2. O Que Significam as 4 Palavras que Você Vai Ver Sempre

Antes de avançar, guarde apenas estas 4 ideias (em português claro):

1. **Regra de negócio:** é o que o dono da loja quer que o sistema faça (ex.: *"cupom expirado não pode dar desconto"*, *"frete grátis só acima de R$ 299"*).
2. **Banco de dados / API (I/O):** é a parte que conversa com o mundo de fora — salvar no banco SQLite/PostgreSQL ou receber um pedido pela internet (HTTP/FastAPI).
3. **Teste automatizado:** é um mini programa em Python que aperta os botões do seu código por você em 1 segundo para provar que nada quebrou.
4. **Boilerplate:** é código repetitivo e burocrático que não tem regra de negócio nenhuma (só existe para "ligar" uma camada na outra). Nosso objetivo aqui é **evitar boilerplate desnecessário**.

---

## 3. Os 5 Jeitos Simples de Organizar Código que Você Vai Aprender Aqui

Cada um deles tem uma analogia fácil de lembrar e um exemplo real rodando em Python:

| # | Nome do Padrão | Analogia do Dia a Dia | Quando usar |
| :-: | :--- | :--- | :--- |
| **1** | **Transaction Script** | **Receita de bolo passo a passo** (1 função faz tudo em ordem) | Fluxos diretos: cadastrar um vendedor, importar planilha, rodar tarefa agendada |
| **2** | **Active Record** | **Ficha inteligente** (o próprio objeto sabe se validar e se salvar) | Cadastros simples (CRUD): catálogo de produtos, categorias, endereços |
| **3** | **3 Camadas Enxutas** | **Atendente → Gerente → Estoquista** (API → Service → Banco) | APIs clássicas com algumas regras de negócio e time aprendendo junto |
| **4** | **Vertical Slice** | **Uma gaveta completa para cada tarefa** (1 arquivo por funcionalidade) | Painéis administrativos com muitas telas, filtros e relatórios diferentes |
| **5** | **Functional Core, Imperative Shell** | **Calculadora isolada + Mensageiro** (contas puras separadas do banco) | Cálculos com muitas regras: frete, impostos, descontos, pontuação |

---

## 4. Como Estudar Este Repositório Sem Pressa

1. Leia um capítulo por vez (`01` → `07`) — cada um leva ~5 minutos.
2. Depois de ler o capítulo, **abra o arquivo Python do exemplo** e rode o comando de teste no terminal.
3. Faça o **Mini-Desafio de 5 minutos** no final de cada capítulo para fixar na prática!
4. Se encontrar qualquer palavra estranha, abra o [09 — Glossário do Zero](09-glossario-termos-tecnicos-e-siglas.md).

---

**Próximo capítulo:** [01 — Como Escolher a Arquitetura Certa Sem Chutar](01-matriz-de-decisao-quando-nao-usar-ddd.md)
