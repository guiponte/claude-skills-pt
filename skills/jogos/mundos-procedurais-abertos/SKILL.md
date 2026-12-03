---
name: "mundos-procedurais-abertos"
description: "Usar para gerar mapas, níveis e mundos procedurais ou abertos (terreno, biomas, cidades, masmorras, pontos de interesse) e fazê-los correr bem: seeds determinísticas, chunks, streaming, LOD e grandes distâncias em Unity, Roblox e web."
---

# Mundos procedurais e abertos

Complementa a disciplina procedural-gen do pack `especialista-jogos` (RNG com seed, tabelas ponderadas). Esta skill cobre o **mundo inteiro**: geração em camadas, chunks e streaming.

## 1. Decidir antes de gerar
- **O que é gerado e o que é feito à mão?** O melhor resultado costuma ser híbrido: layout procedural + peças/POIs desenhados à mão.
- **Quando**: offline no editor (bake, controlo total), no arranque (seed por partida), ou em runtime à medida que o jogador anda (infinito).
- **Escala**: tamanho do mundo, velocidade máxima do jogador, distância de visão → tamanho dos chunks e o orçamento de geração por frame.
- **Multiplayer**: geração determinística a partir da seed em todos os clientes, ou o servidor gera e replica.

## 2. Determinismo
- Uma seed do mundo → seeds derivadas por sistema e por chunk: `hash(seedMundo, sistema, cx, cz)`. Nunca um RNG global partilhado (a ordem de geração mudaria o resultado).
- PRNG próprio e estável (xorshift, PCG, SplitMix) em vez do RNG do motor, para o resultado ser igual entre versões e plataformas. Cuidado com floats diferentes entre plataformas em multiplayer.
- Guarda só a seed e as **alterações do jogador** (deltas por chunk), não o mundo todo.

## 3. Geração em camadas (terreno e mundo)
1. **Forma**: ruído (Perlin/Simplex/OpenSimplex) com várias oitavas (fBm); ridged noise para montanhas; domain warping para formas naturais; máscara de ilha/continente.
2. **Clima e biomas**: mapas de temperatura e humidade (ruído de baixa frequência) + altitude → tabela de biomas (Whittaker); transições suaves misturando pesos, não cortes secos.
3. **Água e erosão** (opcional, offline): rios a descer o gradiente, erosão hidráulica simples.
4. **Colocação**: Poisson disk sampling para árvores, rochas e recursos (sem aglomerados nem grelhas visíveis); densidade por bioma; regras (declive, altitude, distância a estradas).
5. **Pontos de interesse**: grelha grossa de células com no máximo um POI por célula (com jitter) garante espaçamento; garantir os POIs obrigatórios (spawn seguro, primeiros recursos, progressão) perto do jogador.
6. **Estradas e ligações**: grafo entre POIs (árvore mínima + algumas arestas extra para ciclos), A* sobre o terreno com custo por declive.

## 4. Interiores, masmorras e cidades
- Salas e corredores (BSP), cavernas (autómato celular), labirintos, **Wave Function Collapse** para peças modulares com regras de adjacência, gramáticas para missões (chave antes da porta).
- Cidades: grelha ou L-system de estradas → quarteirões → lotes → edifícios modulares.
- **Validar conectividade** (flood fill / BFS do spawn à saída e a todos os objetivos obrigatórios). Se falhar, regenerar ou reparar.

## 5. Chunks e streaming (mundo aberto)
- Mundo dividido em chunks (ex.: 32–128 m). Anel de carregamento à volta do jogador; anel de descarga maior (histerese) para não carregar/descarregar ao andar na fronteira.
- **Fila de geração com orçamento por frame** (ex.: 2–4 ms); prioridade pela distância e direção do movimento. Dados (ruído, malha) fora da thread principal; só a criação de objetos na principal.
- **Pooling** de chunks e objetos; nunca criar e destruir em massa.
- **LOD**: malhas mais simples ao longe, impostors/billboards para árvores, nada de colisão em chunks distantes. Vegetação por instancing.
- Fronteiras entre chunks: amostrar o ruído em coordenadas do mundo (não locais) para não haver costuras; normais calculadas com uma margem de 1 vértice.

### Unity 6
- Terreno: vários `Terrain` vizinhos (`SetNeighbors`) ou malhas próprias geradas com `Mesh` + Jobs/Burst (`IJobParallelFor`) e `Mesh.ApplyAndDisposeWritableMeshData`.
- Streaming de conteúdo feito à mão: cenas aditivas (`SceneManager.LoadSceneAsync(..., LoadSceneMode.Additive)`) ou Addressables por região.
- **Floating origin** a partir de ~5–10 km do (0,0,0): quando o jogador passa um limite, desloca o mundo todo de volta (com cuidado para física, partículas, NavMesh e rede).
- NavMesh: `NavMeshSurface` por chunk com `BuildNavMeshAsync`/`UpdateNavMesh` e `NavMeshLink` entre chunks.
- Vegetação: `Graphics.RenderMeshInstanced` ou detalhes do Terrain; GPU Resident Drawer do URP para muitas instâncias.

### Roblox
- `Workspace.StreamingEnabled` ligado em mundos grandes; ajustar `StreamingMinRadius`/`StreamingTargetRadius`; `Model.ModelStreamingMode` (Atomic/Persistent) para o que tem de chegar inteiro; no cliente, `WaitForChild` com timeout porque partes podem não existir ainda.
- Terreno por código no servidor: `Terrain:WriteVoxels` em regiões alinhadas a 4 studs, ou `FillBlock`/`FillBall`; gerar por regiões com `task.wait()` entre elas (ou Parallel Luau com Actors para o cálculo do ruído).
- `math.noise` (Perlin) disponível; seed via offset nas coordenadas.
- Mundos para muitos jogadores: gerar no servidor e deixar o streaming replicar.

### Web (three.js / Phaser)
- Ruído com uma biblioteca (ex.: `simplex-noise`) e PRNG com seed; cálculo de chunks em Web Workers; `InstancedMesh` para vegetação; tilemaps por chunk em 2D.

## 6. Verificar
- **Varredura de seeds** (100–1000 seeds, headless): determinismo (mesma seed → mesmo hash do mundo), conectividade, distribuição de biomas e recursos dentro de limites, spawn sempre seguro, tempo de geração por chunk.
- Imagens de debug (mapa de altura, biomas, POIs) geradas como PNG para olhar.
- Em runtime: tempo de frame ao atravessar o mundo à velocidade máxima, memória estável ao andar muito (sem fugas de chunks).
- Pedir à pessoa que explore e reporte zonas aborrecidas, repetitivas ou bloqueadas.

## Armadilhas
- Ruído puro sem regras dá mundos "aleatórios mas iguais": acrescenta estrutura (POIs, estradas, marcos visuais).
- Gerar tudo no arranque → loading enorme. Gerar tudo num frame → travadelas.
- Guardar o mundo inteiro em vez de deltas → saves gigantes.
- Esquecer a fronteira entre chunks (costuras) e a precisão de floats longe da origem (tremer).