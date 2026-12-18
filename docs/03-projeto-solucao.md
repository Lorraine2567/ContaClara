# 3. Projeto da Solução

Pré-requisitos: [Modelagem da Solução](02-modelagem.md)

Nesta etapa, os processos e requisitos mapeados são traduzidos em uma arquitetura de software: as tecnologias, a organização do sistema, as telas e o modelo de dados do ContaClara.

---

## 3.1. Tecnologias Utilizadas

| Dimensão | Tecnologia / Ferramenta |
| :--- | :--- |
| **SGBD** | PostgreSQL |
| **Front-end** | HTML, CSS e JavaScript |
| **Gráficos** | Chart.js |
| **Back-end** | Python com Flask (API que devolve os dados em JSON) |
| **Acesso ao banco** | psycopg2 |
| **Inteligência artificial** | API de um modelo de linguagem (a escolha será feita na Sprint 3, depois de conferir limite gratuito e custo) |
| **Prototipação** | Wireframes e protótipo de alta fidelidade |
| **Deploy / Hospedagem** | Execução local durante o desenvolvimento e a apresentação |
| **Gerenciamento de Projeto** | GitHub Projects (Sprints) |
| **Versionamento** | Git e GitHub |
| **IDE** | Visual Studio Code |

---

## 3.2. Arquitetura da Solução

![Arquitetura da solução do ContaClara](images/arquitetura.png "Arquitetura da solução do ContaClara.")

O ContaClara é um sistema web em três camadas. O usuário acessa pelo navegador as telas do front-end (HTML, CSS e JavaScript), que mostram os gráficos com Chart.js e trocam dados com o back-end por meio de requisições HTTP em formato JSON. O back-end, em Python com Flask, aplica as regras de negócio e grava e consulta as informações no banco de dados PostgreSQL.

No assistente, a pergunta do usuário segue cinco passos: (1) a IA interpreta a pergunta e devolve a categoria, o período e o tipo de gráfico; (2) o back-end valida esses parâmetros; (3) o banco retorna os lançamentos; (4) o sistema gera o gráfico e calcula os totais; (5) a IA escreve um resumo usando apenas os números já calculados. A IA não acessa o banco e não cria valores, o que atende ao requisito RNF02. As chaves da API ficam fora do repositório, conforme o RNF01.

---

## 3.3. Wireframes (Esquemáticas de Tela)

Os wireframes definem de forma esquemática o layout de cada tela antes da codificação e refletem os requisitos funcionais do projeto. Todas as telas têm um menu lateral fixo com o Painel, os Lançamentos, as Metas de gastos e o Assistente IA.

![Wireframe do Painel referente aos RF03, RF06 e RF07](images/wireframe-01-painel.png "Wireframe do Painel - RF03, RF06 e RF07")

![Wireframe da tela Lançamentos referente aos RF01, RF02 e RF07](images/wireframe-02-lancamentos.png "Wireframe da tela Lançamentos - RF01, RF02 e RF07")

![Wireframe da tela Metas de gastos referente ao RF06](images/wireframe-03-metas.png "Wireframe da tela Metas de gastos - RF06")

![Wireframe da tela Assistente IA referente aos RF04 e RF05](images/wireframe-04-assistente.png "Wireframe da tela Assistente IA - RF04 e RF05")

### 3.3.1. Protótipo de alta fidelidade

O visual do sistema segue o [protótipo de alta fidelidade do ContaClara](prototipo-alta-fidelidade.pdf), que mostra as cores, os cartões e o formato do assistente. Os valores exibidos no protótipo são fictícios.

---

## 3.4. Modelo de Dados

**Modelo Descritivo**

Deseja-se criar um banco de dados para o ContaClara, um aplicativo de controle financeiro pessoal, contendo informações sobre categorias, lançamentos, compras parceladas, metas e pedidos feitos ao assistente. Sobre as categorias deseja-se manter o nome. Sobre os lançamentos, que podem ser receitas ou despesas, deseja-se manter o tipo, a descrição, o valor, a data e, para as despesas, a categoria e a classificação (fixa ou variável). Cada despesa pertence a uma única categoria, e uma categoria pode ter vários lançamentos. Sobre as compras parceladas deseja-se manter a descrição, o valor total, o número de parcelas, a data da compra e a categoria. Cada parcela de uma compra é registrada como um lançamento, com o número da parcela, e o valor total é dividido entre as parcelas. Sobre as metas deseja-se manter a categoria, o mês de referência e o limite, e cada categoria só pode ter uma meta por mês. Sobre os pedidos feitos ao assistente deseja-se manter o texto, se o pedido foi atendido, a mensagem de aviso e a data, para permitir a conferência nos testes.

