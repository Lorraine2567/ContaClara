# Levantamento de Requisitos

Projeto: Controle de Contas com IA
Versão: 1.0
Data: 16/12/2026

## 1. Objetivo

Desenvolver um aplicativo web de controle financeiro pessoal, no qual o usuário registra receitas e despesas, define metas de gasto e acompanha os resultados em gráficos fixos ou gerados por um chat com inteligência artificial.

## 2. Problema

Quem controla as próprias contas precisa saber quanto recebeu, quanto gastou, com o que gastou e se está dentro do planejado. Gráficos fixos respondem apenas às perguntas previstas. O chat permite pedir outras visualizações conforme a necessidade.

## 3. Público-alvo

Pessoas que querem organizar as finanças pessoais de forma simples.

## 4. Requisitos funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RF01 | Gerenciar receitas e despesas | O sistema deve permitir cadastrar, editar e excluir receitas e despesas. |
| RF02 | Classificar despesas | O sistema deve permitir classificar cada despesa como fixa ou variável, com categoria e data. |
| RF03 | Exibir gráficos fixos | O sistema deve mostrar gráficos de gastos por categoria e por mês. |
| RF04 | Gerar gráficos pelo chat | O sistema deve gerar gráficos a partir de pedidos escritos pelo usuário no chat. |
| RF05 | Avisar pedido não atendido | O sistema deve avisar quando o pedido feito no chat não puder ser atendido. |
| RF06 | Controlar metas de gasto | O sistema deve permitir definir um limite mensal por categoria, mostrar o percentual usado e avisar quando chegar a 80% ou passar do limite. |
| RF07 | Cadastrar compras parceladas | O sistema deve permitir cadastrar compras parceladas e lançar cada parcela no mês correspondente. |

## 5. Requisitos não funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RNF01 | Segurança das informações | Chaves de API, senhas e dados financeiros reais não devem ser publicados no GitHub. |
| RNF02 | Confiabilidade dos valores | Os valores dos gráficos devem vir do banco de dados e nunca ser criados pela IA. |

## 6. Regras de negócio

| Código | Regra |
|---|---|
| RN01 | Toda receita ou despesa deve ter valor maior que zero e data. |
| RN02 | Toda despesa deve ter uma categoria e ser fixa ou variável. |
| RN03 | Cada categoria pode ter somente uma meta por mês. |
| RN04 | A soma das parcelas deve ser igual ao valor total da compra. |

## 7. Fora do escopo da primeira versão

- Login e múltiplos usuários.
- Aplicativo para celular.
- Importação de extrato.
- Conexão com bancos.
- Metas de economia, como juntar dinheiro para uma viagem.

## 8. Cronograma

| Sprint | Período | Entregas |
|---|---|---|
| Sprint 0 | 16/12/2026 a 03/01/2027 | Requisitos, modelagem e wireframes |
| Sprint 1 | 04/01 a 17/01/2027 | Python, banco de dados e cadastro (RF01, RF02, RF07) |
| Sprint 2 | 18/01 a 31/01/2027 | Gráficos fixos e metas (RF03, RF06) |
| Sprint 3 | 01/02 a 14/02/2027 | Chat com IA (RF04, RF05) |
| Sprint 4 | 15/02 a 28/02/2027 | Testes, documentação final e publicação |
