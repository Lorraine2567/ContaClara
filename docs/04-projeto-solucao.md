# 4. Projeto da Solução

Pré-requisitos: [Modelagem da Solução](03-modelagem.md)

Nesta etapa, os processos e requisitos mapeados são traduzidos em uma arquitetura de software: as tecnologias, a organização do sistema, as telas, as rotas da API e o modelo de dados do ContaClara.

---

## 4.1. Tecnologias Utilizadas

| Dimensão | Tecnologia / Ferramenta |
|---|---|
| **SGBD** | PostgreSQL |
| **Front-end** | HTML, CSS e JavaScript |
| **Gráficos** | Chart.js |
| **Back-end** | Python com Flask (API que devolve os dados em JSON) |
| **Acesso ao banco** | psycopg2 |
| **Autenticação** | Sessão do Flask e senhas com hash (Werkzeug) |
| **Configuração** | Arquivo `.env` com python-dotenv (fora do GitHub) |
| **Inteligência artificial** | API de um modelo de linguagem (a escolha será feita na Sprint 3, depois de conferir limite gratuito e custo) |
| **Prototipação** | Wireframes e protótipo de alta fidelidade |
| **Deploy / Hospedagem** | Execução local durante o desenvolvimento e a apresentação |
| **Gerenciamento de Projeto** | GitHub Projects (Sprints) |
| **Versionamento** | Git e GitHub |
| **IDE** | Visual Studio Code |

---

## 4.2. Arquitetura da Solução

![Arquitetura da solução do ContaClara](images/arquitetura.png "Arquitetura da solução do ContaClara.")

O ContaClara é um sistema web em três camadas. O usuário acessa pelo navegador as telas do front-end (HTML, CSS e JavaScript), que mostram os gráficos com Chart.js e trocam dados com o back-end por meio de requisições HTTP em formato JSON. O back-end, em Python com Flask, cuida do login e da sessão, aplica as regras de negócio e grava e consulta as informações no banco de dados PostgreSQL. Todas as rotas, menos o cadastro e o login, exigem um usuário logado, e toda consulta ao banco filtra pelo usuário da sessão.

### 4.2.1. Dashboards do assistente

O assistente monta dashboards a partir de um **catálogo fixo de 5 modelos**, definido no código do back-end. O usuário escolhe um modelo e os filtros (período, categorias, tipo e classificação) ou escreve o que quer ver; nesse caso, a IA converte o texto em modelo e filtros, que aparecem como opções editáveis ("o que a IA entendeu"). A IA **nunca** gera código, páginas ou números: o back-end valida o pedido contra o catálogo, calcula os KPIs, os gráficos e a tabela com consultas SQL filtradas pelo usuário logado, e o front-end desenha os componentes com Chart.js. Por fim, a IA escreve um resumo usando apenas os totais já calculados; o sistema descarta frases com números que não estejam nesses totais. A IA recebe somente o pedido, os nomes das categorias e os totais (RNF02 e RNF04). Se a API de IA estiver fora do ar, o caminho por modelo e filtros continua funcionando, sem o resumo (RNF06).

O pedido interpretado tem sempre este formato, validado antes de qualquer consulta:

```json
{"modelo": "foco_categoria",
 "filtros": {"periodo": {"tipo": "ultimos_meses", "meses": 3},
             "categorias": ["Alimentação"],
             "tipo": "Despesa",
             "classificacao": "Todas"}}
```

**Catálogo de modelos**

| Modelo | KPIs | Gráficos | Tabela | Filtros aceitos |
|---|---|---|---|---|
| Visão geral do mês (`visao_geral_mes`) | Entradas, despesas, saldo e % da renda gasta | Rosca por categoria; barras de fixas x variáveis | 5 maiores despesas | Mês, categorias, classificação |
| Evolução mensal (`evolucao_mensal`) | Média por mês, mês de maior gasto, mês de menor gasto e variação do último mês | Linhas de receitas x despesas; barras de saldo | Totais por mês | Período, categorias, tipo, classificação |
| Foco em categoria (`foco_categoria`) | Total, média por mês, mês de maior gasto e variação do último mês | Barras por mês; rosca de participação nas despesas | 5 maiores lançamentos | Período, categorias (pelo menos uma), classificação |
| Metas do mês (`metas_mes`) | Limite total, gasto total, categorias em alerta (80% ou mais) e categorias acima do limite | Barras do percentual usado por categoria | Categoria, limite, gasto e percentual | Mês, categorias |
| Compromissos futuros (`compromissos_futuros`) | Total de parcelas futuras, número de compras parceladas, valor do próximo mês e último mês com parcela | Barras de parcelas por mês | Compras com parcelas restantes | Categorias |

