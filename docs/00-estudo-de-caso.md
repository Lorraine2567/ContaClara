# Estudo de Caso: Contexto do Negócio e Arquitetura de Processos

Esta etapa busca entender o problema antes de pensar em código ou telas: quem o enfrenta, quais são as entradas e saídas e como o processo está organizado.

## 1. Investigação e fontes ouvidas

**Método:** análise do cenário de controle financeiro pessoal e levantamento das atividades necessárias para acompanhar receitas e despesas.

**Perfis considerados:** duas entrevistas simuladas, criadas para representar possíveis usuários.

**Entrevista simulada 1: Marina, estudante que trabalha**

- **Como controla os gastos hoje?** Anota parte no celular e confere o restante no extrato.
- **O que é mais difícil?** Saber quanto das próximas faturas já está comprometido com parcelas.
- **O que gostaria de saber?** Se ainda pode fazer uma compra sem passar do planejado.

**Entrevista simulada 2: Carlos, responsável pelas contas da casa**

- **Como controla os gastos hoje?** Usa uma planilha, preenchida quando sobra tempo.
- **O que é mais difícil?** Descobrir em qual categoria o gasto aumentou.
- **O que gostaria de saber?** Comparar os meses sem precisar montar os gráficos.

**Principal dor identificada:** as informações ficam espalhadas entre anotações, planilhas, extratos e faturas. Assim, é difícil saber com o que se gasta, quanto ainda há de parcelas a pagar e se o mês está dentro do planejado. O Controle de Contas com IA propõe reunir essas informações em um só lugar.

## 2. Visão geral do processo

**Entrada:**

- Receitas.
- Despesas fixas e variáveis, com categoria e data.
- Compras parceladas.
- Metas de gasto por categoria.
- Pedidos de gráficos feitos no chat.

**Processo:**

- Cadastrar, editar e excluir receitas e despesas.
- Classificar as despesas.
- Lançar as parcelas nos meses correspondentes.
- Comparar os gastos com as metas.
- Consultar os dados e gerar gráficos.

**Saída:**

- Receitas e despesas organizadas.
- Parcelas dos próximos meses.
- Percentual usado de cada meta e avisos.
- Gráficos fixos e gráficos pedidos no chat.

**Representação:** dados financeiros → organização e análise no aplicativo → gráficos, avisos e acompanhamento das contas.

## 3. Arquitetura de processos

1. **Macroprocesso:** gestão das finanças pessoais.
2. **Processos:** primários (registro de receitas e despesas, acompanhamento dos gastos), de suporte (cadastro de categorias) e gerenciais (definição de metas e análise dos resultados).
3. **Subprocesso:** acompanhamento mensal dos gastos.
4. **Atividade:** registrar uma compra parcelada.
5. **Tarefas:** informar o valor total; informar o número de parcelas; escolher a categoria; informar a data; conferir as parcelas; salvar.

## 4. Personas

Personas são personagens semifictícios que representam quem vai usar o sistema. As duas abaixo se baseiam nas entrevistas simuladas.

**Persona 1: estudante que trabalha**

- **Perfil:** Marina Souza, 22 anos, estuda e trabalha.
- **Dificuldades hoje (AS-IS):** faz várias compras parceladas e não sabe quanto das próximas faturas já está comprometido.
- **O que espera do sistema (TO-BE):** ver as parcelas por mês e ser avisada quando estiver perto de passar da meta.

**Persona 2: responsável pelas contas da casa**

- **Perfil:** Carlos Lima, 38 anos, paga as contas fixas e variáveis da família.
- **Dificuldades hoje (AS-IS):** anota em uma planilha, mas demora para descobrir em qual categoria o gasto aumentou.
- **O que espera do sistema (TO-BE):** comparar os meses e pedir pelo chat o gráfico de que precisa.
