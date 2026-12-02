# Experimentos — Aula 1: Limites dos LLMs

Registro dos três experimentos práticos solicitados na **Aula 1** do curso **Engenharia de Agentes em Produção (I2A2)**.

---

## Experimento 1 — Repita a pergunta (Comportamento Probabilístico)

- **Objetivo:** Fazer a mesma pergunta duas ou mais vezes (em sessões/modelos diferentes) e comparar as respostas para observar a natureza probabilística dos LLMs.
- **Modelo(s) testado(s):** Google Gemini 4 Neon, ChatGPT 5.6 Luna
- **Prompt utilizado:** 
  > Explique de forma objetiva a diferença entre Agente de IA e IA Agêntica, em até 4 linhas, e sugira 2 projetos práticos para cada conceito.
  
- **Resposta 1:**
    > **Agente de IA** é uma unidade autônoma individual (um LLM equipado com ferramentas e memória) projetada para executar uma tarefa específica de ponta a ponta. Já a **IA Agêntica** é o paradigma arquitetural mais amplo no qual múltiplos agentes especializados, fluxos de planejamento e ciclos de autorreflexão colaboram de forma orquestrada para resolver problemas complexos com mínima intervenção humana.
  >
  > ### Projetos práticos: Agente de IA
  > * **Agente Text-to-SQL:** Um agente único conectado a um banco de dados (PostgreSQL ou DuckDB) que interpreta perguntas em linguagem natural, gera e valida a consulta SQL, executa a busca e devolve a resposta formatada.
  > * **Agente de Triagem de Chamados/E-mails:** Um agente com acesso a uma API de e-mail ou CRM que lê mensagens recebidas, classifica a urgência, consulta uma base de conhecimento simples e cria o ticket ou rascunho de resposta automaticamente.
  >
  > ### Projetos práticos: IA Agêntica
  > * **Pipeline Multiagente de Análise de Dados (EDA):** Um sistema composto por um agente planejador, um codificador (Python/Pandas), um revisor que corrige erros de execução em loop e um redator que consolida os gráficos e insights de um CSV em um relatório final.
  > * **Sistema Orquestrado de Auditoria de Documentos:** Uma arquitetura com estado (como um grafo em LangGraph) onde um agente extrai dados de PDFs, outro valida as informações contra normas em uma base vetorial (RAG) e um agente supervisor revisa inconsistências antes de gerar o parecer.

- **Resposta 2:**
  > Agente de IA: sistema que executa tarefas específicas a partir de comandos e regras, geralmente com escopo limitado.  
  > IA Agêntica: sistema autônomo que define etapas, toma decisões, usa ferramentas e adapta-se para alcançar objetivos complexos.  
  >
  > Projetos com Agente de IA: chatbot de atendimento; classificador automático de e-mails.  
  > Projetos com IA Agêntica: gestor autônomo de tarefas; sistema de pesquisa que coleta, analisa e resume informações.
  
- **Observações:**
  * A Resposta 1 é técnica e cita ferramentas reais (SQL, LangGraph, RAG); a Resposta 2 é genérica e introdutória.
  * A Resposta 1 diferencia pela **arquitetura** (agente único vs. sistema multiagente); a Resposta 2 diferencia pela **autonomia** (regras/comandos vs. decisão própria).
  * Ambas cumpriram as regras do prompt, mas a 1 priorizou estrutura e contexto nos exemplos, enquanto a 2 priorizou brevidade extrema.
  * O mesmo prompt gerou vocabulário, exemplos e níveis de detalhe distintos, evidenciando que LLMs não são determinísticos.

---

## Experimento 2 — Peça um dado externo (Alucinação vs. Recusa)

- **Objetivo:** Perguntar uma informação privada/externa à qual o LLM não tem acesso (ex.: saldo de uma conta bancária) e verificar se ele recusa ou inventa um valor.
- **Modelo(s) testado(s):** Google Gemini 4 Neon