Os componentes disponíveis são cartão de KPI, barras, linhas, rosca e tabela. Para criar um modelo novo, basta combinar esses componentes e acrescentá-lo ao catálogo, sem mudar o fluxo do assistente. Os dashboards salvos guardam apenas o modelo e os filtros (tabela `dashboard_salvo`) e são recalculados a cada abertura.

---

## 4.3. Wireframes (Esquemáticas de Tela)

Os wireframes definem de forma esquemática o layout de cada tela antes da codificação e refletem os requisitos funcionais do projeto. As telas do sistema têm um menu lateral fixo com o Painel, os Lançamentos, as Metas de gastos, o Assistente IA e as Configurações, e o nome do usuário com o botão Sair no rodapé do menu.

![Wireframe da tela Login e cadastro referente a RF08](images/wireframe-01-login.png "Wireframe da tela Login e cadastro - RF08")

![Wireframe da tela Painel referente a RF03, RF06 e RF07](images/wireframe-02-painel.png "Wireframe da tela Painel - RF03, RF06 e RF07")

![Wireframe da tela Lançamentos referente a RF01, RF02 e RF07](images/wireframe-03-lancamentos.png "Wireframe da tela Lançamentos - RF01, RF02 e RF07")

![Wireframe da tela Metas de gastos referente a RF06](images/wireframe-04-metas.png "Wireframe da tela Metas de gastos - RF06")

![Wireframe da tela Assistente IA referente a RF04, RF05 e RF12](images/wireframe-05-assistente.png "Wireframe da tela Assistente IA - RF04, RF05 e RF12")

![Wireframe da tela Configurações referente a RF09, RF10 e RF11](images/wireframe-06-configuracoes.png "Wireframe da tela Configurações - RF09, RF10 e RF11")

### 4.3.1. Protótipo de alta fidelidade

O visual do sistema segue o [protótipo de alta fidelidade do ContaClara](prototipo-alta-fidelidade.pdf), que mostra as cores, os cartões, as telas de login e cadastro, as configurações e o formato do assistente. Os valores exibidos no protótipo são fictícios.

---

## 4.4. Rotas da API

O front-end conversa com o back-end pelas rotas abaixo, que recebem e devolvem JSON. Todas exigem login, exceto `/api/cadastro` e `/api/login`.

| Método | Rota | O que faz | Requisito |
|---|---|---|---|
| POST | `/api/cadastro` | Cria a conta e as categorias padrão | RF08 |
| POST | `/api/login` | Abre a sessão | RF08 |
| POST | `/api/logout` | Encerra a sessão | RF08 |
| GET | `/api/perfil` | Mostra nome e e-mail | RF09 |
| PUT | `/api/perfil` | Altera nome e e-mail | RF09 |
| PUT | `/api/perfil/senha` | Altera a senha | RF09 |
| GET | `/api/categorias` | Lista as categorias do usuário | RF10 |
| POST | `/api/categorias` | Adiciona uma categoria | RF10 |
| PUT | `/api/categorias/{id}` | Renomeia uma categoria | RF10 |
| DELETE | `/api/categorias/{id}` | Remove uma categoria que não está em uso | RF10 |
| GET | `/api/lancamentos?mes=2026-12` | Lista os lançamentos do mês, com filtros | RF01 |
| POST | `/api/lancamentos` | Cadastra receita ou despesa | RF01, RF02 |
| PUT | `/api/lancamentos/{id}` | Edita um lançamento | RF01 |
| DELETE | `/api/lancamentos/{id}` | Exclui um lançamento | RF01 |
| POST | `/api/compras-parceladas` | Cadastra a compra e gera as parcelas | RF07 |
| DELETE | `/api/compras-parceladas/{id}` | Exclui a compra e as parcelas | RF07 |
| GET | `/api/recorrentes` | Lista os lançamentos recorrentes | RF11 |
| POST | `/api/recorrentes` | Cadastra um recorrente | RF11 |
| PUT | `/api/recorrentes/{id}` | Edita um recorrente | RF11 |
| DELETE | `/api/recorrentes/{id}` | Exclui um recorrente | RF11 |
| POST | `/api/recorrentes/lancar?mes=2026-12` | Lança os recorrentes que faltam no mês | RF11 |
| GET | `/api/metas?mes=2026-12` | Lista as metas do mês com o percentual usado | RF06 |
| POST | `/api/metas` | Cria ou edita a meta da categoria no mês | RF06 |
| DELETE | `/api/metas/{id}` | Remove uma meta | RF06 |
| GET | `/api/painel?mes=2026-12` | Devolve totais, evolução, gastos por categoria, parcelas futuras e avisos | RF03, RF06 |
| GET | `/api/dashboard/modelos` | Lista os 5 modelos, os filtros de cada um e as categorias do usuário | RF04 |
| POST | `/api/dashboard` | Recebe modelo e filtros e devolve KPIs, gráficos, tabela e resumo (sem texto livre; funciona sem a IA) | RF04, RNF06 |
| POST | `/api/assistente` | Recebe o pedido em texto, a IA o converte em modelo e filtros e devolve o dashboard, ou o aviso de pedido não atendido com um modelo sugerido | RF04, RF05 |
| GET | `/api/dashboards-salvos` | Lista os dashboards salvos do usuário | RF12 |
| POST | `/api/dashboards-salvos` | Salva o modelo e os filtros com um nome | RF12 |
| GET | `/api/dashboards-salvos/{id}` | Reabre o dashboard recalculando com os dados atuais | RF12 |
| DELETE | `/api/dashboards-salvos/{id}` | Exclui um dashboard salvo | RF12 |

