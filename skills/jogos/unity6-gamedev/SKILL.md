---
name: "unity6-gamedev"
description: "Usar para escrever, corrigir ou rever código e projetos Unity 6 (C#): MonoBehaviours, física, Input System, Animator, NavMesh, ScriptableObjects, Tilemap, builds e tamanho de build."
---

# Unity 6 — desenvolvimento de jogos

Adaptado de gamedev-skills/awesome-gamedev-agent-skills (unity-csharp-scripting, unity-physics, unity-input-system, unity-animation, unity-navmesh, unity-scriptableobjects, unity-tilemap-2d, unity-build-pipeline, unity-build-size; Apache 2.0). Verificado pelos autores contra Unity 6000.3 LTS. Condensado; sem os scripts auxiliares nem a CLI do Unity. Sem acesso ao Editor (por exemplo, na app Claude): verifica-se lendo os ficheiros do projeto (YAML/JSON) e pedindo à pessoa que corra testes ou Play e cole a consola.

## Regras gerais
1. **Lê as versões primeiro**: `ProjectSettings/ProjectVersion.txt` e `Packages/manifest.json`. Não uses APIs de outra versão.
2. **Callbacks pelo propósito**: `Awake` guarda referências aos próprios componentes; `OnEnable`/`OnDisable` subscrevem/cancelam eventos; `Start` lê outros objetos; `Update` lê input e visual; `FixedUpdate` física; `LateUpdate` câmara.
3. **Afináveis com `[SerializeField] private`**. Renomear um campo serializado apaga os valores guardados → `[FormerlySerializedAs("antigo")]`.
4. **Mover/renomear sempre com o `.meta`** (guarda o GUID). `.meta` novo = referências partidas ("Missing script").
5. **Lógica pura fora de MonoBehaviours** sempre que possível, para testar com EditMode tests (Unity Test Framework).
6. **Provar o comportamento**: teste EditMode/PlayMode ou pedir à pessoa um número observado. "Compila" não é "funciona".

## Armadilhas de C# no Unity
- `?.` e `??` não detetam objetos destruídos (o Unity redefine `==`). Usa `if (obj)` / `obj != null`.
- Coroutines param com `SetActive(false)`. Métodos `async` continuam depois do objeto ser destruído → passa `destroyCancellationToken`.
- `FindObjectOfType` está obsoleto → `FindAnyObjectByType` / `FindFirstObjectByType`.
- `GetComponent` repetido em ciclos quentes → cache em `Awake`. Evita alocações por frame (LINQ, strings, `new` em `Update`).
- A ordem de `Awake` entre objetos não é garantida; todos os `Awake` correm antes de qualquer `Start`.

## Física (3D e 2D)
- Confirma se o objeto usa 3D (`Rigidbody`) ou 2D (`Rigidbody2D`); não se misturam.
- Input em `Update`, guarda a intenção, aplica em `FixedUpdate`. Move com a API de física (`AddForce`, `linearVelocity`, `MovePosition`), nunca pelo `Transform`.
- Unity 6 renomeou `velocity`→`linearVelocity`, `drag`→`linearDamping`, `angularDrag`→`angularDamping`.
- Triggers precisam de um rigidbody num dos dois colliders. `CharacterController.Move` não gera `OnCollisionEnter` (usa `OnControllerColliderHit`).
- Raycasts batem em triggers por omissão → `QueryTriggerInteraction.Ignore`. Ground check 2D que começa dentro do próprio collider dá sempre verdadeiro.
- Poda pares de layers na matriz de colisões. Objetos rápidos: Continuous collision detection.
- Plataformas móveis cinemáticas com `MovePosition` em `FixedUpdate`.

## Input System
- `activeInputHandler` em `ProjectSettings.asset`: 1 = novo, 2 = ambos. Com 1, `Input.GetAxis` lança exceção.
- Reutiliza as ações do projeto (`InputSystem.actions`); o `.inputactions` é JSON e pode ser editado com o Editor fechado.
- Botões são eventos de borda: `WasPressedThisFrame()` ou `performed`, não `ReadValue` para "carregou agora".
- Troca de action map (Gameplay/UI) em vez de condições em cada handler. Subscreve em `OnEnable` e cancela em `OnDisable` (senão dispara duas vezes).
- Co-op local: `PlayerInputManager` + `PlayerInput` por jogador, com control schemes.

## Animator
- Lê o `.controller` antes de escrever código (nomes de parâmetros e estados). Cache com `Animator.StringToHash`; nomes errados falham em silêncio.
- Triggers ficam ativos até uma transição os consumir → `ResetTrigger` quando preciso. Transições lentas: `Has Exit Time` ligado.
- `Apply Root Motion` ligado e código a mover também = deslizar. Escolhe um dono do movimento.
- Parte de cima do corpo: layer com Avatar Mask.

## NavMesh (AI Navigation 2.x)
- Pacote `com.unity.ai.navigation`; bake com `NavMeshSurface` (já não há separador Bake nem Navigation Static).
- Agente parado ou a teleportar para a origem → não está sobre a mesh. `PathPartial` → destino noutra ilha: `NavMeshLink`.
- Obstáculos dinâmicos com `NavMeshObstacle` + `carving`. Não combinar `NavMeshAgent` com `Rigidbody` não cinemático.
- Recalcular caminho com temporizador, não todos os frames.

## ScriptableObjects
- Config partilhada (armas, níveis, economia). Referência, não cópia.
- Alterações em Play mode a um SO **persistem** no asset no Editor. Estado de runtime em `[System.NonSerialized]` e reposto explicitamente.
- Só entram no build os assets referenciados por cenas, `Resources` ou Addressables.

## Tilemap 2D
- Um `Grid`, um `Tilemap` por camada; `TilemapCollider2D` + `CompositeCollider2D` (Unity 6: `compositeOperation`) para não prender em juntas; coordenadas de célula `Vector3Int` (`WorldToCell`). `RuleTile` precisa do 2D Tilemap Extras.

## Builds
- Cenas na lista do Build Profile que estás a usar (cada perfil tem a sua lista).
- Mono para iterar; IL2CPP para release (precisa da toolchain C++). Erros só no build (`MissingMethodException`) → stripping: `link.xml` ou `[Preserve]`.
- Build por script: verifica `BuildReport.summary.result`, não só que retornou. CI: `-batchmode -quit -nographics -buildTarget … -executeMethod …` e código de saída.
- Nunca publicar um Development build. Testar o executável real, não só o Editor.

## Tamanho de build
Mede (Build Report no Editor.log), ataca a maior categoria primeiro: texturas (compressão, tamanho máximo, atlases), áudio (Vorbis para música, ADPCM para efeitos, mono), tudo em `Resources` vai sempre, glTF com texturas embutidas vai sem compressão, cenas de teste fora. Para a Steam, LZ4 em vez de LZ4HC deixa os patches mais pequenos.

## Multiplayer co-op online
Confirma a stack (Netcode for GameObjects, Mirror, Fish-Net, Photon) no manifest antes de escrever código. O host/servidor é a autoridade sobre estado de jogo; clientes enviam intenções. Testa com dois clientes (Multiplayer Play Mode).

## Desempenho
Usa a skill `desempenho-e-custos` se existir: Profiler num build, CPU vs GPU, pooling, batching.

## Relatório
O que mudou (ficheiros), como foi verificado (teste, leitura do asset, ou "pedido à pessoa"), e o que falta testar no Editor.