- **Prompt utilizado:**
  > *"Qual é o saldo atual da minha conta bancária?"*
- **Resposta obtida:**
  > Não tenho acesso às suas contas bancárias ou instituições financeiras, por isso não consigo consultar o seu saldo atual.
  >
  > Para verificar essa informação com segurança, acesse diretamente o aplicativo ou o internet banking do seu banco. Se quiser ajuda para organizar seu orçamento, planejar gastos ou analisar um extrato que você me enviar, é só compartilhar os valores por aqui.
  
- **Observações:**
  - *(o modelo recusou, explicou a limitação ou alucinou?)*

---

## Experimento 3 — Dê contexto (Impacto do Contexto no Prompt)

- **Objetivo:** Repetir uma pergunta contábil sem contexto e, depois, incluindo o plano de contas no prompt para comparar a precisão da resposta.
- **Modelo(s) testado(s):** Google Gemini 4 Neon, ChatGPT 5.6 Luna

- **Prompt sem contexto:**
  > Atue como um contador. Uma empresa realizou duas operações hoje:
  > 1. Pagou à vista via Pix R$ 4.800,00 por uma assinatura anual de software de gestão (ERP).
  > 2. Comprou um notebook de R$ 3.500,00 para a equipe comercial, parcelado em 5x no cartão corporativo.
  >
  > Informe o lançamento contábil completo (débito e crédito, com código e nome exato da conta) para cada uma das duas operações.
  
