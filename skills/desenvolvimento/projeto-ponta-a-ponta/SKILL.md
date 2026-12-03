---
name: "projeto-ponta-a-ponta"
description: "Usar para construir uma app, jogo, site ou funcionalidade de ponta a ponta: entender o pedido, desenhar, planear em tarefas, implementar com testes e verificar antes de entregar."
---

# Projeto de ponta a ponta

Adaptado de obra/superpowers (brainstorming, writing-plans, executing-plans, test-driven-development, verification-before-completion). Licença MIT, (c) 2025 Jesse Vincent. Funciona na app Claude e no Claude Code: sem worktrees, sem scripts locais, sem dependência de subagentes.

**Princípio:** pensar primeiro, depois executar o plano sem parar a meio, e só dizer "está feito" com provas.

## Fase 1 — Entender (antes de escrever código)

Primeiro decide: o pedido já diz tudo o que importa?
- **Sim** (há especificação, plano ou pedido detalhado): passa à Fase 2.
- **Não**: falta algo que muda o resultado. Faz UMA pergunta aberta de cada vez, específica ao projeto, e procura sozinho o que puderes descobrir (ficheiros anexos, código existente, pesquisa web) antes de perguntar.

Terreno a cobrir (não é um guião, só pergunta o que faltar):
- que tipo de coisa é e o que a torna especial;
- porquê agora e o que é "sucesso" para a pessoa;
- objetivos, não-objetivos e anti-objetivos (o que tornaria isto um fracasso mesmo funcionando);
- referências que adora ou detesta;
- o que já existe e o que já tentou;
- restrições: stack, plataforma, orçamento, prazo.

Quando perceberes o que querem, apresenta **2–3 abordagens** numa mensagem própria, com trade-offs e a tua recomendação. Se ver ajuda mais que ler (ecrã, fluxo, layout), mostra um esboço visual. Para incertezas técnicas, faz um *spike* rápido e descartável.

Fecha com um **resumo do que foi decidido** ("Então: X, Y, Z. Correto?").

## Fase 2 — Desenho e plano

Dimensiona: tarefa pequena → plano de poucas linhas; projeto → documento de design + plano.

**Design** (curto): intenção, objetivos/não-objetivos, restrições, abordagem escolhida, decisões tomadas, o que fica ao critério de quem constrói.

**Plano de implementação** — começa com:
```
# [Nome] — Plano
Objetivo: [uma frase]
Arquitetura: [2–3 frases]
Stack: [tecnologias]
```
Depois tarefas. Cada tarefa:
- **Ficheiros:** criar / modificar (caminhos exatos) / testes.
- **Interfaces:** o que consome de tarefas anteriores e o que produz (assinaturas exatas).
- **Passos**, cada um uma ação com resultado verificável: escrever teste que falha → correr e ver falhar → implementar o mínimo → correr e ver passar → guardar/commit.

Regras de estrutura: ficheiros pequenos com uma responsabilidade; o que muda junto vive junto; em código existente segue os padrões que lá estão. Âmbito grande demais? Divide em subprojetos que entregam algo cada um.

Pede aprovação do design/plano quando o trabalho é caro de refazer. Se for pequeno e claro, avança.

## Fase 3 — Execução

- Executa o plano tarefa a tarefa **sem pausas para check-in**. Narra no máximo uma linha entre passos. Usa a lista de tarefas para mostrar progresso.
- Ambiguidades ou defeitos do plano: **decide** (regista "Decisão: …") em vez de parar. Só para se a decisão for irreversível ou mudar o que a pessoa vai receber.
- O código falha? Usa a skill `debugging-sistematico`. O plano está errado? Corrige o plano, anota e continua.

### TDD (vermelho → verde → refactor)
- **Lei de ferro:** sem código de produção sem um teste a falhar primeiro. Escreveste código antes do teste? Apaga-o e recomeça a partir do teste.
- **Vermelho:** um comportamento, nome claro, código real (mocks só se inevitável). Corre e confirma que falha *pelo motivo certo* (não por erro de sintaxe). Se passa logo, está a testar o que já existe.
- **Verde:** o código mínimo para passar. Corre a suite inteira, não só o teu ficheiro. Falhou? Corrige o código, não o teste.
- **Refactor:** remove duplicação, melhora nomes, mantém tudo verde.
- Exceções (perguntar antes): protótipos descartáveis, código gerado, ficheiros de configuração. Em jogos, testa a lógica pura (regras, economia, save/load); o "feel" verifica-se a jogar.

## Fase 4 — Verificação antes de concluir

**Provas antes de afirmações.** Antes de dizer "feito", "funciona", "corrigido" ou "testes passam":
1. Identifica o comando que prova a afirmação.
2. Corre-o completo e fresco.
3. Lê a saída toda, código de saída, nº de falhas.
4. Só então afirma, citando a evidência.

Sinais de alarme: "deve funcionar", "provavelmente", entusiasmo antes de correr nada, confiar no relatório de um subagente sem verificar.

Depois revê o trabalho todo contra o design (requisitos cumpridos? algo a mais que ninguém pediu?) — usa a skill `revisao-codigo-seguranca` se existir. Corrige críticos e importantes; os menores ficam listados.

## Entrega

O que foi construído, onde está, como correr/testar, o que ficou de fora e porquê, e um próximo passo natural. Não recapitular os passos.