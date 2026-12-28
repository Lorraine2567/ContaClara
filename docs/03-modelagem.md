# 3. Modelagem da Solução

Pré-requisitos: [Contexto](01-contexto.md) e [Planejamento](02-planejamento.md)

## 3.1. Situação atual (AS-IS)

O controle é feito em anotações, planilhas, extratos e faturas separadas.

- **Lançamentos:** os gastos são anotados aos poucos, e alguns são esquecidos.
- **Parcelas:** é preciso olhar as faturas para saber o que ainda falta pagar.
- **Limites:** o excesso costuma ser percebido só no fim do mês.
- **Análise:** as somas e os gráficos são feitos à mão ou em planilha.
- **Contas fixas:** salário, aluguel e assinaturas precisam ser anotados de novo todo mês.

## 3.2. Requisitos

### Requisitos funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RF01 | Gerenciar receitas e despesas | O sistema deve permitir cadastrar, editar e excluir receitas e despesas. |
| RF02 | Classificar despesas | O sistema deve permitir classificar cada despesa como fixa ou variável, com categoria e data. |
| RF03 | Exibir gráficos fixos | O sistema deve mostrar gráficos de gastos por categoria e por mês. |
| RF04 | Gerar dashboards pelo assistente | O sistema deve montar dashboards, com indicadores (KPIs), gráficos, tabela e um resumo em texto, a partir de um modelo e filtros escolhidos pelo usuário ou de um pedido escrito no assistente. |
| RF05 | Avisar pedido não atendido | O sistema deve avisar quando o pedido feito no assistente não puder ser atendido e sugerir o modelo de dashboard mais próximo. |
| RF06 | Controlar metas de gasto | O sistema deve permitir definir um limite mensal por categoria, mostrar o percentual usado e avisar quando chegar a 80% ou passar do limite. |
| RF07 | Cadastrar compras parceladas | O sistema deve permitir cadastrar compras parceladas e lançar cada parcela no mês correspondente. |
| RF08 | Criar conta e acessar o sistema | O sistema deve permitir que a pessoa crie uma conta com nome, e-mail e senha, entre com e-mail e senha e saia da conta. |
| RF09 | Gerenciar perfil | O sistema deve permitir alterar o nome, o e-mail e a senha da conta. |
| RF10 | Gerenciar categorias | O sistema deve permitir adicionar, renomear e remover categorias, e criar categorias padrão quando a conta é criada. |
| RF11 | Cadastrar lançamentos recorrentes | O sistema deve permitir cadastrar receitas e despesas fixas que se repetem todo mês, como salário e aluguel, e lançar no mês os que ainda não foram lançados. |
| RF12 | Salvar dashboards | O sistema deve permitir salvar um dashboard (modelo e filtros) com um nome, reabri-lo depois com os dados atualizados e excluí-lo. |

### Requisitos não funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RNF01 | Segurança das informações | Chaves de API, senhas e dados financeiros reais não devem ser publicados no GitHub. |
| RNF02 | Confiabilidade dos valores | Todos os números dos dashboards (KPIs, gráficos e tabelas) devem ser calculados no banco de dados; a IA nunca cria valores nem gera código ou páginas. |
| RNF03 | Proteção da senha | As senhas devem ser guardadas somente como hash, nunca em texto. |
| RNF04 | Privacidade dos dados | Cada usuário deve acessar somente os próprios dados, inclusive nas respostas do assistente. A IA externa recebe apenas o pedido, os nomes das categorias e os totais já calculados, nunca a lista de lançamentos. |
| RNF05 | Plataforma | O sistema deve funcionar em computador, nos navegadores Chrome e Edge. |
| RNF06 | Disponibilidade dos dashboards | Os dashboards montados por modelo e filtros devem funcionar mesmo quando a API de IA estiver indisponível; nesse caso, o resumo em texto não é exibido. |

### Regras de negócio

