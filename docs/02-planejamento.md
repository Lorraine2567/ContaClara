# 2. Planejamento

Pré-requisito: [Contexto](01-contexto.md)

O planejamento organiza o desenvolvimento do ContaClara em cinco sprints, de 16/12/2026 a 28/02/2027. O trabalho é individual e começa em ritmo leve em dezembro, por causa das férias, e se intensifica em janeiro.

## 2.1. Metodologia

O projeto usa uma versão simplificada do Scrum, adaptada para uma pessoa só.

- **Sprints:** períodos de duas semanas, cada um com um objetivo e uma lista de histórias de usuário.
- **Quadro:** GitHub Projects, com as colunas Backlog, A fazer, Em andamento e Feito.
- **Tarefas:** cada história de usuário vira uma issue no GitHub, com o código do requisito no título (por exemplo, "HU03 - Registrar receitas e despesas"), uma etiqueta de prioridade e a sprint como milestone.
- **Versionamento:** commits pequenos, com mensagens que começam por `feat:`, `fix:` ou `docs:`.
- **Definição de pronto:** uma tarefa só vai para Feito quando o código está no GitHub, as regras de negócio foram testadas, a tela segue o protótipo, a documentação foi atualizada e não há dados reais nem chaves no repositório.

## 2.2. Cronograma das sprints

| Sprint | Período | Objetivo | Entregas | Requisitos |
|---|---|---|---|---|
| Sprint 0 | 16/12/2026 a 03/01/2027 | Planejar o projeto | Contexto, planejamento, modelagem, projeto da solução, protótipo, script do banco com dados de exemplo e estudo básico de Python e Flask | Todos (documentação) |
| Sprint 1 | 04/01 a 17/01/2027 | Base do sistema | Ambiente configurado, conexão com o banco, cadastro e login, categorias e lançamentos | RF01, RF02, RF08, RF10 |
| Sprint 2 | 18/01 a 31/01/2027 | Painel e metas | Gráficos fixos, metas e avisos, compras parceladas, perfil e lançamentos recorrentes | RF03, RF06, RF07, RF09, RF11 |
| Sprint 3 | 01/02 a 14/02/2027 | Assistente de IA | Escolha da API de IA, assistente com gráfico, totais e resumo, e aviso de pedido não atendido | RF04, RF05 |
| Sprint 4 | 15/02 a 28/02/2027 | Testes e publicação | Execução do plano de testes, ajustes, README com prints e instruções, apresentação e divulgação | RNF01 a RNF05 |

## 2.3. Backlog priorizado

As prioridades definem o que entra primeiro e o que pode sair se o prazo apertar. **Essencial** é o que faz o sistema funcionar, **Importante** melhora muito o uso e **Desejável** pode ficar para o fim. Se for preciso cortar, a ordem é: RF11, depois RF09 e, por último, RF07.

| Código | Requisito | Prioridade | Sprint |
|---|---|---|---|
| RF01 | Gerenciar receitas e despesas | Essencial | Sprint 1 |
| RF02 | Classificar despesas | Essencial | Sprint 1 |
| RF03 | Exibir gráficos fixos | Essencial | Sprint 2 |
| RF04 | Gerar gráficos pelo assistente | Essencial | Sprint 3 |
| RF05 | Avisar pedido não atendido | Essencial | Sprint 3 |
| RF06 | Controlar metas de gasto | Importante | Sprint 2 |
| RF07 | Cadastrar compras parceladas | Importante | Sprint 2 |
| RF08 | Criar conta e acessar o sistema | Essencial | Sprint 1 |
| RF09 | Gerenciar perfil | Importante | Sprint 2 |
| RF10 | Gerenciar categorias | Importante | Sprint 1 |
| RF11 | Cadastrar lançamentos recorrentes | Desejável | Sprint 2 |

## 2.4. Histórias de usuário