---

## 4.5. Segurança

- **Senhas:** guardadas somente como hash, com `generate_password_hash`, do Werkzeug. Nunca aparecem em texto no banco, nos logs ou no GitHub (RNF03).
- **Sessão:** depois do login, o Flask guarda o usuário na sessão, assinada com uma chave secreta que fica no `.env`.
- **Isolamento dos dados:** cada tabela tem `id_usuario`, as consultas sempre filtram pelo usuário logado, e as chaves estrangeiras compostas do banco impedem misturar dados de pessoas diferentes (RNF04 e RN08).
- **Segredos:** chaves de API e a chave da sessão ficam no `.env`, que está no `.gitignore`. O repositório traz apenas o `.env.example`, sem valores reais (RNF01).
- **IA externa:** recebe somente o pedido, os nomes das categorias e os totais já calculados, nunca os lançamentos (RNF04). Ela devolve apenas modelo e filtros em JSON, validados contra o catálogo, e um resumo que só pode citar números calculados pelo sistema (RNF02).
- **Dados de exemplo:** a conta de demonstração do repositório usa dados fictícios e uma senha de teste, e serve só para conhecer o sistema.

---

## 4.6. Modelo de Dados

**Modelo Descritivo**

Deseja-se criar um banco de dados para o ContaClara, um aplicativo de controle financeiro pessoal, contendo informações sobre usuários, categorias, lançamentos, lançamentos recorrentes, compras parceladas, metas, pedidos feitos ao assistente e dashboards salvos. Sobre os usuários deseja-se manter o nome, o e-mail, a senha protegida (hash) e a data de cadastro, e cada e-mail só pode ter uma conta. Cada usuário possui as suas próprias categorias, lançamentos, recorrentes, compras, metas e pedidos, e não tem acesso aos dados de outro usuário. Sobre as categorias deseja-se manter o nome, que não se repete para o mesmo usuário. Sobre os lançamentos, que podem ser receitas ou despesas, deseja-se manter o tipo, a descrição, o valor, a data e, para as despesas, a categoria e a classificação (fixa ou variável). Cada despesa pertence a uma única categoria, e uma categoria pode ter vários lançamentos. Sobre as compras parceladas deseja-se manter a descrição, o valor total, o número de parcelas, a data da compra e a categoria. Cada parcela de uma compra é registrada como um lançamento, com o número da parcela, e o valor total é dividido entre as parcelas. Sobre os lançamentos recorrentes, como salário e aluguel, deseja-se manter o tipo, a descrição, o valor, o dia do mês, se está ativo e, para as despesas, a categoria e a classificação; cada lançamento criado a partir de um recorrente guarda essa origem, e o mesmo recorrente só pode ser lançado uma vez por mês. Sobre as metas deseja-se manter a categoria, o mês de referência e o limite, e cada categoria só pode ter uma meta por mês. Sobre os pedidos feitos ao assistente deseja-se manter o texto, se o pedido foi atendido, o modelo e os filtros que a IA entendeu, a mensagem de aviso e a data, para permitir a conferência nos testes. Sobre os dashboards salvos deseja-se manter o nome, que não se repete para o mesmo usuário, o modelo (um dos cinco do catálogo), os filtros e a data de criação; os números não são guardados, pois o dashboard é recalculado a cada abertura.

