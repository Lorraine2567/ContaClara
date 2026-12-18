# Modelagem da Solução

## 1. Situação atual (AS-IS)

O controle é feito em anotações, planilhas, extratos e faturas separadas.

- **Lançamentos:** os gastos são anotados aos poucos, e alguns são esquecidos.
- **Parcelas:** é preciso olhar as faturas para saber o que ainda falta pagar.
- **Limites:** o excesso costuma ser percebido só no fim do mês.
- **Análise:** as somas e os gráficos são feitos à mão ou em planilha.

## 2. Requisitos

### Requisitos funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RF01 | Gerenciar receitas e despesas | O sistema deve permitir cadastrar, editar e excluir receitas e despesas. |
| RF02 | Classificar despesas | O sistema deve permitir classificar cada despesa como fixa ou variável, com categoria e data. |
| RF03 | Exibir gráficos fixos | O sistema deve mostrar gráficos de gastos por categoria e por mês. |
| RF04 | Gerar gráficos pelo assistente | O sistema deve gerar gráficos, com os totais e um resumo em texto, a partir de perguntas escritas pelo usuário no assistente. |
| RF05 | Avisar pedido não atendido | O sistema deve avisar quando o pedido feito no assistente não puder ser atendido. |
| RF06 | Controlar metas de gasto | O sistema deve permitir definir um limite mensal por categoria, mostrar o percentual usado e avisar quando chegar a 80% ou passar do limite. |
| RF07 | Cadastrar compras parceladas | O sistema deve permitir cadastrar compras parceladas e lançar cada parcela no mês correspondente. |

### Requisitos não funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RNF01 | Segurança das informações | Chaves de API, senhas e dados financeiros reais não devem ser publicados no GitHub. |
| RNF02 | Confiabilidade dos valores | Os valores dos gráficos devem vir do banco de dados e nunca ser criados pela IA. |

### Regras de negócio

| Código | Regra |
|---|---|
| RN01 | Toda receita ou despesa deve ter valor maior que zero e data. |
| RN02 | Toda despesa deve ter uma categoria e ser fixa ou variável. |
| RN03 | Cada categoria pode ter somente uma meta por mês. |
| RN04 | A soma das parcelas deve ser igual ao valor total da compra. |

### Fora do escopo da primeira versão

- Login e múltiplos usuários.
- Aplicativo para celular.
- Importação de extrato.
- Conexão com bancos.
- Metas de economia, como juntar dinheiro para uma viagem.

## 3. Processos propostos (TO-BE)

Os fluxos usam a notação BPMN, com uma raia para cada participante. Tarefas com ícone de pessoa são feitas pelo usuário, e as com engrenagem são feitas pelo sistema.

### Processo 1: Registrar receitas e despesas

![Fluxo do processo 1](diagramas/processo1.png)

**Descrição:** O usuário informa uma receita ou despesa. O sistema confere os dados e, se for compra parcelada, lança cada parcela no mês correspondente. Depois salva e atualiza os totais.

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
| parcelas | Número inteiro | apenas despesa, mínimo 1; valor é o total da compra | 1 |

| Comandos | Destino | Tipo |
|---|---|---|
| salvar | Validar dados | default |
| cancelar | Fim do Processo 1 | cancel |

### Processo 2: Definir meta de gasto

![Fluxo do processo 2](diagramas/processo2.png)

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
| cancelar | Fim do Processo 2 | cancel |

### Processo 3: Acompanhar gastos

![Fluxo do processo 3](diagramas/processo3.png)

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

### Processo 4: Perguntar ao assistente

![Fluxo do processo 4](diagramas/processo4.png)

**Descrição:** O usuário escreve o que quer ver. A IA identifica categoria, período e tipo de gráfico. O sistema valida o pedido, busca os valores no banco, gera o gráfico e calcula os totais. Em seguida, a IA escreve um resumo usando apenas esses números, e o sistema mostra o gráfico com o resumo. Se o pedido não for válido, o sistema avisa que não pode atender.

- **Limites:** a IA não cria valores nem altera os dados.

**Oportunidades de melhoria:**

- O usuário pede a informação com as próprias palavras.
- Os valores vêm sempre do banco de dados.
- O resumo usa apenas números calculados pelo sistema.

**Escrever pergunta**

| Campo | Tipo | Restrições | Valor default |
|---|---|---|---|
| pergunta | Caixa de texto | obrigatório, máximo de 300 caracteres |  |

| Comandos | Destino | Tipo |
|---|---|---|
| enviar | Interpretar a pergunta | default |
| limpar | Escrever pergunta | cancel |