| Código | Como usuário, eu quero... | Para... | Requisito | Critérios de aceitação |
|---|---|---|---|---|
| HU01 | criar uma conta com nome, e-mail e senha | começar a usar o sistema com os meus próprios dados | RF08 | E-mail repetido e senha com menos de 8 caracteres são recusados. A conta nasce com categorias padrão. |
| HU02 | entrar e sair da minha conta | proteger as minhas informações financeiras | RF08 | Com e-mail e senha corretos abre o Painel. Com dados errados mostra um aviso. O botão Sair encerra a sessão. |
| HU03 | registrar receitas e despesas | ter todo o meu dinheiro em um só lugar | RF01 | Valor maior que zero e data são obrigatórios. Posso editar e excluir o lançamento. |
| HU04 | classificar cada despesa como fixa ou variável e escolher a categoria | saber quanto do meu gasto é obrigatório | RF02 | A despesa só é salva com categoria e classificação. |
| HU05 | cadastrar uma compra parcelada | ver quanto das próximas faturas já está comprometido | RF07 | As parcelas caem nos meses certos e somam o valor total. O Painel mostra as parcelas futuras. |
| HU06 | ver gráficos de gastos por categoria e por mês | entender para onde o dinheiro está indo | RF03 | Os gráficos mudam quando escolho o mês e usam só os meus lançamentos. |
| HU07 | definir um limite mensal para cada categoria | controlar o quanto gasto em cada área | RF06 | Só pode haver uma meta por categoria e mês. A tela mostra o percentual usado. |
| HU08 | receber um aviso quando uma meta chegar a 80% ou for ultrapassada | agir antes do fim do mês | RF06 | O aviso aparece a partir de 80% e muda de cor ao passar de 100%. |
| HU09 | pedir um gráfico ao assistente com as minhas palavras | ver uma análise sem montar filtros | RF04 | O assistente mostra o gráfico, o total e um resumo. Os números são iguais aos da consulta no banco. |
| HU10 | ser avisado quando o assistente não puder atender o meu pedido | saber o que posso pedir | RF05 | Um pedido fora do que o sistema mostra (por exemplo, investimentos) gera um aviso com sugestões. |
| HU11 | criar, renomear e remover categorias | organizar os gastos do meu jeito | RF10 | Nomes repetidos são recusados. Categoria em uso não pode ser removida. |
| HU12 | cadastrar salário, aluguel e outras contas que se repetem todo mês | não precisar digitar tudo de novo todo mês | RF11 | O botão Lançar do mês cria só o que ainda não foi lançado, e o valor pode ser ajustado depois. |
| HU13 | alterar o meu nome, e-mail e senha | manter a minha conta atualizada | RF09 | A nova senha também precisa de 8 caracteres e é guardada como hash. |

## 2.5. Riscos

| Risco | Probabilidade | Impacto | Como lidar |
|---|---|---|---|
| Escopo grande para o prazo, com a volta às aulas em 10/02 | Alta | Alto | Itens marcados como Importante e Desejável podem sair ou passar para a Sprint 4. O assistente de IA, que é o diferencial, fica como Essencial. |
| Aprender Flask, JavaScript com fetch e Chart.js ao mesmo tempo | Média | Médio | Estudar o básico de Python e Flask ainda na Sprint 0 e começar pelas telas mais simples. |
| Limite gratuito ou custo da API de IA | Média | Médio | Escolher a API na Sprint 3 depois de conferir limite e preço, limitar o tamanho dos pedidos e guardar os pedidos no banco. |
| A IA interpretar mal a pergunta | Alta | Médio | O sistema valida categoria, período e tipo de gráfico contra listas permitidas e avisa quando não puder atender. |
| Dados de um usuário aparecerem para outro | Baixa | Alto | Toda consulta filtra pelo usuário logado, o banco usa chaves compostas por usuário e há testes específicos. |
| Chaves de API ou senhas irem para o GitHub | Média | Alto | Usar arquivo .env fora do repositório, manter o .env.example sem segredos e conferir antes de cada commit. |
| Perder trabalho por falha no computador | Baixa | Médio | Commits pequenos e frequentes e push no fim de cada dia de trabalho. |

## 2.6. Plano de testes

Os testes verificam as regras de negócio e os requisitos não funcionais. Cada teste é feito na sprint em que a funcionalidade fica pronta, e os resultados serão registrados na Sprint 4.

| Código | O que é verificado | Requisito | Sprint |
|---|---|---|---|
| T01 | Criar conta com e-mail já usado (maiúsculas e minúsculas contam igual) | RF08, RN05 | 1 |
| T02 | Criar conta com senha de 7 caracteres | RF08, RN06 | 1 |
| T03 | Conferir no banco que a senha está como hash e não em texto | RNF03 | 1 |
| T04 | Login com senha errada mostra aviso e não abre sessão | RF08 | 1 |
| T05 | Lançamento com valor zero ou sem data é recusado | RF01, RN01 | 1 |
| T06 | Despesa sem categoria ou sem classificação é recusada | RF02, RN02 | 1 |
| T07 | Categoria com nome repetido é recusada e categoria em uso não pode ser removida | RF10, RN07 | 1 |
| T08 | Compra de R$ 100,00 em 3 parcelas gera parcelas de 33,33, 33,33 e 33,34 | RF07, RN04 | 2 |
| T09 | Segunda meta para a mesma categoria e mês é recusada | RF06, RN03 | 2 |
| T10 | O aviso aparece com 80% do limite e muda ao passar de 100% | RF06 | 2 |
| T11 | Lançar do mês duas vezes não duplica os lançamentos recorrentes | RF11, RN09 | 2 |
| T12 | O usuário A não vê nem altera lançamentos, categorias e metas do usuário B | RNF04, RN08 | 2 |
| T13 | Os totais do gráfico fixo conferem com a soma dos lançamentos no banco | RF03, RNF02 | 2 |
| T14 | Pedido válido ao assistente gera gráfico e totais iguais aos da consulta no banco | RF04, RNF02 | 3 |
| T15 | O resumo do assistente só cita números que estão nos totais calculados | RF04, RNF02 | 3 |
| T16 | Pedido fora do escopo (por exemplo, investimentos) gera aviso | RF05 | 3 |
| T17 | O assistente não usa dados de outro usuário | RNF04 | 3 |
| T18 | Conferir que .env e chaves não estão no repositório | RNF01 | 4 |
