# Introdução

O controle das finanças pessoais envolve diferentes atividades, como registrar receitas e despesas, acompanhar compras parceladas, definir limites de gasto e analisar para onde o dinheiro está indo. Para que isso funcione, as informações precisam estar organizadas, atualizadas e fáceis de consultar.

Nesse contexto, o projeto ContaClara propõe desenvolver um aplicativo web que reúna essas informações e permita acompanhá-las por meio de gráficos fixos e de dashboards montados por um assistente com inteligência artificial.

## Problema

Muitas pessoas controlam o dinheiro em anotações, planilhas, extratos e faturas separadas, ou nem chegam a registrar os gastos. Essa situação dificulta saber com o que se gasta, quanto das próximas faturas já está comprometido com parcelas e se o mês está dentro do planejado. Além disso, o controle manual pode gerar esquecimentos, erros e retrabalho.

Diante desse cenário, identifica-se a necessidade de centralizar as informações financeiras e facilitar a sua análise.

## Objetivos

### Objetivo geral

Desenvolver o ContaClara, um aplicativo web para registrar, organizar e analisar as finanças pessoais, ajudando o usuário a tomar decisões sobre os gastos.

### Objetivos específicos

- Permitir o cadastro e o gerenciamento de receitas e despesas.
- Permitir que cada pessoa crie a sua conta, com login e senha, e acesse somente os próprios dados.
- Permitir o cadastro de categorias próprias e de lançamentos que se repetem todo mês, como salário e aluguel.
- Classificar as despesas como fixas ou variáveis, por categoria.
- Registrar compras parceladas e distribuir as parcelas nos meses correspondentes.
- Permitir a definição de metas de gasto por categoria, com avisos.
- Apresentar gráficos de gastos por categoria e por mês.
- Montar dashboards com indicadores (KPIs) e gráficos, a partir de modelos e filtros ou de pedidos escritos a um assistente com IA, e salvar os preferidos.

## Justificativa

A escolha do tema se justifica pela importância de organizar o próprio dinheiro e pela dificuldade de acompanhar informações espalhadas em diferentes lugares. O assistente com IA busca facilitar a consulta, pois o usuário monta o dashboard escolhendo opções ou pedindo com as próprias palavras.

O projeto também permite aplicar conhecimentos do curso de Sistemas de Informação, como análise de requisitos, modelagem, desenvolvimento de software e banco de dados.

## Público-alvo

Pessoas que querem organizar as finanças pessoais, com diferentes níveis de familiaridade com tecnologia.

**Estudante que trabalha:** tem renda limitada e faz compras parceladas. Precisa saber quanto já está comprometido nos próximos meses.

**Responsável pelas contas da casa:** acompanha despesas fixas e variáveis da família. Precisa comparar os meses e identificar onde os gastos aumentaram.

Considerando essa diversidade, o aplicativo deve ter uma interface clara, organizada e fácil de usar.

### Personas

Personas são personagens semifictícios que representam quem vai usar o sistema. As três abaixo foram criadas a partir do público-alvo e das dificuldades mais comuns no controle financeiro pessoal, e não vêm de entrevistas reais.

**Persona 1: estudante que trabalha**

- **Perfil:** Marina Souza, 22 anos, estuda e trabalha.
- **Dificuldades hoje (AS-IS):** faz várias compras parceladas e não sabe quanto das próximas faturas já está comprometido.
- **O que espera do sistema (TO-BE):** ver as parcelas por mês e ser avisada quando estiver perto de passar da meta.

**Persona 2: responsável pelas contas da casa**

- **Perfil:** Carlos Lima, 38 anos, paga as contas fixas e variáveis da família.
- **Dificuldades hoje (AS-IS):** anota em uma planilha, mas demora para descobrir em qual categoria o gasto aumentou.
- **O que espera do sistema (TO-BE):** comparar os meses e pedir ao assistente o dashboard de que precisa.

**Persona 3: profissional com renda variável**

- **Perfil:** Rafael Alves, 29 anos, recebe um salário fixo e faz trabalhos extras como freelancer.
- **Dificuldades hoje (AS-IS):** precisa anotar de novo, todo mês, o salário, o aluguel e as assinaturas, e esquece de registrar parte da renda extra.
- **O que espera do sistema (TO-BE):** cadastrar uma vez o que se repete todo mês, registrar a renda extra quando ela aparece e ver quanto sobrou no mês.
