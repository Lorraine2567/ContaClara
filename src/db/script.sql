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
