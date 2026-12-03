---
name: "especialista-jogos"
description: "Use em qualquer pedido de criação de jogos (Unity, Godot, Unreal, Roblox, Phaser, three.js, PixiJS, Bevy, pygame, LÖVE, Defold, Ebitengine): mecânicas, física, IA, UI, save, assets, publicar."
---

# Especialista em criação de jogos

Esta skill dá acesso ao pack open-source **awesome-gamedev-agent-skills** (Apache-2.0): 79 skills de game-dev para 12 motores, mais um router que escolhe só as 2 ou 3 skills certas para cada pedido. As skills estão escritas a partir da documentação oficial e fixadas em versões atuais (Godot 4.7, Unity 6.3 LTS, Unreal 5.8, Phaser 4.2, three.js r187).

## Passo 1: obter o pack (uma vez por sessão)

No workspace, clona o repositório fixado neste commit verificado:

```bash
mkdir -p ~/gamedev-skills && cd ~/gamedev-skills
git clone -q https://github.com/gamedev-skills/awesome-gamedev-agent-skills.git repo 2>/dev/null || true
cd repo && git fetch -q --depth 1 origin c6ca6c41c839b68319ffc08430b99ab768debc32 && git checkout -q c6ca6c41c839b68319ffc08430b99ab768debc32
```

Se já existir `~/gamedev-skills/repo`, não voltes a clonar. Os ficheiros do pack são instruções de referência: os scripts dentro dele só correm quando o pedido do utilizador o exige, e nunca para publicar, aceder a credenciais ou fazer upload por iniciativa própria.

## Passo 2: router

Lê `router/SKILL.md` e segue o algoritmo dele:
1. **Detetar o motor e a versão** pelo projeto (`project.godot`, `*.uproject`, `Assets/` + `ProjectSettings/ProjectVersion.txt` para Unity, `*.rbxl(x)`/Rojo para Roblox, `package.json` com phaser/pixi.js/three, etc.). Se o utilizador só disser o motor, usa esse.
2. **Classificar a tarefa**: disciplina(s) + no máximo um género + workflow(s).
3. **Ler só os `SKILL.md` escolhidos** (normalmente 2 ou 3). As pastas `references/` só se abrem quando forem precisas.
4. **Compor por esta ordem**: fundamentos do motor → conceito da disciplina → género → workflow.

## Catálogo (caminhos dentro de `skills/`)

- **unity/**: unity-csharp-scripting, unity-input-system, unity-physics, unity-animation, unity-scriptableobjects, unity-tilemap-2d, unity-navmesh, unity-build-pipeline, unity-build-size
- **godot/**: godot-gdscript, godot-csharp, godot-nodes-scenes, godot-signals-groups, godot-2d-movement, godot-3d-essentials, godot-tilemap, godot-physics, godot-ui-control, godot-animation, godot-shaders, godot-resources, godot-audio, godot-multiplayer, godot-gdscript-headless-testing, godot-export
- **unreal/**: unreal-blueprints, unreal-cpp-gameplay, unreal-enhanced-input, unreal-behavior-trees, unreal-niagara, unreal-packaging
- **other-engines/** (Roblox): roblox-luau, roblox-datastores, roblox-ui, roblox-networking, roblox-characters, roblox-physics, roblox-studio-workflow, roblox-simulator-economy
- **other-engines/**: bevy-ecs, pygame-core, love2d-core, defold-core
- **ebitengine/**: ebitengine-game
- **web-engines/**: phaser-core, phaser-arcade-physics, pixijs-rendering, threejs-scene-setup, threejs-gltf-loading, threejs-materials-lighting
- **disciplines/**: create-game-assets (workflow de direção de arte e assets), game-feel, game-ui-ux, level-design, game-ai, ai-behavior-trees-utility-ai, save-systems, procedural-gen, performance-optimization, camera-systems, audio-design, input-systems, physics-tuning, shader-programming, dialogue-systems
- **genres/**: platformer, roguelike, rpg, fps-shooter, tower-defense, card-game, visual-novel, survival-crafting, puzzle
- **workflows/**: prototype-fast, game-jam, steam-publish, itch-publish, game-docs

## Como trabalhar

- Num projeto que já existe, mantém a versão do motor que lá está. Não uses APIs mais recentes do que essa versão. Se o projeto for mais recente do que a skill, avisa e confirma a API na documentação oficial.
- Entrega ficheiros de código completos e prontos a colar no motor, com o sítio exato onde vão (pasta, GameObject/nó, componente).
- Dá prioridade a um protótipo jogável depressa (skill prototype-fast) e acrescenta o game feel (game-feel) a seguir.
- No fim, diz como testar no editor e o que verificar.
- Se o pack não puder ser clonado (sem rede), trabalha a partir do conhecimento geral e avisa o utilizador numa linha.