| Código | Regra |
|---|---|
| RN01 | Toda receita ou despesa deve ter valor maior que zero e data. |
| RN02 | Toda despesa deve ter uma categoria e ser fixa ou variável. |
| RN03 | Cada categoria pode ter somente uma meta por mês. |
| RN04 | A soma das parcelas deve ser igual ao valor total da compra. |
| RN05 | Cada e-mail pode ter somente uma conta. |
| RN06 | A senha deve ter pelo menos 8 caracteres. |
| RN07 | Cada usuário não pode ter duas categorias com o mesmo nome, e uma categoria que está em uso (lançamentos, metas, compras ou recorrências) não pode ser removida. |
| RN08 | Cada usuário só vê e altera os próprios dados. |
| RN09 | Um lançamento recorrente não pode ser lançado duas vezes no mesmo mês. |
| RN10 | O dia de um lançamento recorrente vai de 1 a 28, para valer em todos os meses. |
| RN11 | O assistente só monta dashboards com os modelos e filtros do catálogo, e o período de um dashboard pode ter no máximo 24 meses. |
| RN12 | Cada usuário não pode ter dois dashboards salvos com o mesmo nome. |

### Fora do escopo da primeira versão

- Aplicativo para celular e telas adaptadas a telas pequenas.
- Importação de extrato.
- Conexão com bancos.
- Metas de economia, como juntar dinheiro para uma viagem.
- Recuperação de senha por e-mail e login com redes sociais.
- Compartilhar uma conta entre várias pessoas.
- Publicação online (hospedagem); o sistema roda no computador de quem usa.
- Moedas diferentes do real.

## 3.3. Arquitetura de processos

A arquitetura de processos organiza o ContaClara em níveis, do mais geral ao mais detalhado.

1. **Macroprocesso:** gestão das finanças pessoais.
2. **Processos:**
   - **Primários:** registro de receitas e despesas (Processo 3), acompanhamento dos gastos (Processo 7) e montagem de dashboards com o assistente (Processos 8 e 9).
   - **De suporte:** criação de conta e acesso (Processos 1 e 2), cadastro de categorias (Processo 4) e lançamentos recorrentes (Processo 5).
   - **Gerenciais:** definição de metas (Processo 6) e análise dos resultados, feita nos gráficos e nos dashboards do assistente.
3. **Subprocesso:** acompanhamento mensal dos gastos.
4. **Atividade:** registrar uma compra parcelada.
5. **Tarefas:** informar o valor total; informar o número de parcelas; escolher a categoria; informar a data; conferir as parcelas; salvar.

Em resumo, a entrada são os dados financeiros do usuário (receitas, despesas, compras parceladas, recorrentes, metas e pedidos ao assistente), o processamento é a organização e a análise no aplicativo, e a saída são os gráficos, os totais, os avisos de meta e os dashboards do assistente.

## 3.4. Processos propostos (TO-BE)

Os fluxos usam a notação BPMN, com uma raia para cada participante. Tarefas com ícone de pessoa são feitas pelo usuário, e as com engrenagem são feitas pelo sistema.

### Processo 1: Criar conta

![Fluxo do processo 1](diagramas/processo1.png)

**Descrição:** A pessoa preenche o cadastro. O sistema confere os dados e o e-mail e, se estiver tudo certo, cria a conta com a senha protegida e as categorias padrão, e abre o Painel. Se algum dado for inválido, a pessoa corrige e tenta de novo.

- **Limites:** a conta é de uma pessoa só, e não há recuperação de senha por e-mail nesta versão.

**Oportunidades de melhoria:**

- Cada pessoa passa a ter os próprios dados, protegidos por senha.
- As categorias padrão deixam o sistema pronto para o primeiro uso.

**Preencher cadastro**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| nome | Caixa de texto | obrigatório, máximo de 100 caracteres |  |
| e-mail | Caixa de texto | obrigatório, formato de e-mail, único no sistema |  |
| senha | Senha | obrigatório, mínimo de 8 caracteres |  |
| confirmar senha | Senha | obrigatório, igual à senha |  |

| Comandos | Destino | Tipo |
|---|---|---|
| criar conta | Validar dados e e-mail | default |
| já tenho conta | Início do Processo 2 | cancel |

### Processo 2: Entrar no sistema

![Fluxo do processo 2](diagramas/processo2.png)

**Descrição:** A pessoa informa e-mail e senha. O sistema confere os dados, abre a sessão e mostra o Painel. Se o e-mail ou a senha estiverem incorretos, o sistema avisa e a pessoa tenta novamente. O botão Sair encerra a sessão.

- **Limites:** o sistema não diz se o erro foi no e-mail ou na senha, para não revelar quais e-mails têm conta.

**Oportunidades de melhoria:**

- O acesso protege os dados financeiros.
- A sessão deixa a pessoa entrar uma vez e navegar por todas as telas.

**Informar e-mail e senha**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| e-mail | Caixa de texto | obrigatório |  |
| senha | Senha | obrigatório |  |

