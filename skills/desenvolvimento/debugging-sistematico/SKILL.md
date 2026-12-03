---
name: "debugging-sistematico"
description: "Usar perante qualquer bug, teste a falhar, erro de build, crash ou comportamento inesperado, antes de propor qualquer correção."
---

# Debugging sistemático

Adaptado de obra/superpowers (systematic-debugging + verification-before-completion). Licença MIT, (c) 2025 Jesse Vincent.

**Lei de ferro: nenhuma correção sem investigar a causa raiz primeiro.** Corrigir sintomas é falhar. Isto aplica-se ainda mais quando há pressa, quando "é só uma correção rápida" ou quando já tentaste várias coisas.

## Fase 1 — Causa raiz
1. **Lê os erros com atenção**: stack trace completo, linhas, ficheiros, códigos. Muitas vezes a solução está lá.
2. **Reproduz de forma consistente**: passos exatos. Se não reproduzes, recolhe mais dados; não adivinhes.
3. **O que mudou?** Diff recente, dependências novas, configuração, ambiente (versão do motor/SDK, SO, browser).
4. **Sistemas com várias camadas** (cliente → API → BD; build → assinatura; Unity editor → build; Roblox cliente → servidor): instrumenta cada fronteira — o que entra, o que sai, que config/ambiente chega. Corre uma vez para ver ONDE parte, só depois investiga essa camada.
5. **Rastreia o fluxo de dados para trás**: de onde vem o valor errado? Quem chamou com ele? Sobe até à origem e corrige lá.

## Fase 2 — Padrões
- Encontra código semelhante que funciona no mesmo projeto.
- Se segues um padrão/exemplo/documentação, lê-o completo, linha a linha.
- Lista TODAS as diferenças entre o que funciona e o que não funciona; não assumas que "isso não pode importar".
- Que dependências, configuração e pressupostos isto tem?

## Fase 3 — Hipótese e teste
- Uma hipótese, escrita: "Acho que X é a causa porque Y".
- A mudança MÍNIMA para a testar, uma variável de cada vez.
- Funcionou → Fase 4. Não funcionou → nova hipótese; não empilhes correções.
- Não sabes? Diz "não percebo X", pesquisa (documentação oficial, issues) ou pergunta.

## Fase 4 — Correção
1. **Teste que falha primeiro** a reproduzir o bug (automático ou script pontual).
2. **Uma só correção**, na causa raiz. Nada de "já agora" nem refactors misturados.
3. **Verifica**: o teste passa? A suite toda continua verde? O problema original desapareceu mesmo?
4. **Não resultou?** Conta as tentativas. Menos de 3 → volta à Fase 1 com a nova informação. **3 ou mais → para e questiona a arquitetura**: cada correção revela um problema noutro sítio, ou exige um refactor enorme? Então o desenho está errado, não a hipótese. Discute com a pessoa antes da tentativa 4.

## Sinais de alarme — parar e voltar ao processo
- "Correção rápida agora, investigo depois"
- "Vou mudar X e ver se dá"
- Várias mudanças de uma vez antes de correr os testes
- "Salto o teste, verifico à mão"
- "Deve ser X" sem evidência
- Listar correções antes de rastrear o fluxo de dados
- "Só mais uma tentativa" depois de 2+

## Antes de dizer "corrigido"
Identifica o comando que prova, corre-o completo, lê a saída e só depois afirma, citando a evidência ("34/34 testes passam; o crash já não ocorre com os passos X"). Nunca "deve estar resolvido".

## Relatório
Sintoma → causa raiz (com a evidência) → correção → como foi verificado → riscos ou pontos relacionados a vigiar.