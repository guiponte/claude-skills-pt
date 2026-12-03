---
name: "automacao-workflows"
description: "Usar para automatizar processos com n8n (ou Make/Zapier), APIs e webhooks: desenhar workflows, receber e enviar webhooks com segurança, tratar erros e retries, credenciais, testes e publicação controlada."
---

# Automação de workflows (n8n, APIs, webhooks)

Adaptado de n8n-io/skills (using-n8n-skills, workflow-lifecycle, error-handling, credentials-and-security e outras; Apache 2.0, n8n GmbH), condensado e traduzido. **O n8n muda depressa: confia na documentação atual e nas ferramentas do próprio n8n mais do que na memória do modelo.**

**O que é possível aqui:** com o servidor MCP do n8n ligado à conversa, criar, validar e testar workflows na instância do utilizador (e, se as skills oficiais `n8n-io/skills` estiverem disponíveis, segui-las). Sem ligação, gerar o workflow em JSON para importar no n8n e o utilizador faz a importação, as credenciais e o teste.

## 1. Planear
- Objetivo, gatilho (webhook, agendamento, evento de app, formulário, chat), entradas, saídas, volume e frequência, o que acontece quando falha, quem vê o resultado.
- Já existe um workflow ou sub-workflow que faz parte disto? Reutilizar.
- n8n vs. código: n8n para integrar serviços e fluxos de negócio; código (`backend-bases-dados`) quando há lógica complexa, desempenho crítico ou testes extensos.

## 2. Construir (n8n)
- **Expressões primeiro**, Edit Fields a seguir, nó Code só como último recurso (agregações de várias fontes, bibliotecas, estado). JavaScript por omissão.
- O n8n processa itens um a um por omissão: muitas vezes não é preciso Loop Over Items.
- Ramos que parecem paralelos correm **em sequência**; para concorrência real, sub-workflows sem esperar.
- Partes reutilizáveis → sub-workflows sem estado; só para arrumar o canvas, usar grupos de nós.
- Merge com 3+ entradas precisa de `numberOfInputs` explícito.
- Agentes de IA no n8n só quando a tarefa precisa de decisões; classificar/extrair é uma chamada simples (ver `ia-em-produtos`).
- Nomes de nós descritivos e descrição do workflow (o quê e porquê).

## 3. Credenciais e segredos
- **Segredos só no sistema de credenciais** do n8n (ou no gestor de segredos da plataforma), nunca em campos de texto, nós Set ou código.
- Criar credenciais é tarefa do utilizador na interface; o agente indica o **tipo** de credencial e liga-a ao nó. Preferir nós nativos com a credencial própria; senão HTTP Request com Header/Bearer/OAuth2/Custom Auth.
- Se um segredo for colado na conversa: não o usar em texto e recomendar rodá-lo (já foi exposto).
- Acesso a credenciais e a contas de terceiros exige aprovação humana.

## 4. Erros e fiabilidade
- Nós com rede (HTTP, BD, email, Slack, IA) com **retry** em falhas transitórias.
- Workflows tipo API (Webhook + Respond to Webhook): cada nó que pode falhar tem a saída de erro ligada (`continueErrorOutput`) e **todos os caminhos terminam num Respond to Webhook**; 4xx para culpa de quem chama, 5xx para nossa; corpo de erro `{ "error": "...", "message": "..." }`.
- Workflows sem ninguém a ver (agendados, filas): workflow de erro global que alerta (email/Telegram) com contexto.
- Validar a entrada logo no início (schema) e responder 400 com detalhes.
- Idempotência: deduplicar por ID do evento para que reenvios não dupliquem ações.

## 5. Webhooks (em qualquer plataforma ou código)
**Receber**: HTTPS; verificar a **assinatura HMAC** do remetente (Stripe, GitHub, Shopify…) com comparação em tempo constante e tolerância de tempo contra replays; responder 2xx depressa e processar em fila; guardar o ID do evento para deduplicar; aceitar só os tipos de evento esperados.
**Enviar**: assinar o corpo, incluir ID e timestamp, retries com backoff exponencial e limite, registo de entregas, possibilidade de reenviar.
**APIs de terceiros**: respeitar limites de pedidos (429 → esperar `Retry-After`), paginação, timeouts, e nunca guardar respostas com dados pessoais sem necessidade (`privacidade-rgpd`).

## 6. Validar, testar e publicar
1. Validar a estrutura e **verificar as ligações** entre nós (a validação não apanha ligações perdidas nem índices de Merge errados).
2. O utilizador confirma as credenciais de cada nó.
3. Testar com dados fixados (pinned) representativos, incluindo casos de erro. Perguntar antes de testar se há nós com efeitos reais (enviar emails, escrever em produção, pagar).
4. **Ativar/publicar só com aprovação explícita do utilizador**, porque passa a agir no mundo real (mensagens, dados, dinheiro).
5. Entrega: como se dispara, o que devolve, o que vigiar, limites conhecidos.

## Custos
n8n Cloud cobra por execuções; self-hosted tem custo de servidor (`deploy-infraestrutura`). APIs pagas e chamadas de IA contam: estimar por mês e pôr limites. Subir de plano = aprovação.

## Saída
Diagrama do fluxo, workflow (criado na instância ou JSON para importar), lista de credenciais a criar (tipos), casos testados, plano de erros, custo estimado, e o pedido de aprovação para ativar.