### 3.4.1. Modelo Entidade-Relacionamento (MER)

![Modelo Entidade-Relacionamento do ContaClara](images/modelo-er.png "Modelo Entidade-Relacionamento do ContaClara.")

### 3.4.2. Esquema Relacional

![Esquema Relacional do ContaClara](images/esquema-relacional.png "Esquema Relacional do ContaClara.")

### 3.4.3. Modelo Físico (Script SQL)

O script de criação das tabelas fica versionado em `src/db/script.sql`.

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
-- Tabela categoria
-- -----------------------------------------------------
CREATE TABLE categoria (
  id_categoria SERIAL PRIMARY KEY,
  nome         VARCHAR(50) NOT NULL UNIQUE
);

-- -----------------------------------------------------
-- Tabela compra_parcelada
-- Guarda a compra original; cada parcela vira um lançamento
-- -----------------------------------------------------
CREATE TABLE compra_parcelada (
  id_compra     SERIAL PRIMARY KEY,
  id_categoria  INT NOT NULL REFERENCES categoria (id_categoria),
  descricao     VARCHAR(100) NOT NULL,
  valor_total   NUMERIC(10,2) NOT NULL,
  num_parcelas  INT NOT NULL,
  data_compra   DATE NOT NULL,
  CONSTRAINT ck_compra_valor    CHECK (valor_total > 0),
  CONSTRAINT ck_compra_parcelas CHECK (num_parcelas >= 2)
);

-- -----------------------------------------------------
-- Tabela lancamento
-- Receitas, despesas e parcelas de compras parceladas
-- -----------------------------------------------------
CREATE TABLE lancamento (
  id_lancamento   SERIAL PRIMARY KEY,
  id_categoria    INT NULL REFERENCES categoria (id_categoria),
  id_compra       INT NULL REFERENCES compra_parcelada (id_compra) ON DELETE CASCADE,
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
  CONSTRAINT uk_lancamento_parcela UNIQUE (id_compra, numero_parcela)
);

-- -----------------------------------------------------
-- Tabela meta
-- Um limite por categoria em cada mês
-- -----------------------------------------------------
CREATE TABLE meta (
  id_meta      SERIAL PRIMARY KEY,
  id_categoria INT NOT NULL REFERENCES categoria (id_categoria),
  mes_ref      DATE NOT NULL,
  limite       NUMERIC(10,2) NOT NULL,
  CONSTRAINT ck_meta_limite CHECK (limite > 0),
  CONSTRAINT ck_meta_mes    CHECK (mes_ref = date_trunc('month', mes_ref)::date),
  CONSTRAINT uk_meta_categoria_mes UNIQUE (id_categoria, mes_ref)
);

-- -----------------------------------------------------
-- Tabela pedido_chat
-- Histórico dos pedidos feitos ao chat, usado nos testes
-- -----------------------------------------------------
CREATE TABLE pedido_chat (
  id_pedido    SERIAL PRIMARY KEY,
  texto        VARCHAR(300) NOT NULL,
  atendido     BOOLEAN NOT NULL,
  mensagem     VARCHAR(200) NULL,
  data_pedido  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Índices para as consultas dos gráficos
CREATE INDEX ix_lancamento_data      ON lancamento (data_lancamento);
CREATE INDEX ix_lancamento_categoria ON lancamento (id_categoria);
```

**Regras de negócio garantidas pelo banco**

| Regra | Como o banco garante |
| :--- | :--- |
| RN01: valor maior que zero e data obrigatória | `ck_lancamento_valor` e `data_lancamento NOT NULL` |
| RN02: despesa com categoria e classificação | `ck_lancamento_despesa` |
| RN03: uma meta por categoria e mês | `uk_meta_categoria_mes` |
| RN04: soma das parcelas igual ao total da compra | Garantida pelo aplicativo, que divide o valor e ajusta a última parcela |