| Comandos | Destino | Tipo |
|---|---|---|
| entrar | Conferir e-mail e senha | default |
| criar conta | Início do Processo 1 | cancel |

### Processo 3: Registrar receitas e despesas

![Fluxo do processo 3](diagramas/processo3.png)

**Descrição:** O usuário informa uma receita ou despesa. O sistema confere os dados e, se for compra parcelada, lança cada parcela no mês correspondente. Depois salva, ligado ao usuário que está logado, e atualiza os totais.

- **Limites:** o lançamento é manual, sem importação de extrato.

**Oportunidades de melhoria:**

- As informações ficam em um só lugar.
- As parcelas futuras aparecem sem cálculo manual.

**Preencher lançamento**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| tipo | Seleção única | obrigatório: Receita ou Despesa | Despesa |
| descrição | Caixa de texto | obrigatório, máximo de 100 caracteres |  |
| valor | Número decimal | obrigatório, maior que zero |  |
| data | Data | obrigatório | data atual |
| categoria | Seleção única | obrigatório para despesa |  |
| classificação | Seleção única | obrigatório para despesa: Fixa ou Variável | Variável |
| parcelas | Número inteiro | apenas despesa, mínimo 1; o valor é o total da compra | 1 |

| Comandos | Destino | Tipo |
|---|---|---|
| salvar | Validar dados | default |
| cancelar | Fim do Processo 3 | cancel |

### Processo 4: Gerenciar categorias

![Fluxo do processo 4](diagramas/processo4.png)

**Descrição:** O usuário adiciona, renomeia ou remove uma categoria. O sistema confere se o nome já existe e se a categoria está em uso. Se puder salvar, grava a alteração. Caso contrário, avisa o motivo.

- **Limites:** as categorias são só do próprio usuário, e uma categoria em uso não pode ser removida.

**Oportunidades de melhoria:**

- Cada pessoa organiza os gastos do seu jeito.
- O sistema evita categorias repetidas e lançamentos sem categoria.

**Adicionar, renomear ou remover**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| ação | Seleção única | obrigatório: Adicionar, Renomear ou Remover | Adicionar |
| nome | Caixa de texto | obrigatório ao adicionar e renomear, máximo de 50 caracteres, sem repetir |  |
| categoria | Seleção única | obrigatório ao renomear e remover |  |

| Comandos | Destino | Tipo |
|---|---|---|
| salvar | Validar nome e uso | default |
| cancelar | Fim do Processo 4 | cancel |

### Processo 5: Gerenciar lançamentos recorrentes

![Fluxo do processo 5](diagramas/processo5.png)

**Descrição:** O usuário cadastra uma receita ou despesa fixa que se repete todo mês, como salário ou aluguel. Quando quiser, pede para lançar o mês. O sistema busca os recorrentes ativos que ainda não foram lançados, cria os lançamentos, atualiza os totais e mostra o resultado. Depois o valor de cada lançamento pode ser ajustado em Lançamentos.

- **Limites:** o sistema só lança quando o usuário pede; não há lançamento automático.

**Oportunidades de melhoria:**

- Salário e contas fixas não precisam ser digitados todo mês.
- O sistema não lança duas vezes o mesmo recorrente no mesmo mês.

**Cadastrar lançamento recorrente**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| tipo | Seleção única | obrigatório: Receita ou Despesa | Despesa |
| descrição | Caixa de texto | obrigatório, máximo de 100 caracteres |  |
| valor | Número decimal | obrigatório, maior que zero |  |
| dia do mês | Número inteiro | obrigatório, de 1 a 28 |  |
| categoria | Seleção única | obrigatório para despesa |  |
| classificação | Seleção única | obrigatório para despesa | Fixa |
| ativo | Seleção única | Sim ou Não | Sim |

| Comandos | Destino | Tipo |
|---|---|---|
| salvar | Validar e salvar o modelo | default |
| cancelar | Fim do Processo 5 | cancel |

**Pedir para lançar o mês**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| mês | Mês e ano | obrigatório | mês atual |

| Comandos | Destino | Tipo |
|---|---|---|
| lançar do mês | Buscar modelos ainda não lançados | default |

### Processo 6: Definir meta de gasto

![Fluxo do processo 6](diagramas/processo6.png)

**Descrição:** O usuário define um limite mensal para uma categoria. Se já houver meta para a categoria no mês, o sistema mostra a meta para edição.

- **Limites:** metas de economia ficam fora desta versão.