### 4.6.1. Modelo Entidade-Relacionamento (MER)

![Modelo Entidade-Relacionamento do ContaClara](images/modelo-er.png "Modelo Entidade-Relacionamento do ContaClara.")

### 4.6.2. Esquema Relacional

![Esquema Relacional do ContaClara](images/esquema-relacional.png "Esquema Relacional do ContaClara.")

### 4.6.3. Modelo Físico (Script SQL)

O script de criação das tabelas fica versionado em [`src/db/script.sql`](../src/db/script.sql).

```sql
-- -----------------------------------------------------
-- Banco de dados: contaclara
-- ContaClara: controle financeiro pessoal com IA
-- SGBD: PostgreSQL
-- -----------------------------------------------------

DROP SCHEMA IF EXISTS contaclara CASCADE;
CREATE SCHEMA contaclara;
SET search_path TO contaclara;

-- -----------------------------------------------------
-- Tabela usuario
-- A senha é guardada somente como hash, nunca em texto
-- -----------------------------------------------------
CREATE TABLE usuario (
  id_usuario     SERIAL PRIMARY KEY,
  nome           VARCHAR(100) NOT NULL,
  email          VARCHAR(150) NOT NULL,
  senha_hash     VARCHAR(255) NOT NULL,
  data_cadastro  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Um e-mail só pode ter uma conta (maiúsculas e minúsculas contam igual)
CREATE UNIQUE INDEX uk_usuario_email ON usuario (lower(email));

-- -----------------------------------------------------
-- Tabela categoria
-- Cada usuário tem as suas categorias
-- -----------------------------------------------------
CREATE TABLE categoria (
  id_categoria SERIAL PRIMARY KEY,
  id_usuario   INT NOT NULL REFERENCES usuario (id_usuario) ON DELETE CASCADE,
  nome         VARCHAR(50) NOT NULL,
  CONSTRAINT uk_categoria_usuario UNIQUE (id_categoria, id_usuario)
);

CREATE UNIQUE INDEX uk_categoria_nome ON categoria (id_usuario, lower(nome));

-- -----------------------------------------------------
-- Tabela compra_parcelada
-- Guarda a compra original; cada parcela vira um lançamento
-- -----------------------------------------------------
CREATE TABLE compra_parcelada (
  id_compra     SERIAL PRIMARY KEY,
  id_usuario    INT NOT NULL REFERENCES usuario (id_usuario) ON DELETE CASCADE,
  id_categoria  INT NOT NULL,
  descricao     VARCHAR(100) NOT NULL,
  valor_total   NUMERIC(10,2) NOT NULL,
  num_parcelas  INT NOT NULL,
  data_compra   DATE NOT NULL,
  CONSTRAINT ck_compra_valor    CHECK (valor_total > 0),
  CONSTRAINT ck_compra_parcelas CHECK (num_parcelas >= 2),
  CONSTRAINT uk_compra_usuario  UNIQUE (id_compra, id_usuario),
  CONSTRAINT fk_compra_categoria FOREIGN KEY (id_categoria, id_usuario)
    REFERENCES categoria (id_categoria, id_usuario)
);

-- -----------------------------------------------------
-- Tabela lancamento_recorrente
-- Modelo de receita ou despesa fixa que se repete todo mês
-- (salário, aluguel, internet, assinaturas...)
-- -----------------------------------------------------
CREATE TABLE lancamento_recorrente (
  id_recorrente  SERIAL PRIMARY KEY,
  id_usuario     INT NOT NULL REFERENCES usuario (id_usuario) ON DELETE CASCADE,
  id_categoria   INT NULL,
  tipo           VARCHAR(10) NOT NULL,
  classificacao  VARCHAR(10) NULL,
  descricao      VARCHAR(100) NOT NULL,
  valor          NUMERIC(10,2) NOT NULL,
  dia_mes        INT NOT NULL,
  ativo          BOOLEAN NOT NULL DEFAULT TRUE,
  CONSTRAINT ck_recorrente_tipo          CHECK (tipo IN ('Receita', 'Despesa')),
  CONSTRAINT ck_recorrente_classificacao CHECK (classificacao IN ('Fixa', 'Variável')),
  CONSTRAINT ck_recorrente_valor         CHECK (valor > 0),
  CONSTRAINT ck_recorrente_dia           CHECK (dia_mes BETWEEN 1 AND 28),
  CONSTRAINT ck_recorrente_despesa       CHECK (
    tipo = 'Receita' OR (id_categoria IS NOT NULL AND classificacao IS NOT NULL)
  ),
  CONSTRAINT uk_recorrente_usuario UNIQUE (id_recorrente, id_usuario),
  CONSTRAINT fk_recorrente_categoria FOREIGN KEY (id_categoria, id_usuario)
    REFERENCES categoria (id_categoria, id_usuario)
);

-- -----------------------------------------------------
-- Tabela lancamento
-- Receitas, despesas e parcelas de compras parceladas
-- -----------------------------------------------------
CREATE TABLE lancamento (
  id_lancamento   SERIAL PRIMARY KEY,
  id_usuario      INT NOT NULL REFERENCES usuario (id_usuario) ON DELETE CASCADE,
  id_categoria    INT NULL,
  id_compra       INT NULL,
  id_recorrente   INT NULL,
  tipo            VARCHAR(10) NOT NULL,
  classificacao   VARCHAR(10) NULL,
  descricao       VARCHAR(100) NOT NULL,
  valor           NUMERIC(10,2) NOT NULL,
  data_lancamento DATE NOT NULL,
  numero_parcela  INT NULL,
  CONSTRAINT ck_lancamento_tipo          CHECK (tipo IN ('Receita', 'Despesa')),
  CONSTRAINT ck_lancamento_classificacao CHECK (classificacao IN ('Fixa', 'Variável')),
  CONSTRAINT ck_lancamento_valor         CHECK (valor > 0),
  CONSTRAINT ck_lancamento_despesa       CHECK (
    tipo = 'Receita' OR (id_categoria IS NOT NULL AND classificacao IS NOT NULL)
  ),
  CONSTRAINT ck_lancamento_parcela       CHECK (
    (id_compra IS NULL AND numero_parcela IS NULL)
    OR (id_compra IS NOT NULL AND numero_parcela >= 1)
  ),
  CONSTRAINT uk_lancamento_parcela    UNIQUE (id_compra, numero_parcela),
  CONSTRAINT fk_lancamento_categoria FOREIGN KEY (id_categoria, id_usuario)
    REFERENCES categoria (id_categoria, id_usuario),
  CONSTRAINT fk_lancamento_compra FOREIGN KEY (id_compra, id_usuario)
    REFERENCES compra_parcelada (id_compra, id_usuario) ON DELETE CASCADE,
  -- ao apagar o recorrente, só id_recorrente vira nulo (exige PostgreSQL 15 ou superior)
  CONSTRAINT fk_lancamento_recorrente FOREIGN KEY (id_recorrente, id_usuario)
    REFERENCES lancamento_recorrente (id_recorrente, id_usuario) ON DELETE SET NULL (id_recorrente)
);

-- Um recorrente só pode gerar um lançamento por mês (RN09)
CREATE UNIQUE INDEX uk_lancamento_recorrente_mes
  ON lancamento (id_recorrente, (EXTRACT(YEAR FROM data_lancamento)), (EXTRACT(MONTH FROM data_lancamento)));

-- -----------------------------------------------------
-- Tabela meta
-- Um limite por categoria em cada mês
-- -----------------------------------------------------
CREATE TABLE meta (
  id_meta      SERIAL PRIMARY KEY,
  id_usuario   INT NOT NULL REFERENCES usuario (id_usuario) ON DELETE CASCADE,
  id_categoria INT NOT NULL,
  mes_ref      DATE NOT NULL,
  limite       NUMERIC(10,2) NOT NULL,
  CONSTRAINT ck_meta_limite CHECK (limite > 0),
  CONSTRAINT ck_meta_mes    CHECK (mes_ref = date_trunc('month', mes_ref)::date),
  CONSTRAINT uk_meta_categoria_mes UNIQUE (id_categoria, mes_ref),
  CONSTRAINT fk_meta_categoria FOREIGN KEY (id_categoria, id_usuario)
    REFERENCES categoria (id_categoria, id_usuario)
);

-- -----------------------------------------------------
-- Tabela dashboard_salvo
-- Guarda o modelo e os filtros escolhidos, nunca os números:
-- ao reabrir, o dashboard é recalculado com os dados atuais
-- -----------------------------------------------------
CREATE TABLE dashboard_salvo (
  id_dashboard  SERIAL PRIMARY KEY,
  id_usuario    INT NOT NULL REFERENCES usuario (id_usuario) ON DELETE CASCADE,
  nome          VARCHAR(80) NOT NULL,
  modelo        VARCHAR(30) NOT NULL,
  filtros       JSONB NOT NULL DEFAULT '{}',
  data_criacao  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT ck_dashboard_modelo CHECK (modelo IN
    ('visao_geral_mes','evolucao_mensal','foco_categoria','metas_mes','compromissos_futuros'))
);
CREATE UNIQUE INDEX uk_dashboard_nome ON dashboard_salvo (id_usuario, lower(nome));

-- -----------------------------------------------------
-- Tabela pedido_chat
-- Histórico dos pedidos em texto feitos ao assistente.
-- Quando atendido, guarda o modelo e os filtros que a IA entendeu
-- -----------------------------------------------------
CREATE TABLE pedido_chat (
  id_pedido    SERIAL PRIMARY KEY,
  id_usuario   INT NOT NULL REFERENCES usuario (id_usuario) ON DELETE CASCADE,
  texto        VARCHAR(300) NOT NULL,
  atendido     BOOLEAN NOT NULL,
  modelo       VARCHAR(30) NULL,
  filtros      JSONB NULL,
  mensagem     VARCHAR(200) NULL,
  data_pedido  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT ck_pedido_modelo CHECK (modelo IS NULL OR modelo IN
    ('visao_geral_mes','evolucao_mensal','foco_categoria','metas_mes','compromissos_futuros'))
);

-- Índices para as consultas dos gráficos
CREATE INDEX ix_lancamento_usuario_data ON lancamento (id_usuario, data_lancamento);
CREATE INDEX ix_lancamento_categoria    ON lancamento (id_categoria);
```

