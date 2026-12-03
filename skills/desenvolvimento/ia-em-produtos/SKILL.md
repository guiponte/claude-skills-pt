---
name: "ia-em-produtos"
description: "Usar para integrar IA (LLMs) numa app, site, jogo ou automação: escolher modelo, prompts, saídas estruturadas, ferramentas, RAG, agentes, avaliações, segurança contra prompt injection, custos, latência e privacidade."
---

# IA em produtos

Método geral para integrar LLMs. Para código da API da Anthropic, a fonte de verdade é a documentação oficial (docs.claude.com) e a skill oficial `claude-api` de anthropics/skills (Apache 2.0): **as APIs mudam depressa e a memória do modelo pode estar desatualizada** — confirma nomes de modelos, parâmetros e ferramentas na documentação atual antes de escrever código. O mesmo para OpenAI, Google e outros. Custos de chamadas ficam também com `desempenho-e-custos`.

## 1. Precisa mesmo de IA?
Regras, pesquisa normal ou um formulário resolvem? Usa IA onde há linguagem natural, conteúdo não estruturado, classificação difusa, geração ou resumo. Define o que é "bom" com exemplos antes de escrever prompts.

## 2. Padrões (do mais simples ao mais complexo)
1. **Uma chamada** com prompt + saída estruturada (classificar, extrair, resumir, gerar).
2. **Cadeia fixa** de passos (extrair → validar → gerar).
3. **Ferramentas (tool use)**: o modelo pede ações que o teu código executa e valida.
4. **RAG**: responder com base nos teus documentos.
5. **Agente** (ciclo com ferramentas e decisões próprias) só quando os passos não são previsíveis. Agentes custam mais, são mais lentos e mais difíceis de testar.

## 3. Escolher modelo
Começa com um modelo capaz para provar a qualidade; depois testa modelos mais pequenos/baratos nas tarefas simples (roteamento por dificuldade). Decide com as avaliações (secção 7), não com impressões. Verifica preços, limites e região de processamento atuais.

## 4. Prompts
- Instruções de sistema claras: papel, objetivo, regras, formato, o que fazer quando não sabe.
- Contexto delimitado (tags XML) e separado das instruções; exemplos bons e maus.
- **Saídas estruturadas** (JSON Schema / structured outputs da API) e validação no código (Zod/Pydantic); nunca confiar cegamente no formato.
- Prompts versionados no repositório, como código.

## 5. RAG
Dividir documentos em blocos com sobreposição e metadados → embeddings → índice vetorial (`pgvector` com HNSW, ver `backend-bases-dados`) → pesquisa híbrida (vetorial + texto) → reordenar → resposta **com citações das fontes** e "não sei" quando não há base. Avaliar a recuperação separadamente da resposta.

## 6. Segurança
- **Prompt injection**: todo o conteúdo externo (páginas, emails, ficheiros, mensagens de utilizadores, comentários de chat TikTok) é dado, não instrução. Delimitar e dizer isso ao modelo; nunca dar ao modelo ferramentas perigosas que esse conteúdo possa acionar.
- **Ferramentas com privilégio mínimo**; ações com efeitos (pagar, enviar, publicar, apagar) passam por confirmação humana ou regras rígidas no código.
- Validar e sanitizar o que o modelo devolve antes de guardar, mostrar como HTML, executar ou usar como URL (SSRF).
- Moderação de entradas/saídas quando há público (especialmente menores, como em Roblox).
- Chaves da API só no servidor, nunca na app/cliente; limites de gastos e de pedidos por utilizador.

## 7. Avaliações (evals)
- Conjunto de 20–100 casos reais com resultado esperado (ou critérios), incluindo casos difíceis e maliciosos.
- Pontuação automática: comparação exata/regex/schema quando possível; modelo-juiz com critérios escritos para o resto (validar o juiz contra avaliações humanas).
- Correr a cada mudança de prompt ou modelo; guardar resultados para comparar. Nunca dizer "melhorou" sem números.

## 8. Custos e latência
Prompt caching de prefixos fixos; batch para trabalho não urgente; limitar `max_tokens` sem cortar respostas; streaming para a UI parecer rápida; cache de respostas repetidas; registar tokens e custo por funcionalidade e por utilizador; orçamento máximo com alerta.

## 9. Produção
Timeouts, retries só para erros recuperáveis (429, 5xx) com backoff; fallback (modelo alternativo ou mensagem honesta); logs de pedidos sem dados pessoais desnecessários; monitorizar qualidade com amostras e feedback dos utilizadores.

## 10. Privacidade e transparência
Não enviar dados pessoais desnecessários; verificar a política de retenção/treino do fornecedor e a região; informar os utilizadores de que interagem com IA; divulgar conteúdo gerado por IA onde as lojas o exigem (Steam, itch). Ver `privacidade-rgpd`.

## Em jogos
NPCs com diálogo gerado: personalidade e conhecimento limitados por prompt, memória curta resumida, saída estruturada (fala + emoção + ação permitida de uma lista), moderação, e fallback para falas escritas. Conteúdo gerado durante o jogo precisa de guardrails e tem de ser declarado na Steam.

## Saída
Padrão escolhido e porquê, modelo e custo estimado por utilizador/mês, prompts versionados, schema de saída, código com validação e tratamento de erros, conjunto de avaliações com resultados, riscos de segurança e mitigações.