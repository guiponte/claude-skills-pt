---
name: "jogos-web"
description: "Usar para criar ou corrigir jogos no browser com Phaser, PixiJS ou three.js: estrutura de cenas, física arcade, carregamento de assets e glTF, materiais e luz, game loop, game feel e testes headless."
---

# Jogos web (Phaser, PixiJS, three.js)

Adaptado de gamedev-skills/awesome-gamedev-agent-skills (phaser-core, phaser-arcade-physics, pixijs-rendering, threejs-scene-setup, threejs-gltf-loading, threejs-materials-lighting, game-feel; Apache 2.0). Condensado para a app Claude.

## Regras comuns
1. **Lê a versão instalada** (`package.json`, lockfile, import map). Phaser 3 ≠ 4, PixiJS 7 ≠ 8, three.js muda entre releases: respostas "de memória" de outra versão partem.
2. **Regras fora do motor**: pontuação, turnos, inventário, IA e economia em módulos JS/TS sem importar o motor. A cena lê o estado, desenha-o e devolve ações. Assim testa-se com `node --test`/Vitest sem browser, e reiniciar é só criar estado novo.
3. **Movimento escalado por delta** (em segundos), com delta limitado (ex.: máx. 0,05 s) para não explodir depois de uma pausa.
4. **Verificar**: build sem erros + teste headless com Playwright (abre o jogo, espera, captura screenshot, lê erros da consola, lê estado exposto em `window.__game` para asserts). Depois pedir à pessoa que jogue e diga como se sente.

## Phaser
- Um jogo a partir de config: `type: Phaser.AUTO`, tamanho, `scale` (FIT + CENTER_BOTH), array `scene`. Uma subclasse de `Scene` por ecrã, com chave única.
- `init()` repõe o estado da partida (a instância da cena é reutilizada — estado no construtor vaza entre reinícios), `preload()` carrega, `create()` constrói, `update(time, delta)` avança.
- Mudar de ecrã: `start` (substitui), `launch` (paralela, ex.: HUD), `sleep`/`wake`, `pause`/`resume`. Partilhar dados por `this.registry` ou eventos.
- Menus com muito texto em HTML por cima do canvas.
- Assets `undefined` em `create` → não foram carregados em `preload` ou a chave está errada (ver 404 na consola).

**Física arcade**
- Liga `debug: true` durante o desenvolvimento (contornos e velocidades); desliga no release.
- Corpos via `this.physics.add.sprite` / `staticGroup` / `existing(obj)`; `this.add.sprite` não tem corpo.
- Move por velocidade/aceleração; mudar `x`/`y` diretamente atravessa colliders.
- Regista `collider`/`overlap` uma vez em `create`. Grupos com `maxSize` para pooling de projéteis.
- `onFloor()` sempre falso → falta collider com o chão ou gravidade; plataformas devem ser estáticas ou `setImmovable(true)`. Corpo estático movido → `refreshBody()`.

## PixiJS (v8)
- `const app = new Application(); await app.init({...})` (o construtor já não recebe opções); depois `document.body.appendChild(app.canvas)`.
- `await Assets.load(...)` ou bundles por ecrã antes de criar sprites.
- `Container` por camada (mundo, efeitos, HUD); filhos posteriores desenham por cima.
- Um callback no ticker: o argumento é o `Ticker` → usa `ticker.deltaMS / 1000`.
- Input: `eventMode = 'static'` + `on('pointerdown', …)`.
- Ao mudar de ecrã: `destroy()` do que sai e `Assets.unload()` do que não é preciso.

## three.js
- Resolve `three` e `three/addons/` (bundler ou import map; a entrada dos addons termina em `/`).
- Cena, câmara afastada da origem, renderer com pixel ratio limitado (`Math.min(devicePixelRatio, 2)`).
- **Prova o pipeline com `MeshNormalMaterial`** antes de luzes. Ecrã preto sem erros → câmara dentro/atrás do objeto ou material com luz sem luzes.
- Loop com `renderer.setAnimationLoop` e delta limitado; estado em objetos simples copiado para as meshes.
- Resize: `camera.aspect`, `updateProjectionMatrix()`, `renderer.setSize`.
- **glTF**: `GLTFLoader.loadAsync`; unidades em metros (escala ×100 = exportação em centímetros); um `AnimationMixer` por raiz, `mixer.update(segundos)` todos os frames; decoders para Draco/Meshopt/KTX2 se o ficheiro os usar.
- **Materiais e luz**: `MeshStandardMaterial` por omissão; environment map ou luz hemisférica + uma direcional (intensidade ~2–3 em releases recentes); sombras precisam de 3 interruptores (renderer, luz, mesh) e da câmara de sombra ajustada à área de jogo; texturas de cor em sRGB, mapas de dados lineares.

## Game feel ("juice")
- Liga o feedback a eventos discretos (`hit`, `landed`, `picked_up`, `died`), não a polling.
- Níveis de intensidade (leve/médio/forte) disparados por uma função `feedback(nivel, pos)` para manter proporção.
- 2–3 canais por evento (som, partículas, shake); hit-stop e shake só para impactos.
- Easing em tudo o que se move: overshoot para "pops", ease-out para assentar.
- Shake na câmara (ou pivô visual), nunca no corpo; ruído/senos com decaimento, não aleatório por frame.
- Opções de acessibilidade: intensidade do shake 0–100%, reduzir flashes e movimento de câmara.

## Desempenho
Pooling em vez de criar/destruir; atlases de texturas; poucos draw calls; nada de alocações por frame; medir com DevTools Performance. Ver a skill `desempenho-e-custos` se existir.

## Publicar
Build estático (Vite) para itch.io (zip com `index.html` na raiz), GitHub Pages ou Cloudflare Pages. Testar em telemóvel (input tátil, orientação, áudio só depois de interação).