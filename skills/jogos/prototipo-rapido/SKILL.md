---
name: "prototipo-rapido"
description: "Usar para testar depressa se uma mecânica ou ideia de jogo vale a pena: brief com uma pergunta, protótipo descartável em greybox, HUD de debug, playtest e decisão manter, matar ou afinar, mais um GDD curto se for para continuar."
---

# Protótipo rápido e GDD curto

Adaptado de gamedev-skills/awesome-gamedev-agent-skills (prototype-fast, game-docs; Apache 2.0). Condensado; sem o verificador de documentos.

**O resultado é uma decisão** (manter, matar ou afinar), escrita, não um produto.

## 1. Brief primeiro
Escreve `prototypes/<ideia>/BRIEF.md` e confirma com a pessoa:
```
PERGUNTA:     a única coisa que isto tem de provar (idealmente sim/não)
VERBO:        a ação que o jogador repete
DESCARTÁVEL:  sim (por omissão) | não, porque ...
TEMPO:        ex.: 60 min; parar quando acabar, mesmo inacabado
MANTER SE:    sinal observável
MATAR SE:     sinal observável
RESULTADO:    <data> manter | matar | afinar — evidência do playtest
```
Duas perguntas = dois protótipos. Um protótipo que testa tudo não decide nada.

## 2. Construir
- **Descartável por omissão**: valores fixos no código, um ficheiro serve, sem arquitetura. Protótipos que fingem ser produção acabam a apodrecer no jogo final.
- **Isolado** em `prototypes/<ideia>/` (ou branch descartável); o jogo principal nunca o importa.
- **Greybox em tudo menos no verbo**: caixas, cápsulas, fonte por omissão, sem áudio (ou um beep). Nada gasto no que a pergunta não depende.
- **Instrumentar**: HUD de debug com os valores em causa (velocidade, altura do salto, janela de tempo, tempo até ao primeiro sucesso) e os valores de afinação como constantes nomeadas no topo, para afinar numa linha.
- Escolhe o motor mais rápido para a pergunta: browser (Phaser/three.js) para testar já sem instalar nada; o motor do jogo final (Unity, Roblox) se a pergunta depende dele (física, rede).

## 3. Verificar antes de entregar
Arranca sem erros; o ciclo completa (começar → verbo → ganhar/perder → recomeçar); o HUD mostra e muda os valores do brief; nada fora da pasta do protótipo mudou. Para web, testa com Playwright (skill `qa-webapp-playwright`, se existir).

## 4. Playtest e decisão
Pede à pessoa (ou a alguém que ela observe) para jogar **sem explicação** e reportar: fez o verbo sem ajuda? quanto tempo demorou? voltou a jogar sem lhe pedirem? o que pareceu errado?
- **MANTER** se, com arte provisória, um jogador novo faz o verbo de propósito em ~30 s e repete o ciclo sem lhe pedirem.
- **MATAR** se o verbo só é bom depois de explicado, se torná-lo divertido exige sistemas muito além do protótipo, ou se se está a acrescentar arte para não admitir que o verbo é fraco.
- **AFINAR** se um valor está claramente errado: muda uma constante e joga outra vez.
Regista o RESULTADO no BRIEF. "Manter" autoriza reescrever no projeto real, não copiar o protótipo.

## 5. GDD curto (só quando pedido ou quando se decide continuar)
Se o projeto já tem documentos de design, edita-os no formato e no sítio deles, com alterações pequenas. Se não tem e a pessoa pede um:
- **`GDD.md` com cerca de uma página**: fantasia central (o que o jogador faz e sente), público e plataforma, motor, ciclo principal, pilares (3), índice de funcionalidades com estado (`ideia` → `desenhada` → `em curso` → `implementada`, ou `alterada — código pendente`, `cortada`).
- Uma nota `features/<slug>/design.md` só para as 2–3 funcionalidades do ciclo principal, com regras e **números iniciais concretos** marcados `[PRESSUPOSTO]` — nunca um template vazio.
- Cada facto (número, regra) vive num só sítio; o resto liga para lá. Números nos documentos têm de bater com o código.
- No máximo uma ronda de perguntas antes do primeiro rascunho; não criar 20 ficheiros antes de existir código.

## Armadilhas
- Polir cedo demais (arte, menus, áudio fazem um verbo fraco parecer acabado).
- Não ter critério de "matar": tudo "tem potencial" e nada se corta.
- Construir sistemas (inventário, saves, definições) em vez da mecânica.
- O protótipo tornar-se o produto.