**Oportunidades de melhoria:**

- O usuário passa a ter um limite claro por categoria.
- O sistema impede metas duplicadas no mês.

**Definir meta**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| categoria | Seleção única | obrigatório |  |
| mês | Mês e ano | obrigatório | mês atual |
| limite | Número decimal | obrigatório, maior que zero |  |

| Comandos | Destino | Tipo |
|---|---|---|
| salvar | Salvar meta | default |
| cancelar | Fim do Processo 6 | cancel |

### Processo 7: Acompanhar gastos

![Fluxo do processo 7](diagramas/processo7.png)

**Descrição:** O usuário escolhe o mês e o sistema mostra os gráficos por categoria e por mês, além do percentual usado de cada meta. Há aviso quando o gasto chega a 80% ou passa do limite.

- **Limites:** os avisos aparecem apenas dentro do aplicativo.

**Oportunidades de melhoria:**

- Não é preciso somar valores à mão.
- O usuário percebe o excesso antes do fim do mês.

**Escolher o mês**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| mês | Mês e ano | obrigatório | mês atual |

| Comandos | Destino | Tipo |
|---|---|---|
| visualizar | Buscar dados e calcular totais | default |

### Processo 8: Montar um dashboard com o assistente

![Fluxo do processo 8](diagramas/processo8.png)

**Descrição:** O usuário escolhe um dos modelos de dashboard e os filtros (período, categorias, tipo e classificação), ou escreve o que quer ver. Se houver texto, a IA o converte em modelo e filtros, que aparecem como opções editáveis. O sistema valida o pedido, calcula os indicadores e os gráficos no banco de dados com os dados do usuário logado e, em seguida, a IA escreve um resumo usando apenas esses números. O sistema mostra o dashboard completo. Se o pedido não puder ser atendido, o sistema avisa e sugere o modelo mais próximo.

- **Limites:** a IA não cria valores, não gera código nem páginas, não altera os dados e não acessa o banco; ela só converte o texto em modelo e filtros e escreve o resumo, recebendo apenas o pedido, os nomes das categorias e os totais já calculados. Sem a IA, o caminho por modelo e filtros continua funcionando, sem o resumo.

**Oportunidades de melhoria:**

- O usuário monta o dashboard escolhendo opções ou com as próprias palavras.
- Todos os números vêm do banco de dados.
- O resumo usa apenas números calculados pelo sistema.

**Escolher modelo e filtros ou escrever o pedido**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| pedido em texto | Caixa de texto | opcional, máximo de 300 caracteres |  |
| modelo | Seleção única | obrigatório se não houver texto: Visão geral do mês, Evolução mensal, Foco em categoria, Metas do mês ou Compromissos futuros |  |
| período | Seleção única | mês ou últimos N meses, máximo de 24 meses | mês atual |
| categorias | Seleção múltipla | opcional; obrigatória no modelo Foco em categoria | todas |
| tipo | Seleção única | Despesa, Receita ou Ambos | Despesa |
| classificação | Seleção única | Fixa, Variável ou Todas | Todas |

| Comandos | Destino | Tipo |
|---|---|---|
| gerar dashboard | Pedido em texto? | default |
| limpar | Escolher modelo e filtros ou escrever o pedido | cancel |

### Processo 9: Salvar e abrir dashboards

![Fluxo do processo 9](diagramas/processo9.png)

**Descrição:** Depois de montar um dashboard, o usuário pede para salvá-lo e informa um nome. O sistema confere se o nome é válido e único e guarda o modelo e os filtros, não os números. Quando o usuário abre um dashboard salvo, o sistema recalcula tudo com os dados atuais.

- **Limites:** o dashboard salvo guarda somente o modelo e os filtros; o resumo é gerado de novo a cada abertura.

**Oportunidades de melhoria:**

- O usuário volta aos dashboards favoritos com um clique.
- O dashboard sempre mostra os dados mais recentes.

**Informar o nome**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| nome | Caixa de texto | obrigatório, máximo de 80 caracteres, sem repetir entre os dashboards do usuário |  |

| Comandos | Destino | Tipo |
|---|---|---|
| salvar | Nome válido e único? | default |
| cancelar | Fim do Processo 9 | cancel |

**Abrir dashboard salvo**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| dashboard | Seleção única | obrigatório |  |

| Comandos | Destino | Tipo |
|---|---|---|
| abrir | Recalcular com os dados atuais | default |
| excluir | Fim do Processo 9 | cancel |