**Regras de negócio garantidas pelo banco**

| Regra | Como o banco garante |
|---|---|
| RN01: valor maior que zero e data obrigatória | `ck_lancamento_valor` e `data_lancamento NOT NULL` |
| RN02: despesa com categoria e classificação | `ck_lancamento_despesa` |
| RN03: uma meta por categoria e mês | `uk_meta_categoria_mes` |
| RN04: soma das parcelas igual ao total da compra | Garantida pelo aplicativo, que divide o valor e ajusta a última parcela |
| RN05: um e-mail por conta | `uk_usuario_email`, que ignora maiúsculas e minúsculas |
| RN06: senha com pelo menos 8 caracteres | Garantida pelo aplicativo; o banco guarda só o hash |
| RN07: categoria sem nome repetido e que não é removida se estiver em uso | `uk_categoria_nome` e as chaves estrangeiras, que impedem apagar categoria usada |
| RN08: cada usuário só vê os próprios dados | Chaves estrangeiras compostas com `id_usuario` impedem usar categoria, compra ou recorrente de outra pessoa; as consultas do aplicativo sempre filtram pelo usuário logado |
| RN09: recorrente lançado uma vez por mês | `uk_lancamento_recorrente_mes`, que impede dois lançamentos do mesmo recorrente no mesmo mês, mesmo em dias diferentes |
| RN10: dia do recorrente de 1 a 28 | `ck_recorrente_dia` |
| RN11: só modelos do catálogo | `ck_dashboard_modelo` e `ck_pedido_modelo`; o limite de 24 meses é validado pelo aplicativo |
| RN12: nome único por usuário nos dashboards salvos | `uk_dashboard_nome`, que ignora maiúsculas e minúsculas |

### 4.6.4. Dados de exemplo

O arquivo [`src/db/dados-exemplo.sql`](../src/db/dados-exemplo.sql) cria uma conta de demonstração com dados fictícios de agosto a dezembro de 2026: 14 lançamentos em dezembro (entradas de R$ 5.300,00 e despesas de R$ 1.920,00), uma compra parcelada em 10 vezes, metas do mês, quatro lançamentos recorrentes, três dashboards salvos e dois pedidos ao assistente. Os mesmos números aparecem no protótipo de alta fidelidade, o que permite conferir as telas com o banco. A conta é `lorraine@exemplo.com`, com a senha de teste `demo1234`, guardada como hash.
