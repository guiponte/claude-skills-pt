---
name: "arquitetura-software"
description: "Usar para decidir ou rever a arquitetura de uma app, jogo ou sistema antes de construir: componentes, fluxos de dados, fronteiras, escolha de tecnologias, casos limite, falhas, decisões registadas (ADR) e diagramas."
---

# Arquitetura de software

Adaptado de garrytan/gstack plan-eng-review (MIT, (c) 2026 Garry Tan) — método e princípios, sem os binários nem o fluxo de plan mode do Claude Code. Entra entre a ideia validada e o plano de implementação de `projeto-ponta-a-ponta`. Para sistemas antigos a modernizar, o plugin `code-modernization` tem fluxos próprios.

## Princípios
1. **Aborrecido por omissão**: tecnologia provada; no máximo 1–2 "fichas de inovação" por projeto, gastas onde trazem vantagem real.
2. **Complexidade essencial vs. acidental**: resolve o problema real, não o que a arquitetura criou.
3. **Explícito em vez de esperto**; nada de abstrações antes de haver dois usos reais.
4. **Reversibilidade**: feature flags, migrações compatíveis, mudanças incrementais (strangler) em vez de reescritas totais.
5. **Raio de impacto**: para cada componente, qual o pior caso se falhar e quem é afetado.
6. **Feito para pessoas cansadas às 3 da manhã**: logs claros, erros óbvios, recuperação simples.
7. **Tornar a mudança fácil primeiro**: refactor e mudança de comportamento em passos separados.
8. **O modelo de dados segue as queries e as regras de integridade** (ver `backend-bases-dados`).

## Processo
### 0. Desafiar o âmbito
- O que já resolve cada sub-problema (bibliotecas, serviços, código existente, n8n, Supabase)? Não reinventar.
- Qual a mudança mínima que atinge o objetivo? O que pode ficar para depois sem bloquear?
- Pesquisar antes de construir: soluções provadas → populares recentes (escrutinar) → primeiros princípios.

### 1. Requisitos que mandam na arquitetura
Utilizadores e escala realista (hoje e daqui a 12 meses, sem fantasias), latência, disponibilidade, dados sensíveis (RGPD), offline, multiplataforma, tempo real/multiplayer, orçamento mensal, competências de quem mantém (o utilizador, sozinho?).

### 2. Desenho
- **Componentes e fronteiras**: cliente(s), API, workers, BD, armazenamento, serviços externos. Monólito modular por omissão; microserviços só com razão forte.
- **Fluxos de dados** dos 3–5 casos de uso principais, passo a passo (quem chama quem, com que dados, síncrono ou assíncrono).
- **Estado e autoridade**: onde vive cada dado, quem pode alterá-lo, fonte de verdade (em jogos online: o servidor).
- **Contratos**: APIs, eventos, formatos de ficheiro e de save, versionados.
- **Diagrama** (Mermaid ou C4 simples: contexto → contentores → componentes) desenhado inline ou num Whiteboard.

### 3. Rever o desenho (pente fino)
- **Casos limite**: vazio, enorme, duplicado, concorrente, fora de ordem, repetido (retries), parcialmente falhado, utilizador a sair a meio.
- **Falhas**: cada dependência externa em baixo ou lenta → o que acontece? Timeouts, retries com backoff, idempotência, filas, degradação graciosa.
- **Segurança e privacidade**: fronteiras de confiança, autenticação/autorização, segredos, dados pessoais (minimizar).
- **Desempenho e custo**: pontos quentes, cache, custo mensal estimado por componente.
- **Testabilidade**: a lógica central testa-se sem rede nem UI? Que testes provam cada contrato?
- **Operação**: como se faz deploy, rollback, backup, observação.
- **Evolução**: o que é difícil de mudar depois (esquema, protocolo de rede, formato de save, escolha de motor) — decidir isso com mais cuidado.

Cada achado cita o ponto concreto do desenho ou do código que o motiva; sem isso é especulação e marca-se como "a verificar".

### 4. Decisões registadas (ADR)
Uma nota curta por decisão importante em `docs/adr/NNN-titulo.md`: contexto, opções consideradas, decisão, consequências, como reverter. Decisões ambíguas com trade-offs reais vão ao utilizador numa única pergunta com a recomendação; o resto decide-se e regista-se.

### 5. Entregar ao plano
Lista de componentes e interfaces (assinaturas) que o plano de `projeto-ponta-a-ponta` vai usar, por ordem de construção: primeiro o esqueleto que corre de ponta a ponta ("walking skeleton"), depois as funcionalidades.

## Para jogos
Separa regras/simulação (testáveis, determinísticas) de apresentação (motor); define cedo o modelo de rede (local, host-cliente, servidor dedicado), o formato de save versionado e o pipeline de assets; dados de design em ScriptableObjects/ModuleScripts/JSON (ver `game-design-economia`).

## Saída
Documento curto: requisitos que mandam, diagrama, componentes e contratos, fluxos principais, riscos e mitigações, ADRs, custo estimado, e a ordem de construção.