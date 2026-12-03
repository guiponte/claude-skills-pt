---
name: "game-design-economia"
description: "Usar para desenhar e equilibrar um jogo: ciclo principal, progressão, curvas de dificuldade e XP, economia (fontes e sumidouros de moeda), recompensas, retenção, e simulações e playtests para validar os números."
---

# Game design e economia de jogos

Cobre o design e o equilíbrio interno de qualquer jogo. O preço ao jogador e a monetização ficam com `precos-e-monetizacao`; os detalhes de implementação Roblox ficam com `especialista-jogos`.

## 1. Fundamentos (escrever antes dos números)
- **Fantasia**: o que o jogador faz e sente, numa frase.
- **Pilares**: 3 princípios que decidem conflitos (ex.: "caos físico engraçado", "co-op obrigatório", "partidas de 10 min").
- **Ciclos**: momento-a-momento (segundos: o verbo), sessão (minutos: objetivo e recompensa), meta (dias: progressão e coleção). Cada ciclo alimenta o seguinte.
- **Público e plataforma**: duração de sessão, controlo, idade. Em Roblox e mobile as sessões são curtas e as primeiras 30 s decidem.

## 2. Progressão e curvas
- **XP por nível**: linear (rápido e plano), polinomial `a·n^b` com b entre 1,5 e 2,5 (o mais comum), exponencial `a·r^n` com r entre 1,05 e 1,15 (só com tetos ou prestígio).
- Define o **tempo-alvo** por marco (ex.: nível 5 na primeira sessão, nível 20 na primeira semana) e calcula as curvas a partir disso, não o contrário.
- **Dificuldade**: em dente de serra (tensão → alívio), não subida contínua; picos antes de novas mecânicas; ajuste dinâmico só se for invisível e justo.
- **Poder vs. desafio**: o poder do jogador deve crescer um pouco acima do desafio para dar sensação de progresso, com momentos em que o desafio apanha o jogador.
- **Desbloqueios**: uma novidade a cada X minutos no início, espaçando depois; nunca tudo de uma vez.

## 3. Economia
- **Mapa de fluxos**: cada moeda/recurso com as suas **fontes** (missões, drops, rendimento passivo, compras) e **sumidouros** (upgrades, consumíveis, reparos, taxas, cosméticos). Desenha-o como diagrama.
- **Equilíbrio**: se as fontes crescem mais depressa que os sumidouros há inflação (preços sem sentido, tudo comprado). Corrige com sumidouros que escalam (custos exponenciais suaves, consumíveis, cosméticos caros) e tetos.
- **Custos de upgrades**: `base · crescimento^n` com crescimento 1,07–1,15 para coisas compradas muitas vezes; 1,5–2 só para poucas compras.
- **Várias moedas** só se cada uma tiver um papel claro (soft: ganha a jogar; hard: rara ou paga; tokens de evento). Mostrar sempre a conversão de forma honesta.
- **Prestígio/rebirth**: o multiplicador tem de compensar o reset; o requisito do próximo rebirth deve crescer um pouco mais depressa que o multiplicador.
- **Recompensas**: fixas para o essencial, variáveis (drops) para a surpresa; tabelas ponderadas com proteção contra azar (pity) para itens raros; nada de mecânicas de aposta dirigidas a menores (atenção às regras de loot boxes em vários países e nas plataformas).
- **Multiplayer/trocas**: o servidor é a autoridade; limites de troca para evitar duplicação e economias paralelas.

## 4. Retenção (sem manipulação)
Objetivos diários e semanais curtos; colecções com progresso visível; eventos periódicos; progresso social (co-op, rankings amigáveis); recompensas de regresso. Evitar: castigos por não entrar, temporizadores que só existem para vender acelerações, FOMO agressivo.

## 5. Folha de balanço
Todos os números numa tabela única (folha de cálculo ou JSON/ScriptableObject/ModuleScript de config) lida pelo jogo; nunca números espalhados pelo código. Colunas típicas: nível, XP necessário, XP acumulado, tempo estimado, rendimento por minuto, custo do upgrade, minutos de espera por compra.

## 6. Simular antes de testar com pessoas
Escreve um script (Python ou o motor em headless) que simula jogadores-tipo (casual: 15 min/dia; dedicado: 2 h/dia; pagante) e produz:
- tempo até cada marco e até "acabar" o conteúdo;
- saldo de moeda ao longo do tempo (deve oscilar, não explodir nem zerar);
- minutos de espera por compra ("vs. anterior" não deve saltar mais de ~1,5× entre passos seguidos);
- gráficos dessas curvas.
Ajusta os parâmetros até os tempos-alvo baterem certo.

## 7. Playtest e métricas
Observar sem ajudar (onde encravam, onde se aborrecem); métricas: tempo até à primeira vitória, funil do tutorial, retenção D1/D7, onde desistem, saldo médio de moeda por nível, itens mais e menos comprados. Os dados mudam os números da folha; a folha muda o jogo.

## Saída
Documento curto (fantasia, pilares, ciclos), diagrama de fluxos da economia, folha de balanço com fórmulas, resultados da simulação com gráficos, riscos (inflação, paredes de progresso, explorações) e o que medir no próximo playtest. Se o projeto já tem GDD, atualizá-lo no formato dele.