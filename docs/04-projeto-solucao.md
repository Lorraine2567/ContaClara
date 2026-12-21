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

No assistente, a pergunta do usuário segue cinco passos: (1) a IA interpreta a pergunta e devolve a categoria, o período e o tipo de gráfico; (2) o back-end valida esses parâmetros; (3) o banco retorna os lançamentos do usuário logado; (4) o sistema gera o gráfico e calcula os totais; (5) a IA escreve um resumo usando apenas os números já calculados. A IA recebe somente a pergunta, os nomes das categorias e os totais. Ela não acessa o banco, não vê a lista de lançamentos e não cria valores, o que atende aos requisitos RNF02 e RNF04. As chaves da API ficam fora do repositório, conforme o RNF01.

---

## 4.3. Wireframes (Esquemáticas de Tela)

Os wireframes definem de forma esquemática o layout de cada tela antes da codificação e refletem os requisitos funcionais do projeto. As telas do sistema têm um menu lateral fixo com o Painel, os Lançamentos, as Metas de gastos, o Assistente IA e as Configurações, e o nome do usuário com o botão Sair no rodapé do menu.

![Wireframe da tela Login e cadastro referente a RF08](images/wireframe-01-login.png "Wireframe da tela Login e cadastro - RF08")

![Wireframe da tela Painel referente a RF03, RF06 e RF07](images/wireframe-02-painel.png "Wireframe da tela Painel - RF03, RF06 e RF07")

![Wireframe da tela Lançamentos referente a RF01, RF02 e RF07](images/wireframe-03-lancamentos.png "Wireframe da tela Lançamentos - RF01, RF02 e RF07")

![Wireframe da tela Metas de gastos referente a RF06](images/wireframe-04-metas.png "Wireframe da tela Metas de gastos - RF06")

![Wireframe da tela Assistente IA referente a RF04 e RF05](images/wireframe-05-assistente.png "Wireframe da tela Assistente IA - RF04 e RF05")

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
| POST | `/api/assistente` | Recebe a pergunta e devolve gráfico, totais e resumo, ou o aviso de pedido não atendido | RF04, RF05 |

---

## 4.5. Segurança

- **Senhas:** guardadas somente como hash, com `generate_password_hash`, do Werkzeug. Nunca aparecem em texto no banco, nos logs ou no GitHub (RNF03).
- **Sessão:** depois do login, o Flask guarda o usuário na sessão, assinada com uma chave secreta que fica no `.env`.
- **Isolamento dos dados:** cada tabela tem `id_usuario`, as consultas sempre filtram pelo usuário logado, e as chaves estrangeiras compostas do banco impedem misturar dados de pessoas diferentes (RNF04 e RN08).
- **Segredos:** chaves de API e a chave da sessão ficam no `.env`, que está no `.gitignore`. O repositório traz apenas o `.env.example`, sem valores reais (RNF01).
- **IA externa:** recebe somente a pergunta, os nomes das categorias e os totais já calculados, nunca os lançamentos (RNF04).
- **Dados de exemplo:** a conta de demonstração do repositório usa dados fictícios e uma senha de teste, e serve só para conhecer o sistema.

---

## 4.6. Modelo de Dados

**Modelo Descritivo**

Deseja-se criar um banco de dados para o ContaClara, um aplicativo de controle financeiro pessoal, contendo informações sobre usuários, categorias, lançamentos, lançamentos recorrentes, compras parceladas, metas e pedidos feitos ao assistente. Sobre os usuários deseja-se manter o nome, o e-mail, a senha protegida (hash) e a data de cadastro, e cada e-mail só pode ter uma conta. Cada usuário possui as suas próprias categorias, lançamentos, recorrentes, compras, metas e pedidos, e não tem acesso aos dados de outro usuário. Sobre as categorias deseja-se manter o nome, que não se repete para o mesmo usuário. Sobre os lançamentos, que podem ser receitas ou despesas, deseja-se manter o tipo, a descrição, o valor, a data e, para as despesas, a categoria e a classificação (fixa ou variável). Cada despesa pertence a uma única categoria, e uma categoria pode ter vários lançamentos. Sobre as compras parceladas deseja-se manter a descrição, o valor total, o número de parcelas, a data da compra e a categoria. Cada parcela de uma compra é registrada como um lançamento, com o número da parcela, e o valor total é dividido entre as parcelas. Sobre os lançamentos recorrentes, como salário e aluguel, deseja-se manter o tipo, a descrição, o valor, o dia do mês, se está ativo e, para as despesas, a categoria e a classificação; cada lançamento criado a partir de um recorrente guarda essa origem, e o mesmo recorrente só pode ser lançado uma vez por mês. Sobre as metas deseja-se manter a categoria, o mês de referência e o limite, e cada categoria só pode ter uma meta por mês. Sobre os pedidos feitos ao assistente deseja-se manter o texto, se o pedido foi atendido, a mensagem de aviso e a data, para permitir a conferência nos testes.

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
  id_recorrente   INT NULL REFERENCES lancamento_recorrente (id_recorrente) ON DELETE SET NULL,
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
  CONSTRAINT uk_lancamento_recorrente UNIQUE (id_recorrente, data_lancamento),
  CONSTRAINT fk_lancamento_categoria FOREIGN KEY (id_categoria, id_usuario)
    REFERENCES categoria (id_categoria, id_usuario),
  CONSTRAINT fk_lancamento_compra FOREIGN KEY (id_compra, id_usuario)
    REFERENCES compra_parcelada (id_compra, id_usuario) ON DELETE CASCADE
);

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
-- Tabela pedido_chat
-- Histórico dos pedidos feitos ao assistente, usado nos testes
-- -----------------------------------------------------
CREATE TABLE pedido_chat (
  id_pedido    SERIAL PRIMARY KEY,
  id_usuario   INT NOT NULL REFERENCES usuario (id_usuario) ON DELETE CASCADE,
  texto        VARCHAR(300) NOT NULL,
  atendido     BOOLEAN NOT NULL,
  mensagem     VARCHAR(200) NULL,
  data_pedido  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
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
| RN08: cada usuário só vê os próprios dados | Chaves estrangeiras compostas (`id_categoria`, `id_usuario`) impedem usar categoria ou compra de outra pessoa; as consultas do aplicativo sempre filtram pelo usuário logado |
| RN09: recorrente lançado uma vez por mês | `uk_lancamento_recorrente` |
| RN10: dia do recorrente de 1 a 28 | `ck_recorrente_dia` |

### 4.6.4. Dados de exemplo

O arquivo [`src/db/dados-exemplo.sql`](../src/db/dados-exemplo.sql) cria uma conta de demonstração com dados fictícios de agosto a dezembro de 2026: 14 lançamentos em dezembro (entradas de R$ 5.300,00 e despesas de R$ 1.920,00), uma compra parcelada em 10 vezes, metas do mês, quatro lançamentos recorrentes e dois pedidos ao assistente. Os mesmos números aparecem no protótipo de alta fidelidade, o que permite conferir as telas com o banco. A conta é `lorraine@exemplo.com`, com a senha de teste `demo1234`, guardada como hash.