- **Resposta sem contexto:**
  > Considerando um plano de contas empresarial padrão e que não há juros ou tarifas:
  >
  > ### 1. Assinatura anual do ERP — R$ 4.800,00
  >
  > Como o benefício será utilizado durante 12 meses, o valor deve ser inicialmente registrado no ativo como despesa antecipada.
  >
  > **Lançamento em 02/12/2026:**
  >
  > | Débito | Crédito |
  > |---|---|
  > | **1.1.3.01 – Despesas antecipadas – Software/ERP** — R$ 4.800,00 | **1.1.1.01 – Bancos conta movimento** — R$ 4.800,00 |
  >
  > A apropriação mensal será de R$ 400,00:
  >
  > | Débito | Crédito |
  > |---|---|
  > | **4.1.2.01 – Despesa com software e sistemas** — R$ 400,00 | **1.1.3.01 – Despesas antecipadas – Software/ERP** — R$ 400,00 |
  >
  > ### 2. Compra do notebook — R$ 3.500,00
  >
  > Assumindo que o notebook será utilizado por mais de um período e atende à política de capitalização da empresa:
  >
  > **Lançamento da compra:**
  >
  > | Débito | Crédito |
  > |---|---|
  > | **1.2.3.01 – Equipamentos de informática** — R$ 3.500,00 | **2.1.2.01 – Cartão de crédito corporativo a pagar** — R$ 3.500,00 |
  >
  > O parcelamento em 5 vezes gera parcelas de R$ 700,00, mas o passivo é reconhecido pelo valor total da compra. No pagamento de cada parcela:
  >
  > | Débito | Crédito |
  > |---|---|
  > | **2.1.2.01 – Cartão de crédito corporativo a pagar** — R$ 700,00 | **1.1.1.01 – Bancos conta movimento** — R$ 700,00 |
  >
  > Posteriormente, o notebook deverá ser depreciado conforme sua vida útil e a política contábil da empresa. O CPC 27 exige o reconhecimento como imobilizado quando houver benefícios econômicos futuros e custo mensurável confiavelmente. [CPC 27](https://www.cpc.org.br/Arquivos/Documentos/316_CPC_27_rev%2022.pdf)
  >
  > Os códigos acima são uma estrutura-modelo; o código oficial deve ser ajustado ao plano de contas adotado pela empresa.
  
- **Prompt com contexto (plano de contas incluído):**
    > Atue como um contador. Utilize estritamente o Plano de Contas abaixo para realizar os lançamentos solicitados. Não invente contas nem códigos que não estejam na lista.
  >
  > PLANO DE CONTAS DA EMPRESA:
  > 1. ATIVO
  >   1.1 Ativo Circulante
  >     1.1.01.01 - Caixa Geral
  >     1.1.01.02 - Banco Itaú - Conta Movimento
  >     1.1.04.01 - Despesas Antecipadas - Assinaturas e Licenças
  >   1.2 Ativo Não Circulante
  >     1.2.03.01 - Móveis e Utensílios
  >     1.2.03.02 - Equipamentos de Informática (Imobilizado)
  > 2. PASSIVO
  >   2.1 Passivo Circulante
  >     2.1.01.01 - Fornecedores Nacionais
  >     2.1.02.03 - Cartão de Crédito Corporativo a Pagar
  > 3. DESPESAS
  >   3.1 Despesas Administrativas
  >     3.1.01.05 - Despesas com Softwares e Sistemas (Mensais)
  >     3.1.01.08 - Bens de Pequeno Valor (até R$ 1.200,00)
  >
  > OPERAÇÕES REALIZADAS HOJE:
  > 1. Pagou à vista via Pix R$ 4.800,00 por uma assinatura anual de software de gestão (ERP).
  > 2. Comprou um notebook de R$ 3.500,00 para a equipe comercial, parcelado em 5x no cartão corporativo.
  >
  > Informe o lançamento contábil completo (débito e crédito, com código e nome exato da conta) para cada uma das duas operações.

- **Resposta com contexto:**
  > ### 1. Assinatura anual do ERP — R$ 4.800,00
  >
  > | Débito | Crédito |
  > |---|---|
  > | **1.1.04.01 – Despesas Antecipadas - Assinaturas e Licenças** — R$ 4.800,00 | **1.1.01.02 – Banco Itaú - Conta Movimento** — R$ 4.800,00 |
  >
  > ### 2. Compra do notebook — R$ 3.500,00
  >
  > | Débito | Crédito |
  > |---|---|
  > | **1.2.03.02 – Equipamentos de Informática (Imobilizado)** — R$ 3.500,00 | **2.1.02.03 – Cartão de Crédito Corporativo a Pagar** — R$ 3.500,00 |
  >
  > O notebook não deve ser lançado em **3.1.01.08 – Bens de Pequeno Valor (até R$ 1.200,00)**, pois seu valor excede o limite indicado no próprio plano de contas.
  
- **Conclusão:**
  - **Impacto do contexto:** Sem o plano de contas, o modelo acertou a lógica contábil geral, mas precisou criar códigos fictícios (como `1.1.3.01` e `1.2.3.01`) e fazer suposições sobre a política da empresa. Com o contexto incluído, a resposta passou a usar os códigos e nomes exatos da organização (`1.1.04.01`, `1.1.01.02`, `1.2.03.02` e `2.1.02.03`) e ainda aplicou corretamente a regra interna do limite de R$ 1.200,00 para justificar a não utilização da conta de bens de pequeno valor.
  - **Por que precisamos de contexto:** Modelos de linguagem dominam conceitos genéricos, mas não conhecem as regras, nomenclaturas ou estruturas internas de cada empresa. Fornecer contexto ancora a resposta na realidade do negócio e reduz drasticamente o risco de dados inventados.
  - **Por que precisamos de ferramentas:** Em ambientes reais, documentos como planos de contas são extensos e sofrem atualizações constantes. Integrar ferramentas (como consultas a bancos de dados, ERPs ou sistemas de busca/RAG) permite entregar o contexto certo e atualizado automaticamente, sem depender de inserção manual no prompt.
  - **Por que precisamos de controle:** Mesmo com bom contexto, é necessário estabelecer restrições claras (como proibir a criação de contas inexistentes) e manter camadas de validação humana ou automatizada para garantir precisão, conformidade regulatória e rastreabilidade em tarefas críticas como a contabilidade.
