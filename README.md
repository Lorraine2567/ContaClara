# ContaClara

`Sistemas de Informação`

`Projeto Pessoal`

`Férias 2026/2027`

O ContaClara é um aplicativo web de controle financeiro pessoal. Muitas pessoas anotam os gastos em cadernos, planilhas ou nem chegam a anotar, e assim fica difícil saber com o que o dinheiro está sendo gasto, quanto ainda falta pagar das compras parceladas e se o mês está dentro do planejado.

Cada pessoa cria a sua conta, com login e senha, e reúne em um só lugar as receitas, as despesas fixas e variáveis, as compras parceladas, os lançamentos que se repetem todo mês e as metas de gasto por categoria. Além dos gráficos fixos, o usuário monta dashboards com indicadores (KPIs), gráficos e tabela no assistente: escolhe um entre cinco modelos e os filtros, ou escreve o que quer ver e a IA converte o pedido em modelo e filtros. Os dashboards preferidos podem ser salvos. Todos os números vêm do banco de dados: a IA interpreta o pedido e escreve o resumo, mas não cria valores nem gera código.

> **Situação do projeto:** a documentação, o protótipo e o banco de dados estão prontos (Sprint 0). O código da aplicação será desenvolvido a partir de 04/01/2027, conforme o planejamento abaixo.

## Prévia do protótipo

As imagens abaixo vêm do [protótipo de alta fidelidade](docs/prototipo-alta-fidelidade.pdf) e mostram como o sistema deve ficar. Os dados são fictícios.

![Prévia do Painel](docs/images/previa-painel.png)

![Prévia do Assistente IA](docs/images/previa-assistente.png)

## Autora

* Lorraine Carvalho da Silva

## Tecnologias

* **Back-end:** Python com Flask
* **Front-end:** HTML, CSS e JavaScript, com Chart.js para os gráficos
* **Banco de dados:** PostgreSQL 15 ou superior (psycopg2)
* **Inteligência artificial:** API de um modelo de linguagem (escolha na Sprint 3)
* **Gestão e versionamento:** GitHub Projects, Git e GitHub

## Instruções de utilização

### Banco de dados (já disponível)

Com o PostgreSQL 15 ou superior instalado, crie o banco e rode os scripts:

```bash
createdb contaclara
psql -d contaclara -f src/db/script.sql
psql -d contaclara -f src/db/dados-exemplo.sql
```

O segundo script é opcional e cria uma conta de demonstração com dados fictícios (`lorraine@exemplo.com`, senha de teste `demo1234`).

### Aplicação (a partir da Sprint 1)

Assim que a primeira versão do sistema estiver disponível, esta seção será complementada com os passos para instalar as dependências (`requirements.txt`), configurar o arquivo `.env` a partir do `.env.example` e executar a aplicação.

# Documentação

<ol>
<li><a href="docs/01-contexto.md">Contexto</a>: introdução, problema, objetivos, justificativa e público-alvo</li>
<li><a href="docs/02-planejamento.md">Planejamento</a>: metodologia, cronograma das sprints, backlog priorizado, histórias de usuário, riscos e plano de testes</li>
<li><a href="docs/03-modelagem.md">Modelagem da Solução</a>: situação atual, requisitos, regras de negócio e processos em BPMN</li>
<li><a href="docs/04-projeto-solucao.md">Projeto da Solução</a>: tecnologias, arquitetura, wireframes, rotas da API, segurança e modelo de dados</li>
<li><a href="docs/prototipo-alta-fidelidade.pdf">Protótipo de alta fidelidade</a> (PDF)</li>
</ol>

# Planejamento

| Sprint | Período | Entregas |
|---|---|---|
| Sprint 0 | 16/12 a 24/12/2026 | Contexto, planejamento, modelagem, projeto da solução, protótipo e banco de dados |
| Sprint 1 | 25/12/2026 a 10/01/2027 | Ambiente, cadastro e login, categorias e lançamentos |
| Sprint 2 | 11/01 a 24/01/2027 | Gráficos fixos, metas, compras parceladas, perfil e lançamentos recorrentes |
| Sprint 3 | 25/01 a 14/02/2027 | Dashboards com o assistente de IA |
| Sprint 4 | 15/02 a 28/02/2027 | Testes, documentação final e publicação |

# Código

* [Script SQL do banco de dados](src/db/script.sql)
* [Dados de exemplo (fictícios)](src/db/dados-exemplo.sql)
* Código-fonte da aplicação (em breve)

## Estrutura do repositório

```
contaclara/
├── docs/                  documentação, imagens, diagramas e protótipo
├── src/
│   └── db/                script.sql e dados-exemplo.sql
├── .env.example           modelo das variáveis de ambiente (sem segredos)
├── requirements.txt       dependências do Python
└── README.md
```

## Segurança

Senhas são guardadas somente como hash. Chaves de API e a chave da sessão ficam no arquivo `.env`, que não vai para o GitHub; o repositório traz apenas o `.env.example`. Todos os dados exibidos no projeto são fictícios.

# Apresentação

* Apresentação da solução (em breve)

## Histórico de versões

* 0.1.0
    * Documentação da Sprint 0: contexto, planejamento, modelagem, projeto da solução, protótipo de alta fidelidade e banco de dados.
* 0.0.1
    * Criação do repositório e início do levantamento de requisitos.
